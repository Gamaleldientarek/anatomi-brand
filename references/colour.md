# Colour

Every Anatomi colour, where it goes and how it is checked. Read it before you choose, place or review any colour, in any medium.

**Contents:** the palette · ramps · grounds · the three modes · text · buttons · fields · focus and switched off · the volt on light grounds · status · scores and reviews · gradients · the contrast standard · approved pairings · stay clear of · do not · using the tokens · check before you ship

## The palette

Use these values to the digit. Do not tweak them and do not propose a new palette.

| Colour | Hex | Job | Contrast with White |
|---|---|---|---|
| White | `#FFFFFF` | The first ground | 1.00 |
| Paper | `#F6F3EA` | The second ground, the only cream | 1.11 |
| Blue | `#3846E6` | The brand colour: actions, and the bold ground | 6.59 |
| Ink | `#14211A` | Words, and dark panels | 16.64 |
| Volt | `#BBFF4F` | The one accent | 1.20 |

On a light page aim for ground 70 to 80 percent, Ink 10 to 20, Blue 5 to 10. Working: a guide, not a test.

Four more colours have one narrow job each: red `#A90F03`, orange `#D75A08`, yellow `#D4C011` and green `#088E56`. See Status, and Scores and reviews. They are never brand colours.

## Ramps

The tints hold the Blue's hue and the greys hold the Ink's hue. Each step of the two ramps has about the same contrast, so blue 600 and neutral 600 can swap without a contrast change.

| Step | Blue | On White | Neutral | On White |
|---|---|---|---|---|
| 50 | `#F5F7FE` | 1.07 | `#F4F8F6` | 1.07 |
| 100 | `#E2E8FB` | 1.22 | `#E5E9E7` | 1.23 |
| 200 | `#C1CEF7` | 1.56 | `#CBD0CD` | 1.56 |
| 300 | `#94AAF2` | 2.26 | `#A7AEAA` | 2.26 |
| 400 | `#6984ED` | 3.43 | `#858D89` | 3.40 |
| 500 | `#4960E9` | 5.08 | `#69706C` | 5.08 |
| 600 | `#3846E6` (the Blue) | 6.59 | `#565F5A` | 6.60 |
| 700 | `#2A2CCC` | 9.01 | `#424B46` | 9.03 |
| 800 | `#1F20A1` | 11.80 | `#303934` | 11.93 |
| 900 | `#16177C` | 14.51 | `#202B25` | 14.65 |
| 950 | `#0F0F61` | 16.65 | `#14211A` (Ink) | 16.64 |

- Step 400 is the lightest for an edge or a ring: it clears 3:1 on White and Paper.
- Step 600 is the lightest for small text. Step 500 passes 4.5:1 but fails the second test on Paper.
- The volt has two darker steps, for its button only: hover `#9CDD1B`, pressed `#89C50F`.

## Grounds

| Ground | Use it for | Words | Button |
|---|---|---|---|
| White | The default | Ink | Blue, White label |
| Paper | The second light ground | Ink | Blue, White label |
| Blue | The bold section | White, every word | Volt, Ink label |
| Volt | A rarer bold section | Ink, every word | Ink, volt label |

- Bright is the default. Bold sections are selected moments.
- Ink is not a section ground. Use it for words and for a dark panel inside a light or volt section.
- On the Blue, a panel is blue 700 `#2A2CCC`, not Ink.
- How often a volt section appears beside a Blue one: Open. Keep it the rarer of the two.
- A full dark mode: Not decided. Do not build one.
- Social posts: Blue when one score is the picture, White for a verdict, volt for news.
- A deck closes on the flat Blue, with the volt button.

## The three modes

A mode is a set of values for the same role names. Set the mode on the section and use roles inside it. Never swap colours by hand.

