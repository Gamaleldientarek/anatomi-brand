#!/usr/bin/env python3
"""Check colour pairs and files against the Anatomi brand standard. Python 3 standard library only.

  python3 scripts/brand-check.py --pair "#14211A" "#BBFF4F" --size 16 --weight 600
  python3 scripts/brand-check.py --pair neutral/600 paper --size 15
  python3 scripts/brand-check.py --pair status/success paper --kind mark
  python3 scripts/brand-check.py --matrix [--mode bright|blue|volt]
  python3 scripts/brand-check.py --scan page.html styles.css icon.svg notes.md

--pair takes a hex, a primitive (blue/700, volt, ink) or a role (text/muted, read in --mode, Bright by default).
--kind is text (default), mark (a chip, bar or icon: 3:1 and Lc 45) or edge (a focus ring or field edge: 3:1).
--scan reads HTML, CSS, SVG and Markdown, and folders of them. A line holding "brand-check: ignore" is skipped.
It reads source text, so it does not see colours a script computes or text over an image: check the rendered page too.

Exit codes: 0 all clear, 1 a pair fails or a file breaks a rule, 2 a wrong argument or an unreadable file.
"""
import argparse
import bisect
import colorsys
import json
import pathlib
import re
import sys
from html.parser import HTMLParser

TOKENS = pathlib.Path(__file__).resolve().parents[1] / "assets" / "tokens" / "anatomi-tokens.json"
MODES = ("bright", "blue", "volt")


class Fault(Exception):
    """A wrong argument or an unreadable file."""


def load_tokens():
    try:
        return json.loads(TOKENS.read_text(encoding="utf-8"))
    except OSError as e:
        raise Fault(f"cannot read the tokens: {e}") from e


# ---------------------------------------------------------------- contrast
def to_hex(value):
    """#RGB, #RGBA, #RRGGBB or #RRGGBBAA as #RRGGBB, upper case; alpha is dropped."""
    h = value.strip().lstrip("#")
    if not re.fullmatch(r"[0-9A-Fa-f]{3,4}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8}", h):
        raise Fault(f"not a hex colour: {value}")
    if len(h) <= 4:
        h = "".join(c * 2 for c in h)
    return "#" + h[:6].upper()


def channels(value):
    h = to_hex(value)
    return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]


