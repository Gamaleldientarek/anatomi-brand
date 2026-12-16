# Typography

Anatomi's typefaces, sizes, Arabic sizing, and how a score is written. Read it before you set any text, in any format.

**Contents:** the three families · if a font is missing · licences · the seven faces · web scale · web code · slides · print · Arabic · numerals and scores · font faults · tracking and measure · do not · check before you ship

The system is in use now. Open: an Arabic type specialist may still adjust the Arabic size rule.

## The three families

The families are locked. Do not swap one or add a fourth.

| Family | Role | Scripts |
|---|---|---|
| **Plus Jakarta Sans** | Headlines, labels, buttons, every number and score | Latin only |
| **Azm X** | Running text in both languages. Arabic buttons and labels | Latin and Arabic |
| **thmanyah sans** | Arabic headlines | Arabic |

Arabic is set in thmanyah sans and Azm X. The one exception is a score, which stays in Plus Jakarta Sans.

"Azm X" is a font name. Use it in code and font menus, not in copy about Anatomi.

## If a font is missing

**Stop and say so.** Name the missing font and what it blocks. Never deliver, export or show work in a fallback font: the line breaks, widths and colour of the text are all wrong.

Check before you start, and check the rendered result too. A browser or a design tool swaps a missing font without a warning.

```bash
fc-list | grep -iE "jakarta|azm|thmanyah"      # Linux, or macOS with fontconfig
ls ~/Library/Fonts /Library/Fonts | grep -iE "jakarta|azm|thmanyah"   # macOS
```

On a Mac a font can be installed but switched off in Font Book. A browser then falls back. Switch it on, or load the local file by path for a preview only.

## Licences

| Family | Where to get it | Status |
|---|---|---|
| Plus Jakarta Sans | Google Fonts | SIL Open Font License. May be served on the web and kept in a repository |
| Azm X | From the Anatomi brand team | Licensed. Cleared for use and for embedding in exported PDFs |
| thmanyah sans | From its maker, Thmanyah, under its own licence | Approved for use and for embedding in exported PDFs. Its licence allows commercial brand use and forbids uploading, hosting or passing on the files. |

In practice:

- A PDF with the fonts embedded is fine.
- Never put an Azm X or thmanyah sans file in a repository, a web folder, a shared drive link or an upload. That includes base64 in CSS.
- **Open:** whether Azm X and thmanyah sans may be served on a live website. Ask the brand team before you build a public page that needs them. Do not decide it yourself.
- No font ships in this skill. The CSS names the families only.

## The seven faces

| Face | Use |
|---|---|
| Plus Jakarta Sans 800 | Display headlines, hero scores |
| Plus Jakarta Sans 700 | Headings |
| Plus Jakarta Sans 600 | Labels, buttons, scores, figures |
| Azm X 500 | Lead text, emphasis, Arabic buttons and labels |
| Azm X 400 | Body, small text, captions |
| thmanyah sans 900 | Arabic display headlines |
| thmanyah sans 700 | Arabic headings |

No italics. For emphasis in text use Azm X 500. No other weights.

## Web scale

Sizes in px, at a 1280 window and at a 390 phone. Between the two the size moves evenly. Arabic is a separate column because it needs its own size and line.

| Role | Latin, 1280 / 390 | Line | Tracking | Arabic, 1280 / 390 | Arabic line |
|---|---|---|---|---|---|
| Display | 68 / 43 | 1.05 | -2% / -1% | 68 / 43 | 1.5 |
| H1 | 48 / 34 | 1.1 | -1% | 50 / 36 | 1.5 |
| H2 | 34 / 27 | 1.15 | -1% / 0 | 36 / 28 | 1.5 |
| H3 | 24 / 21 | 1.25 | 0 | 25 / 22 | 1.5 |
| Lead | 20 / 19 | 1.4 | 0 | 21 / 20 | 1.7 |
| Body | 17 / 17 | 1.5 | 0 | 18 / 18 | 1.75 |
| Small | 15 / 15 | 1.5 | 0 | 16 / 16 | 1.75 |
| Label | 13 / 13 | 1.3 | 0 | 15 / 15 | 1.5 |
| Hero score | 136 / 86 | 1 | -2% | 136 / 86 | 1 |