| Role | Bright | Blue | Volt |
|---|---|---|---|
| `ground/first` | White | blue 600 | volt |
| `ground/second` | Paper | blue 700 | volt |
| `ground/dark` (a panel) | neutral 950 | blue 700 | neutral 950 |
| `ground/mist` | blue 200 | not used | not used |
| `text/primary` | neutral 950 | White | neutral 950 |
| `text/secondary` | neutral 700 | White | neutral 950 |
| `text/muted`, `text/small-print` | neutral 600 | White | neutral 950 |
| `text/link` | blue 700 | White | neutral 950 |
| `text/on-dark` | neutral 100 | White | neutral 100 |
| `action/default` | blue 600 | volt | neutral 950 |
| `action/hover` | blue 700 | volt hover | neutral 800 |
| `action/pressed` | blue 800 | volt pressed | neutral 700 |
| `action/label` | White | neutral 950 | volt |
| `action/on-dark` (a link) | blue 200 | White | blue 200 |
| `action/on-dark-fill` (a button) | volt | volt | volt |
| `action/on-dark-label` | neutral 950 | neutral 950 | neutral 950 |
| `focus/ring` | blue 400 | White | neutral 950 |
| `focus/ring-on-dark` | White | White | White |
| `border/field` | neutral 400 | White | neutral 950 |

These roles hold one value in every mode: the `brand/*` colours, `signal` (the volt), `field/*`, `status/*` except `status/error-text`, `score/*` and `review/*`.

A White card inside a bold section goes back to Bright: set `data-mode="bright"` on the card.

## Text

- Ink for headlines and body, neutral 700 for supporting text, neutral 600 for captions, dates and small print. Nothing lighter.
- A link inside body text is blue 700. A link that stands alone at weight 600, from 16 px, may be the Blue; the shipped `a-link` uses blue 700 everywhere, which is always safe.
- On the Blue, every word is White. A pale blue tint there fails.
- On the volt and on the mist, every word is Ink.
- On an Ink panel: neutral 100 for text, blue 200 for links.
- Never set dark text on a mid-tone fill. Ink on blue 400 passes 4.85:1, yet reads at only Lc 40.

## Buttons

| State | White or Paper | Blue | Volt | Ink panel |
|---|---|---|---|---|
| Ready | `#3846E6` | `#BBFF4F` | `#14211A` | `#BBFF4F` |
| Hover | `#2A2CCC` | `#9CDD1B` | `#303934` | `#9CDD1B` |
| Pressed | `#1F20A1` | `#89C50F` | `#424B46` | `#89C50F` |
| Label | White | Ink | Volt | Ink |

- Only the colour changes. No movement, shadow or scale.
- Hover arrives in 80 ms, press shows in the same frame, release takes 160 ms.
- The label holds its colour through every ready state.
- The volt is never a button on White or Paper.

## Fields

- A field is a White sheet on every ground, with Ink typed text and a neutral 600 placeholder.
- Its edge is neutral 400 on White and Paper, White on the Blue, Ink on the volt.
- On the mist, place a field only at the pale foot. The edge reaches just 2.18:1 at the deep end.

## Focus and switched off

The focus ring sits 2 px outside the control and appears at once. It is blue 400 on White and Paper, White on the Blue, Ink on the volt, and White on any dark panel.

A switched-off control loses its colour and keeps a legible label. Build it from palette steps. **Never fade it with opacity.**

| Switched off | Fill | Label or value | Edge | Measured |
|---|---|---|---|---|
| Button, every mode | neutral 100 | neutral 600 | none | 5.39:1, Lc 69.1 |
| Button on an Ink panel | neutral 800 | neutral 200 | none | 7.64:1, Lc 70.3 |
| Field | neutral 100 | neutral 700 | neutral 200 | 7.37:1, Lc 77.2 |

## The volt on light grounds

On White and Paper the volt marks one thing: the reader's own product.

- At most one volt mark in a view.
- It is a fill under the product's **name or label**. The words on it are Ink, Plus Jakarta Sans 700. Its corner is 2 px.
- It never sits behind a score. Every score stays plain Ink, and the decimal point is never coloured.
- It never marks number 1, a leader or the first item in a list. If the reader's product ranks first, that view has no volt.
- It is never type, a line, a bar, a button or a status.
- Where one score is the whole picture, the figures stay plain and a volt tag with Ink words sits beside them. That tag is then the view's one mark.
- A "Fix first" tag is White with an Ink outline. It is not volt.

A score chip is the one place a score sits on a colour: it may be White, Paper, Ink or volt. A volt chip counts as the view's one volt mark and is for the reader's product only. No chip marks a leader.

On the Blue the volt is the button. An opening screen on the Blue may also show the volt under the product's name on a White card.

## Status

Red is the only status colour added to the palette. Each status is told three ways: shape, word and colour.