def wcag(fg, bg):
    """WCAG 2.2 contrast ratio, 1 to 21."""
    def lum(v):
        r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels(v))
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hi, lo = sorted((lum(fg), lum(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def apca(fg, bg):
    """APCA-W3 0.1.9 (constants 0.0.98G-4g). Positive: dark text on light. Negative: light text on dark."""
    def y(v):
        r, g, b = (c ** 2.4 for c in channels(v))
        lum = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
        return lum if lum > 0.022 else lum + (0.022 - lum) ** 1.414
    t, b = y(fg), y(bg)
    if abs(b - t) < 0.0005:
        return 0.0
    if b > t:
        s = (b ** 0.56 - t ** 0.57) * 1.14
        return 0.0 if s < 0.1 else (s - 0.027) * 100
    s = (b ** 0.65 - t ** 0.62) * 1.14
    return 0.0 if s > -0.1 else (s + 0.027) * 100


def floors(size, weight, kind="text"):
    """The ratio and the Lc a pair needs. No Lc for an edge, neither for a mark its figure and word carry."""
    if kind == "mark":
        return 3.0, 45.0
    if kind == "edge":
        return 3.0, None
    if kind == "carried":
        return None, None
    ratio = 3.0 if size >= 24 or (size >= 18.66 and weight >= 700) else 4.5
    if size >= 36 or (size >= 24 and weight >= 700):
        return ratio, 45.0
    return ratio, 60.0 if size >= 24 or (size >= 16 and weight >= 600) else 75.0


def measure(fg, bg, size=16, weight=400, kind="text"):
    """Judged on the figures as printed, so a verdict never disagrees with the numbers beside it."""
    ratio, lc = round(wcag(fg, bg), 2), round(apca(fg, bg), 1)
    need_ratio, need_lc = floors(size, weight, kind)
    ok_ratio = need_ratio is None or ratio >= need_ratio
    ok_lc = need_lc is None or abs(lc) >= need_lc
    return dict(fg=to_hex(fg), bg=to_hex(bg), ratio=ratio, lc=lc, need_ratio=need_ratio, need_lc=need_lc,
                ok_ratio=ok_ratio, ok_lc=ok_lc, ok=ok_ratio and ok_lc)


def resolve(name, tokens, mode="bright"):
    """A hex, a primitive or a role as a hex."""
    key = name.strip().lower().removeprefix("the ")
    key = {"ink": "neutral/950", "blue": "blue/600"}.get(key, key)
    for k in (key, key.replace("-", "/", 1), key.replace(" ", "/", 1)):
        if k in tokens["primitives"]:
            return tokens["primitives"][k]["value"]
        if k in tokens["roles"]:
            return tokens["roles"][k]["modes"][mode]["value"]
    return to_hex(name)


def run_pair(args, tokens):
    fg, bg = (resolve(v, tokens, args.mode or "bright") for v in args.pair)
    m = measure(fg, bg, args.size, args.weight, args.kind)
    what = f"text at {args.size:g} px, weight {args.weight}" if args.kind == "text" else args.kind
    print(f"{fg} on {bg}, {what}")
    print(f"  WCAG 2.2  {m['ratio']:.2f}:1   needs {m['need_ratio']:.1f}:1   {'pass' if m['ok_ratio'] else 'FAIL'}")
    if m["need_lc"] is None:
        print(f"  APCA      Lc {m['lc']:.1f}   no floor for an edge")
    else:
        print(f"  APCA      Lc {m['lc']:.1f}   needs Lc {m['need_lc']:.0f}   {'pass' if m['ok_lc'] else 'FAIL'}")
    known = palette(tokens)
    for c in (fg, bg):
        if c not in known:
            print(f"  Note: {c} is not an Anatomi colour")
    print("PASS: both tests" if m["ok"] else "FAIL: every pair must pass both tests")
    return 0 if m["ok"] else 1


def run_matrix(args, tokens):
    failed = 0
    for mode in [args.mode] if args.mode else MODES:
        print(f"\n{mode.capitalize()} mode")
        print(f"  {'Pairing':42} {'Colour':9} {'Ground':9} {'Set at':8} {'WCAG':>6} {'needs':>5} {'Lc':>7} {'needs':>5}")
        for p in tokens["contrast"]["pairings"]:
            if mode not in p["modes"]:
                continue
            fg, bg = resolve(p["fg"], tokens, mode), resolve(p["bg"], tokens, mode)
            m = measure(fg, bg, p.get("size", 16), p.get("weight", 400), p["kind"])
            failed += not m["ok"]
            setting = f"{p['size']}/{p['weight']}" if p["kind"] == "text" else p["kind"]
            verdict = "its figure and word carry it" if p["kind"] == "carried" else "pass" if m["ok"] else "FAIL"
            need = [f"{m['need_ratio']:.1f}" if m["need_ratio"] else "-", f"{m['need_lc']:.0f}" if m["need_lc"] else "-"]
            print(f"  {p['name']:42} {fg:9} {bg:9} {setting:8} {m['ratio']:6.2f} {need[0]:>5} {m['lc']:7.1f} {need[1]:>5}  {verdict}")
    print(f"\n{failed} pairings fail" if failed else "\nEvery pairing passes")
    return 1 if failed else 0


# ---------------------------------------------------------------- scanning
ARABIC = re.compile(r"[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿]")
ARABIC_SELECTOR = re.compile(r"""\blang\s*[|~^]?=\s*["']?ar\b|:lang\(\s*["']?ar\b|dir\s*=\s*["']?rtl|:dir\(\s*rtl|(?<![a-z])(?:arabic|rtl|ar)(?![a-z])""", re.I)
LATIN_SELECTOR = re.compile(r"""\blang\s*[|~^]?=\s*["']?en\b|:lang\(\s*["']?en\b|dir\s*=\s*["']?ltr|:dir\(\s*ltr|(?<![a-z])(?:latin|ltr|en|scores?|digits?|numerals?|figures?)(?![a-z])""", re.I)
DISABLED = re.compile(r"disabled|switched-off|is-off\b|inactive", re.I)
IGNORE = re.compile(r"brand-check:\s*ignore", re.I)
HEX = re.compile(r"(?<![&\w/#?=-])#([0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3,4})(?![\w-])")
ENCODED_HEX = re.compile(r"%23([0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})(?![\w-])")
FUNCTION = re.compile(r"\b(rgba?|hsla?)\(([^()]*)\)", re.I)
NAMED = {"black", "red", "green", "blue", "yellow", "orange", "purple", "pink", "gray", "grey", "silver", "navy", "teal",
         "aqua", "cyan", "magenta", "fuchsia", "lime", "maroon", "olive", "gold", "indigo", "violet", "brown", "beige",
         "ivory", "crimson", "coral", "salmon", "tomato", "turquoise", "lavender", "khaki", "whitesmoke", "lightgray",
         "lightgrey", "darkgray", "darkgrey", "dimgray", "royalblue", "dodgerblue", "steelblue", "slategray", "darkblue"}
COLOUR_PROPERTY = re.compile(r"^(?:color|fill|stroke|stop-color|flood-color|background(?:-color|-image)?|accent-color|caret-color|"
                             r"outline(?:-color)?|box-shadow|text-decoration(?:-color)?|border(?:-[a-z-]+)?)$")
FACES = {"plus jakarta sans", "azm x", "thmanyah sans"}
GENERIC = {"inherit", "initial", "unset", "revert", "revert-layer"}
SUFFIXES = {".html", ".htm", ".css", ".svg", ".md", ".markdown"}


def palette(tokens):
    return {p["value"] for p in tokens["primitives"].values()} | {
        s["value"] for g in tokens["gradients"].values() for s in g["stops"]}


def fallbacks(tokens):
    return {f.strip().strip("\"'").lower() for s in tokens["fonts"].values() for f in s["stack"].split(",")}


def blank(match):
    """Spaces in place of the text, line breaks kept, so positions still count."""
    return re.sub(r"[^\n]", " ", match.group(0))


def styles_only(text, suffix):
    """The CSS in a file, everything else blanked."""
    if suffix == ".css":
        keep = [(0, len(text))]
    else:
        keep = [m.span(1) for m in re.finditer(r"<style\b[^>]*>(.*?)</style>", text, re.S | re.I)]
        if suffix in (".md", ".markdown"):
            keep += [m.span(1) for m in re.finditer(r"```(?:css|scss)[^\n]*\n(.*?)```", text, re.S)]
    out, at = [], 0
    for a, b in sorted(keep):
        if a < at:
            continue
        out += [re.sub(r"[^\n]", " ", text[at:a]), text[a:b]]
        at = b
    out.append(re.sub(r"[^\n]", " ", text[at:]))
    return "".join(out)


def declarations(css):
    """Yield (selector, property, value, position) for each declaration; nested rules join their selectors."""
    stack, start, i, quote, depth = [], 0, 0, "", 0

    def emit(a, b):
        raw = css[a:b]
        prop, colon, value = raw.partition(":")
        if colon and stack and re.fullmatch(r"\s*-{0,2}[\w-]+\s*", prop):
            yield " ".join(stack), prop.strip().lower(), value.strip(), a + len(prop) - len(prop.lstrip())

    while i < len(css):
        c = css[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote:
                quote = ""
        elif c in "\"'":
            quote = c
        elif c == "(":
            depth += 1
        elif c == ")":
            depth = max(0, depth - 1)
        elif depth == 0 and c == "{":
            stack.append(" ".join(css[start:i].split()))
            start = i + 1
        elif depth == 0 and c in ";}":
            yield from emit(start, i)
            start = i + 1
            if c == "}" and stack:
                stack.pop()
        i += 1


class Page(HTMLParser):
    """Inline styles, font and class attributes, and the elements that hold Arabic."""

    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.elements, self.arabic, self.stack = [], [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        element = dict(tag=tag, attrs=a, line=self.getpos()[0], classes=set(a.get("class", "").split()),
                       raw=self.get_starttag_text() or "")
        self.elements.append(element)
        if tag not in self.VOID:
            self.stack.append(element)

    def handle_startendtag(self, tag, attrs):
        depth = len(self.stack)
        self.handle_starttag(tag, attrs)
        del self.stack[depth:]

    def handle_endtag(self, tag):
        for n in range(len(self.stack) - 1, -1, -1):
            if self.stack[n]["tag"] == tag:
                del self.stack[n:]
                break

    def handle_data(self, data):
        if ARABIC.search(data) and self.stack and self.stack[-1]["tag"] not in ("style", "script", "title"):
            self.arabic.append(list(self.stack))


def tracked(value):
    """True if a letter-spacing value opens or closes the letters."""
    v = value.lower().replace("!important", "").strip()
    return not (v in GENERIC | {"normal"} or re.fullmatch(r"[-+]?0*\.?0*(?:px|em|rem|%|ch|ex)?", v))


def matches(selector, element):
    """Whether the last part of a selector names this element. The rest of the selector is not read."""
    last = re.split(r"[\s>+~]+", re.sub(r"::?[\w-]+(?:\([^)]*\))?", "", selector).strip())[-1]
    tag = re.match(r"[A-Za-z][\w-]*", last)
    classes, ids = re.findall(r"\.([\w-]+)", last), re.findall(r"#([\w-]+)", last)
    if not (tag or classes or ids) or "[" in last:
        return False
    return ((not tag or tag[0].lower() == element["tag"]) and set(classes) <= element["classes"]
            and all(i == element["attrs"].get("id") for i in ids))


def scan(path, tokens):
    """A sorted list of (line, rule, message) for one file."""
    path = pathlib.Path(path)
    suffix = path.suffix.lower()
    if suffix not in SUFFIXES:
        raise Fault(f"{path}: only HTML, CSS, SVG and Markdown are read")
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise Fault(f"cannot read {path}: {e}") from e

    starts = [0] + [m.end() for m in re.finditer("\n", text)]
    ignored = {n for n, line in enumerate(text.split("\n"), 1) if IGNORE.search(line)}
    known, allowed = palette(tokens), fallbacks(tokens)
    retired = {k.upper(): v for k, v in tokens["retired"].items()}
    found = set()

    def add(line, rule, message):
        if line not in ignored:
            found.add((line, rule, message))

    def line_of(position):
        return bisect.bisect_right(starts, position)

    def colour(value, line, shown=None):
        shown = shown or value
        if value in retired:
            add(line, "retired-colour", f"{shown}: {retired[value]}")
        elif value not in known:
            add(line, "off-palette", f"{shown} is not an Anatomi colour")

    def families(value, line):
        value = value.replace("!important", "").strip()
        if not value or value.lower() in GENERIC or value.lower().startswith(("var(", "var:")):
            return
        names = [n.strip().strip("\"'").strip() for n in re.sub(r"var\([^)]*\)", "", value).split(",")]
        names = [n for n in names if n and n != "var:x"]
        if names and names[0].lower() not in FACES:
            add(line, "typeface", f"\"{names[0]}\" leads the stack; use Plus Jakarta Sans, Azm X or thmanyah sans")
        for n in names[1:]:
            if n.lower() not in allowed:
                add(line, "typeface", f"\"{n}\" is not in an Anatomi fallback stack")

    def declaration(prop, value, line, disabled=False, arabic=False):
        low = value.lower()
        if prop == "font-family" or re.fullmatch(r"--font-[\w-]+", prop) and "," in value:
            families(value, line)
        elif prop == "font":
            flat = re.sub(r"var\([^()]*\)", "var:x", value)
            while re.search(r"\([^()]*\)", flat):
                flat = re.sub(r"[\w-]*\([^()]*\)", "0px", flat)
            m = re.search(r"(?:^|\s)(?:[\d.]+(?:px|r?em|pt|%|vw|vh)|var:x|(?:xx?-)?(?:small|large)|medium)"
                          r"(?:\s*/\s*[^\s,]+)?\s+(.+)$", flat, re.I)
            if m:
                families(m[1], line)
        if COLOUR_PROPERTY.match(prop):
            for word in re.findall(r"(?<![\w#.-])[a-z]+(?![\w(-])", re.sub(r"url\([^)]*\)|\"[^\"]*\"|'[^']*'|var\([^)]*\)", "", low)):
                if word in NAMED:
                    add(line, "off-palette", f"the CSS colour \"{word}\"; use a token")
        if disabled:
            m = re.match(r"([\d.]+)(%?)", low) if prop == "opacity" else None
            if m and float(m[1]) / (100 if m[2] else 1) < 1:
                add(line, "faded-disabled", "switched off by opacity; use the disabled roles")
            elif prop == "filter" and re.search(r"opacity|grayscale|brightness|saturate", low):
                add(line, "faded-disabled", "switched off by a filter; use the disabled roles")
        if arabic and prop == "letter-spacing" and tracked(value):
            add(line, "arabic-tracking", f"letter-spacing {value} on Arabic breaks its joined letters; use 0")
        side = re.fullmatch(r"border-(left|right|inline-start|inline-end)(-width)?", prop)
        if side:
            m = re.search(r"(?<![\w.#-])(\d*\.?\d+)(px|r?em|pt)|\b(thick|medium)\b", low)
            size = 3 if m and m[3] else float(m[1]) * (16 if "em" in m[2] else 1) if m else 0
            if size >= 2 and not re.search(r"\b(?:transparent|none|hidden)\b", low):
                add(line, "side-stripe", f"{prop}: {value}; no coloured bar down one side, use a chip and a title")
        if prop == "box-shadow" and re.search(r"inset\s+-?[2-9]\d*px\s+0(?:px)?\s+0(?:px)?(?:\s|$)", low):
            add(line, "side-stripe", f"{prop}: {value}; no coloured bar down one side, use a chip and a title")

    # Colours, anywhere in the file. References such as url(#a), href="#a" and id selectors are not colours.
    css = re.sub(r"/\*.*?\*/", blank, styles_only(text, suffix), flags=re.S)
    plain = re.sub(r"url\(\s*[\"']?#[^)]*\)|\b(?:xlink:)?(?:href|id|for|aria-[a-z]+)\s*=\s*(?:\"[^\"]*\"|'[^']*')", blank, text)
    plain = re.sub(r"/\*.*?\*/|<!--.*?-->", blank, plain, flags=re.S)
    selectors = [m.span() for m in re.finditer(r"[^{};]+[{};]?", css) if m.group().endswith("{")]
    for m in HEX.finditer(plain):
        n = bisect.bisect_right(selectors, (m.start(), len(text) + 1)) - 1
        if n < 0 or m.start() >= selectors[n][1]:
            colour(to_hex(m[1]), line_of(m.start()), m[0])
    for m in ENCODED_HEX.finditer(plain):
        colour(to_hex(m[1]), line_of(m.start()), m[0])
    for m in FUNCTION.finditer(plain):
        parts = [p for p in re.split(r"[\s,/]+", m[2].strip()) if p]
        try:
            if m[1].lower().startswith("rgb"):
                rgb = [float(p[:-1]) * 2.55 if p.endswith("%") else float(p) for p in parts[:3]]
            else:
                h, s, l = (float(re.sub(r"deg|%", "", p)) for p in parts[:3])
                rgb = [c * 255 for c in colorsys.hls_to_rgb(h % 360 / 360, l / 100, s / 100)]
            value = "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in rgb)
        except ValueError:
            continue  # a variable inside: nothing to read
        if len(rgb) == 3:
            colour(value, line_of(m.start()), m[0])

    page = Page(text) if suffix != ".css" else None
    rtl_page = bool(page) and any(e["tag"] == "html" and (e["attrs"].get("lang", "").lower().startswith("ar")
                                  or e["attrs"].get("dir", "").lower() == "rtl") for e in page.elements)

    tracking = []
    faces = {}
    rules = list(declarations(css))
    for selector, prop, value, _ in rules:
        if prop in ("font-family", "font"):
            faces[selector] = value
    for selector, prop, value, at in rules:
        arabic = bool(ARABIC_SELECTOR.search(selector)) or "thmanyah" in faces.get(selector, "").lower() \
            or "--font-arabic" in faces.get(selector, "") or (rtl_page and not LATIN_SELECTOR.search(selector))
        declaration(prop, value, line_of(at), bool(DISABLED.search(re.sub(r":not\([^)]*\)", "", selector))), arabic)
        if prop == "letter-spacing":
            tracking.append((selector, value, line_of(at)))

    if page:
        for e in page.elements:
            a, off = e["attrs"], "disabled" in e["attrs"] or e["attrs"].get("aria-disabled") == "true"
            arabic = a.get("lang", "").lower().startswith("ar") or a.get("dir", "").lower() == "rtl"

            def line_in_tag(name, e=e):
                m = re.search(rf"\b{name}\s*=", e["raw"])
                return e["line"] + (e["raw"][:m.start()].count("\n") if m else 0)

            for _, prop, value, _ in declarations("x{" + a.get("style", "") + "}"):
                declaration(prop, value, line_in_tag("style"), off, arabic)
            for name in ("font-family", "fill", "stroke", "stop-color", "color"):
                if a.get(name):
                    declaration(name, a[name], line_in_tag(name), off)
            if off and a.get("opacity"):
                declaration("opacity", a["opacity"], line_in_tag("opacity"), True)
            for c in e["classes"]:
                if re.fullmatch(r"(?:[\w-]+:)*(?:group-|peer-)?(?:aria-)?disabled:opacity-(?!100$).+", c) \
                        or off and re.fullmatch(r"opacity-(?!100$)\d+", c):
                    add(line_in_tag("class"), "faded-disabled", f"{c}: switched off by opacity; use the disabled roles")
                if re.fullmatch(r"(?:[\w-]+:)*border-[lrse]-(?:[2-9]|\d\d+|\[.*)", c) and "transparent" not in c:
                    add(line_in_tag("class"), "side-stripe", f"{c}: no coloured bar down one side, use a chip and a title")
                if arabic and re.fullmatch(r"-?tracking-(?!normal$).+", c):
                    add(line_in_tag("class"), "arabic-tracking", f"{c} on Arabic breaks its joined letters")
            if e["tag"] == "link" and "fonts.googleapis.com" in a.get("href", ""):
                for f in re.findall(r"family=([^:&]+)", a["href"]):
                    if f.replace("+", " ").replace("%20", " ").lower() not in FACES:
                        add(e["line"], "typeface", f"loads \"{f.replace('+', ' ')}\"; use the three Anatomi faces")
        # Arabic text takes its tracking from the nearest element that sets it.
        for chain in page.arabic:
            for e in reversed(chain):
                inline = [(v, e["line"]) for _, p, v, _ in declarations("x{" + e["attrs"].get("style", "") + "}") if p == "letter-spacing"]
                hits = inline or [(v, n) for s, v, n in tracking if any(matches(part, e) for part in s.split(","))]
                if hits:
                    value, n = hits[-1]
                    declaration("letter-spacing", value, n, arabic=True)
                    break
    return sorted(found)


def run_scan(args, tokens):
    files = []
    for name in args.scan:
        path = pathlib.Path(name)
        if path.is_dir():
            files += sorted(p for p in path.rglob("*") if p.suffix.lower() in SUFFIXES and "node_modules" not in p.parts and ".git" not in p.parts)
        else:
            files.append(path)
    total = 0
    for path in files:
        for line, rule, message in scan(path, tokens):
            print(f"{path}:{line}: [{rule}] {message}")
            total += 1
    print(f"{total} found in {len(files)} file{'' if len(files) == 1 else 's'}" if total else f"Clear: {len(files)} file{'' if len(files) == 1 else 's'} read")
    return 1 if total else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    what = ap.add_mutually_exclusive_group(required=True)
    what.add_argument("--pair", nargs=2, metavar=("FG", "BG"), help="measure one colour on another")
    what.add_argument("--matrix", action="store_true", help="measure the approved pairings")
    what.add_argument("--scan", nargs="+", metavar="FILE", help="look for broken rules in files")
    ap.add_argument("--size", type=float, default=16, metavar="PX", help="text size for --pair, 16 by default")
    ap.add_argument("--weight", type=int, default=400, metavar="N", help="text weight for --pair, 400 by default")
    ap.add_argument("--kind", choices=("text", "mark", "edge"), default="text", help="what --pair is")
    ap.add_argument("--mode", choices=MODES, help="the mode for --matrix, or for a role in --pair")
    args = ap.parse_args(argv)
    try:
        tokens = load_tokens()
        return (run_pair if args.pair else run_matrix if args.matrix else run_scan)(args, tokens)
    except Fault as e:
        print(f"brand-check: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