The logic, if you need a size that is not here: start from the 17 px body and multiply by 1.414 for each step on a wide page, or by 1.26 on a phone. A hero score is twice the display size. Never go below 13 px in Latin or 15 px in Arabic.

Colour of text: Ink for headlines and body, neutral 600 `#565F5A` for small print and labels, blue 700 `#2A2CCC` for links in body text. On the Blue every word is White.

## Web code

`assets/components/components.css` has these as `.a-display`, `.a-h1`, `.a-h2`, `.a-h3`, `.a-lead`, `.a-body`, `.a-small` and `.a-label`. The pattern for a size that moves between 390 and 1280:

```css
/* min + (max - min) x position between 390 and 1280 */
h1 {
  font: 700 clamp(34px, calc(34px + 14 * (100vw - 390px) / 890), 48px)/1.1 var(--font-latin);
  letter-spacing: -0.01em;
  text-wrap: balance;
}
p { font: 400 17px/1.5 var(--font-text); max-width: 28em; }
```

The stacks, already in `assets/tokens/anatomi-tokens.css`:

| Token | Use |
|---|---|
| `--font-latin` | Latin headlines, labels, buttons, all figures |
| `--font-text` | Latin running text |
| `--font-arabic` | Arabic headlines |
| `--font-arabic-text` | Arabic running text, buttons, labels |

The fallbacks in those stacks are a safety net for a visitor whose download fails. They are not a way to deliver.

For a local preview only, load a font from your own disk and delete the rule before you commit:

```css
@font-face { font-family: "Azm X"; font-weight: 400; src: url("file:///path/to/your/AzmX-Regular.ttf"); }
```

If thmanyah sans cannot be served on a live page, Azm X 900 and 700 stand in for Arabic headlines, on the web only. They run about 1.09 and 1.07 times wider, so check the line breaks again.

## Slides

On a 1920 x 1080 slide, in px:

| Role | Latin | Arabic |
|---|---|---|
| Hero score | 240 | 240, the same Latin face |
| Display | 120 | 120 |
| H1 | 72 | 75 |
| H2 | 44 | 46 |
| Text, and the label above a title | 28 | 29 |
| Small text: notes and sources | 22 | 24 |

Nothing on a slide is smaller than 22 px. `templates.md` gives the size of each part.

Arabic lines: 1.5 for headlines, 1.7 for text. On a 1920 x 1080 document page, such as a guideline page, the page title is 52 px.

## Print

In points:

| Role | Latin | Arabic |
|---|---|---|
| Hero score | 80 | 80, the same Latin face |
| Display | 40 | 40 |
| H1 | 28 | 29.5 |
| H2 | 20 | 21 |
| H3 | 14 | 14.5 |
| Lead | 12 | 12.5 |
| Body | 10 | 11 |
| Small | 8.5 | 9 |
| Label | 7 | 8.5 |

Latin lines: display 1.05, body 1.45, small 1.4.

## Arabic

**Size by eye height, not by number.** At the same size Arabic looks smaller than Latin. It is set so its loops reach 0.90 of the Latin x-height. Multiply the Latin size by:

| Role | Multiply by |
|---|---|
| Display | 1.00 |
| Headings | 1.05 |
| Lead | 1.04 |
| Body and small | 1.08 |
| Labels | 1.18 |

- **Never track Arabic.** Letter spacing breaks the joins. Set `letter-spacing: 0` wherever a Latin rule might reach it.
- Arabic lines are taller: 1.5 for headlines, 1.7 to 1.75 for text. A headline with stacked vowel marks may need up to 1.67. Open it by hand.
- Give any box that clips its content extra room above and below, or the marks are cut.
- No capitals, no italics, no justified text with stretched letters.
- Set the direction in the markup, and use logical properties (`margin-inline-start`), so the layout mirrors itself. The logo and the digits do not mirror.