| Status | Chip | Colour | Words beside it |
|---|---|---|---|
| Error | Square, "!" | Red `#A90F03` | Red on White and Paper |
| Warning | Triangle, "!" | Ink | Ink |
| Success | Square, check | Blue | Ink |
| Note | Square, "i" | neutral 600 | Ink |

- The glyph in the chip is White. On the Blue, blue 700 and Ink, invert the chip: a White shape with the glyph in the status colour.
- An alert, toast or form summary is a White sheet in Bright mode on every ground. Outline it 1 px neutral 200 on White and Paper, 1.5 px Ink on the volt, nothing on the Blue or Ink.
- A form summary that lists errors has a 2 px red frame. A field in error has a 2 px red border.
- The message under a field is red on White and Paper, White on the Blue, Ink on the volt. Use `status/error-text`.
- No tinted alert grounds, and no coloured bar down one side. The chip and the title carry the status.
- Red is never a section, a button or decoration. Amber, orange, green and volt are never statuses.

## Scores and reviews

Four colours mark score bands. Green is the top band.

| Band (Working) | Range (Working) | Colour | Band mark | On White | On Paper |
|---|---|---|---|---|---|
| Poor | 0.0 to 2.9 | `#A90F03` | 1 bar of 4 | 7.62 | 6.87 |
| Below average | 3.0 to 5.9 | `#D75A08` | 2 of 4 | 3.92 | 3.53 |
| Average | 6.0 to 7.9 | `#D4C011` | 3 of 4 | 1.85 | 1.67 |
| Strong | 8.0 to 10 | `#088E56` | 4 of 4 | 4.19 | 3.77 |

The colours are decided. The band words and the cut-offs are Working: confirm them before you publish.

- Use these colours on data marks only: a ranking bar, a gauge arc, the four-bar band mark, a review tag. Never on a ground, button, link, word or tint.
- Tell every score four ways: colour, figure, word and band mark. The yellow is too pale to stand alone, so its figure and word must be there.
- Set figures and words in Ink beside the mark, never on it.
- Show them on White or Paper. In a Blue or volt section, put them on a White card.
- The track behind a ranking bar is neutral 50. Empty bars and a gauge's track are neutral 100.
- The Blue never marks a score.

| Review | Colour | Sign |
|---|---|---|
| Complaint | `#A90F03` | Minus |
| Mixed | neutral 300 `#A7AEAA` | Tilde |
| Praise | `#088E56` | Plus |

Leave 2 px between the shares of a review bar, and set each share in Ink beside it.

Chart glyphs stay in one ink with three tones. They take no score colours. Colours for a chart with several series: Not decided. Ask before you invent a set.

## Gradients

There are three. Each stays inside the Blue's family, runs top to bottom and never moves.

| Gradient | CSS variable | Use | Words on it |
|---|---|---|---|
| Mist | `--gradient-mist` | A light hero, Bright only | Ink, every word |
| Blue soft | `--gradient-blue-soft` | Small fields and tiles | White, on the flat lower 40 percent only |
| The Turn | `--gradient-turn` | White into the Blue, once a page | One White headline, in the last third |

```css
--gradient-mist: linear-gradient(180deg, #C1CEF7 0%, #CBD6F9 16.67%, #D5DEFA 33.33%, #E0E6FB 50%,
  #EAEFFD 66.67%, #F4F7FE 83.33%, #FFFFFF 100%);
--gradient-blue-soft: linear-gradient(180deg, #6984ED 0%, #5B76EC 15%, #4E68EA 30%, #4258E8 45%,
  #3846E6 60%, #3846E6 100%);
```

The Turn has 31 stops. Take it from `assets/tokens/anatomi-tokens.css`. Never rebuild it from two colours: the browser would mix them on a different curve.

Five rules for the Turn:

1. At most one a page, from White into the Blue, where the page moves into its close.
2. At least half a screen tall: 480 px on a laptop, 440 px on a phone (`--gradient-turn-height`).
3. One White headline at most, in the last third (3.71:1, Lc 69.9 at its weakest). No body text, label or button.
4. Never from Paper, and never into or out of the volt.
5. Use the 31 stops as they are.

Everywhere else, sections meet with a clean cut. No gradient between two hues, and none between the Blue and the volt.

## The contrast standard

Every pair passes **two** tests: WCAG 2.2 AA and APCA. WCAG alone lets some unreadable pairs through.

