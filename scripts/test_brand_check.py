#!/usr/bin/env python3
"""Tests for brand-check.py. Run: python3 scripts/test_brand_check.py"""
import contextlib
import importlib.util
import io
import pathlib
import sys
import tempfile
import time
import unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("brand_check", HERE / "brand-check.py")
bc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bc)
TOKENS = bc.load_tokens()


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = bc.main(list(args))
    return code, out.getvalue()


def rules(text, suffix=".html"):
    """The (line, rule) pairs a scan finds in this text."""
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / f"sample{suffix}"
        f.write_text(text, encoding="utf-8")
        return [(line, rule) for line, rule, _ in bc.scan(f, TOKENS)]


class Contrast(unittest.TestCase):
    def test_apca_published_values(self):
        for fg, bg, lc in (("#000", "#fff", 106.04), ("#fff", "#000", -107.88), ("#888", "#fff", 63.06), ("#fff", "#888", -68.54)):
            self.assertAlmostEqual(bc.apca(fg, bg), lc, places=1)

    def test_wcag_known_values(self):
        self.assertAlmostEqual(bc.wcag("#000", "#fff"), 21, places=6)
        self.assertAlmostEqual(bc.wcag("#767676", "#fff"), 4.54, places=2)

    def test_recorded_brand_values(self):
        for fg, bg, ratio, lc in (("neutral/600", "paper", 5.95, 75.5), ("white", "blue/600", 6.59, 86.8),
                                  ("ink", "volt", 13.89, 91.6), ("ink", "paper", 15.00, 96.4),
                                  ("#A90F03", "white", 7.62, 84.3), ("ink", "blue/400", 4.85, 40.0)):
            m = bc.measure(bc.resolve(fg, TOKENS), bc.resolve(bg, TOKENS))
            self.assertAlmostEqual(m["ratio"], ratio, delta=0.011)
            self.assertAlmostEqual(abs(m["lc"]), lc, delta=0.11)

    def test_floors(self):
        self.assertEqual(bc.floors(15, 600), (4.5, 75))
        self.assertEqual(bc.floors(16, 600), (4.5, 60))
        self.assertEqual(bc.floors(24, 400), (3, 60))
        self.assertEqual(bc.floors(24, 700), (3, 45))

    def test_pair_and_matrix_exit_codes(self):
        self.assertEqual(run("--pair", "#FFFFFF", "#3846E6")[0], 0)
        self.assertEqual(run("--pair", "ink", "blue/400", "--weight", "600")[0], 1)
        self.assertEqual(run("--pair", "nonsense", "#FFF")[0], 2)
        for mode in bc.MODES:
            self.assertEqual(run("--matrix", "--mode", mode)[0], 0)


class Scan(unittest.TestCase):
    def test_each_broken_rule_and_its_line(self):
        css = """.a { color: #123456; }
.b { background: #CDEB6A; }
.c:disabled { opacity: .5; }
.d { font-family: Inter, sans-serif; }
[lang="ar"] h1 { letter-spacing: -0.02em; }
.e { border-left: 4px solid var(--blue-600); }
"""
        self.assertEqual(rules(css, ".css"), [(1, "off-palette"), (2, "retired-colour"), (3, "faded-disabled"),
                                              (4, "typeface"), (5, "arabic-tracking"), (6, "side-stripe")])

    def test_correct_work_is_clear(self):
        css = """#fade { color: #3846E6; border-left: 1px solid #CBD0CD; }
.x { font-family: "Plus Jakarta Sans", system-ui, sans-serif; letter-spacing: -0.02em; }
.x:not(:disabled) { opacity: .8; }
[lang="ar"] { font-family: "thmanyah sans", sans-serif; letter-spacing: 0; }
.y { background: rgb(56 70 230 / 50%); fill: url(#abc); }
"""
        self.assertEqual(rules(css, ".css"), [])

    def test_font_shorthand(self):
        good = ["700 clamp(32px, calc(32px + (100vw - 390px) * 32 / 890), 64px)/1.1 'Plus Jakarta Sans', sans-serif",
                "400 17px / 1.6 var(--font-text)", "600 var(--size)/1.2 var(--font-latin)", "inherit"]
        self.assertEqual(rules("".join(f".a {{ font: {v}; }}\n" for v in good), ".css"), [])
        self.assertEqual(rules(".a { font: 700 calc(1rem + 2px)/1.2 Inter, sans-serif; }", ".css"), [(1, "typeface")])

    def test_html_attributes(self):
        html = '<a href="#abc">x</a>\n<button disabled style="opacity:.4">x</button>\n<p style="letter-spacing:1px">مرحبا</p>\n<i class="border-l-4"></i>'
        self.assertEqual(rules(html), [(2, "faded-disabled"), (3, "arabic-tracking"), (4, "side-stripe")])

    def test_svg_markdown_and_ignore(self):
        self.assertEqual(rules('<svg><path fill="#FF0000"/></svg>', ".svg"), [(1, "off-palette")])
        self.assertEqual(rules("Never use `#CDEB6A`. <!-- brand-check: ignore -->\nUse #ABCDEF.", ".md"), [(2, "off-palette")])

    def test_long_file_without_rules_is_quick(self):
        start = time.time()
        rules("<svg><path d='" + "M0 0 " * 20000 + "'/></svg>", ".svg")
        self.assertLess(time.time() - start, 5)

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "a.css"
            f.write_text("a{color:#3846E6}")
            self.assertEqual(run("--scan", str(f))[0], 0)
            f.write_text("a{color:#CDEB6A}")
            self.assertEqual(run("--scan", str(f))[0], 1)
            self.assertEqual(run("--scan", str(f) + "x")[0], 2)


if __name__ == "__main__":
    unittest.main()