```css
[lang="ar"] { font-family: var(--font-arabic-text); letter-spacing: 0; }
[lang="ar"] :is(h1, h2, h3) { font-family: var(--font-arabic); line-height: 1.5; letter-spacing: 0; }
[lang="ar"] p { font-size: 18px; line-height: 1.75; }
```

The Arabic copy in use today is a landing page. The product interface has no Arabic design yet.

## Numerals and scores

Scores are the product, so they follow one form everywhere.

| Rule | Detail |
|---|---|
| Digits | Western digits (0 to 9) in both languages |
| Face | Plus Jakarta Sans, 600 in a row or table, 800 when large |
| Figures | Tabular: `font-variant-numeric: tabular-nums`. Only this family has them |
| Scale | 0 to 10 |
| Decimals | One, always: 8.0, not 8. Working: the product team may still choose two |
| Decimal mark | A full stop, in both languages. Never coloured |
| Out of ten | `7.4/10`, no spaces. Beside a large score, half its size, with a hair of space |
| Minus | The true minus, U+2212, as in −0.4. Not a hyphen |
| Plus | Plus Jakarta Sans only, as in +0.4 |
| Colour | Ink on light grounds. Never in a band colour. Never on volt, except inside the score chip |
| In running text | Set it at 0.91 of an Azm X text size, so 15 px beside 17 px |

On a very large score, pull the decimal point in by about 0.05em on each side, because tabular spacing leaves a hole around it.

In a right-to-left line a score must be isolated, or its parts swap places:

```html
<bdi dir="ltr" class="a-score">7.4/10</bdi>
```

The five dimensions, in this order: usability, utility, accessibility, visual design, UX writing.

Open: the format of dates, and whether the product says "score" or "rating" in its interface. Use "score".

## Font faults

Known problems in the files. Design around them.

| Fault | Do this |
|---|---|
| Azm X Regular and Medium draw "+" as a solid block | Never set a plus in Azm X. Use Plus Jakarta Sans |
| None of the three has the Saudi Riyal sign, U+20C1 | Do not type it: it falls back or shows a box. A drawn sign is open, so ask how to write the currency |
| thmanyah sans has no Arabic decimal mark, U+066B | Not needed: the decimal mark is a full stop |
| Plus Jakarta Sans has no Arabic | Never apply it to Arabic text |

## Tracking and measure

| Latin size | Tracking |
|---|---|
| 56 px and up | -2% |
| 32 to 56 px | -1% |
| Under 32 px | 0 |
| A short tag in capitals | +4% |

- Sentence case everywhere. Capitals only for a short tag of a word or two.
- Line length: 28em for text, about 66 characters. 32em at most, about 75. Set it in `em`, not `ch`: the zero in these fonts is wide, so `ch` runs long.
- Balance headlines (`text-wrap: balance`) so no single word is left on a line.

## Do not

- Deliver in Arial, Inter, Helvetica or any fallback.
- Use Plus Jakarta Sans for long text, or Azm X for a Latin headline.
- Use thmanyah sans for Latin, for body text, or in weight 500. That weight belongs to the Arabic line in the logo artwork.
- Track, slant or fake-bold Arabic.
- Mix Arabic and Latin digits.
- Stretch type, outline it, or fill it with a gradient.

## Check before you ship

- [ ] All fonts are real, in the final render. Compare a headline with a known good one.
- [ ] Every score has one decimal and `/10`, or a label that says out of ten.
- [ ] No "+" in Azm X.
- [ ] Arabic uses its own size and line, with no tracking.
- [ ] Checked at 1280 and at 390 wide.
- [ ] No font file went into the repository or the upload.