| What | WCAG 2.2 | APCA |
|---|---|---|
| Body and small text, labels under 16 px included | 4.5:1 | Lc 75 |
| Buttons and bold links, 16 px and up at weight 600 and up | 4.5:1 | Lc 60 |
| Text from 24 px | 3:1 | Lc 60 |
| Headlines: from 24 px at weight 700, or from 36 px | 3:1 | Lc 45 |
| A mark: chip, bar, icon | 3:1 | Lc 45 |
| A focus ring or a field's edge | 3:1 | no floor |

APCA is signed: minus means light on dark. Compare the size of the number.

Then measure the rendered page at 1280 and 390 px wide. A token pair can pass while a layout puts the words on something else. Judge at real size, never from a shrunk picture.

## Approved pairings

| Colour on ground | Use | WCAG | Lc |
|---|---|---|---|
| Ink on White | Body, headlines | 16.64 | 103.6 |
| Ink on Paper | Body, headlines | 15.00 | 96.4 |
| neutral 700 on White / Paper | Supporting text | 9.03 / 8.14 | 90.8 / 83.6 |
| neutral 600 on White / Paper | Captions, small print | 6.60 / 5.95 | 82.7 / 75.5 |
| blue 700 on White / Paper | Links in body text | 9.01 / 8.12 | 89.3 / 82.2 |
| Blue on White / Paper | Links alone, weight 600 | 6.59 / 5.94 | 81.7 / 74.5 |
| red on White / Paper | Error messages | 7.62 / 6.87 | 84.3 / 77.1 |
| Ink on blue 200 | Words at the mist's deep end | 10.65 | 75.5 |
| White on Blue | Every word, button label | 6.59 | -86.8 |
| White on blue 700 | Words on a panel, button hover | 9.01 | -93.9 |
| White on blue 800 | Button pressed | 11.80 | -99.6 |
| Ink on volt | Every word, button label | 13.89 | 91.6 |
| Ink on volt hover / pressed | Button label only | 10.12 / 7.97 | 73.0 / 60.9 |
| volt on Ink | Button label | 13.89 | -92.8 |
| volt on neutral 800 / 700 | Button hover / pressed | 9.96 / 7.53 | -87.8 / -82.0 |
| neutral 100 on Ink | Text on a dark panel | 13.58 | -91.0 |
| blue 200 on Ink | Links on a dark panel | 10.65 | -75.4 |

`python3 scripts/brand-check.py --matrix` measures every approved pairing in all three modes.

## Stay clear of

These blur the system or make it look like another product.

- Mint and teal.
- A brighter blue that leans violet.
- Magenta.
- Yellow, orange and cream, beyond Paper and the score marks.
- Navy, slate and near-black section grounds.
- Neon on charcoal.
- A second green, and brown.

## Do not

- Do not use `#CDEB6A`. It is the retired accent; the volt replaced it. <!-- brand-check: ignore -->
- Do not set volt words on White or Paper.
- Do not give number 1 a colour of its own.
- Do not use a stock interface red. Several miss Lc 75 on Paper.
- Do not add a tint, shade or gradient that is not in this file.

## Using the tokens

Link `assets/tokens/anatomi-tokens.css`. A role's slash becomes a hyphen: `text/muted` is `--color-text-muted`. Use roles in components; keep ramp variables such as `--blue-200` for the cases named here.

```html
<section data-mode="blue">
  <h2>Know where your product stands.</h2>
  <div class="card" data-mode="bright">A White card, back in Bright roles.</div>
</section>
```

```css
section, .card { background: var(--color-ground-first); color: var(--color-text-primary); }
```

To change a value, edit `assets/tokens/anatomi-tokens.json`, then run `python3 scripts/build-tokens.py`. Never edit the CSS by hand.

## Check before you ship

```bash
python3 scripts/brand-check.py --pair "#565F5A" "#F6F3EA" --size 15
python3 scripts/brand-check.py --pair status/success paper --kind mark
python3 scripts/brand-check.py --scan page.html styles.css
```

Exit code 1 means a failed pair or a broken rule. The scan cannot count volt marks, so check these by eye:

- One volt mark a view at most on White and Paper, under the reader's own product.
- No colour on number 1, and no colour on any score's figures.
- Every status and score still makes sense in greyscale.
- At most one Turn on the page.
