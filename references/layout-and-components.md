# Layout and components

Spacing, corners, buttons, fields, score cards, rankings, page rhythm and the accessibility floor. Read it before you build a page, a slide, a form or a product screen.

**Contents:** start here · spacing · grids · page rhythm · corners · buttons · fields · focus · status messages · score bands · your product's mark · verdict · ranking · report result · score chip · accessibility floor · do not · open · check before you ship

## Start here

Working code is in `assets/components/`:

- `components.css`: type, button, field, result card, ranking. It needs `assets/tokens/anatomi-tokens.css` first.
- `example.html`: all of them on one page. Open it and match it.

Every colour is a role, and a section sets its mode. The markup inside never changes:

```html
<link rel="stylesheet" href="../tokens/anatomi-tokens.css">
<link rel="stylesheet" href="components.css">

<section>…</section>                        <!-- Bright, the default -->
<section data-mode="blue">…</section>       <!-- the bold section -->
<section data-mode="volt">…</section>       <!-- the second bold section, rarer -->
<div data-mode="blue"><div data-mode="bright">a White card inside</div></div>
```

Set `background: var(--color-ground-first)` and `color: var(--color-text-primary)` on the section. The mode changes the variables, not the background.

## Spacing

Steps, in px: 0, 2, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Use no other value for layout. The padding inside a small mark, such as the volt name mark, follows its type instead. Use a role first and a bare step only when no role fits.

| Role | Wide | Phone | Use |
|---|---|---|---|
| `--space-tight` | 8 | 8 | Icon and its label, label and its field, rows of a short list |
| `--space-control` | 16 | 16 | Left and right inside a button, a field or a chip |
| `--space-item` | 24 | 16 | Headline and its text, card to card, gutters |
| `--space-group` | 48 | 32 | One group and the next inside a section |
| `--space-section` | 96 | 64 | Top and bottom of a section |
| `--space-margin` | 64 | 16 | Page edge |

Single uses: 2 the focus ring's offset, 4 inside a small tag, 12 between an icon and the word in a button, 128 the opening of a page.

Space groups things. If two things belong together, the space between them is smaller than the space around them.

## Grids

| Format | Margin | Columns | Gutter |
|---|---|---|---|
| Web at 1280 | 64 | 12 of 74 px | 24 |
| Phone at 390 | 16 | Single column | 16 |
| Slide or document page, 1920 x 1080 | 96 | 12 of 122 px | 24 |

On a 1920 x 1080 page the header band starts at 60 px with its rule at about 108, and the footer starts at 972. Keep content between them.

Not decided: the widest a web page may grow, and the exact breakpoints. The example stops at 1440 and changes at 1100 and 640. Keep those unless told otherwise.

## Page rhythm

| Ground | Role |
|---|---|
| White | First and most common |
| Paper `#F6F3EA` | Second. Alternates with White, and holds cards on White |
| Blue `#3846E6` | The bold ground. White type, volt button. Panels inside it are blue 700 |
| Volt `#BBFF4F` | The rarer bold ground. Ink type, Ink button |

- Bright is the default. Bold sections are for a few moments: an opening, a close, one strong statement.
- Grounds meet in a clean cut. No fades, waves or angled edges.
- One exception: once in a page, White may turn into the Blue through the Turn gradient, at the close. It takes at least half a screen, carries only one White headline in its last third, and never starts from Paper or sits beside the volt.
- The mist gradient may sit behind an opening. Type on it is Ink.
- On a White page a card is Paper. On a Paper page a card is White. No shadow and no outline is needed.
- A deck or a page ends on flat Blue with the volt button. In social posts: Blue for one score, White for a verdict, volt for news.

## Corners

| Thing | Corner |
|---|---|
| Button, field, tag, volt name mark | 2 px, `--radius-control`, at every size and on every ground |
| Captured screen | 0.024 of its short side. Upright, never tilted. Whole by default; if it must be cut, on one straight edge |
| Score chip | 0.24 of its height, 13 px at 56 |
| Icon or mark container | 0.24 of its short side, as on the logo's cards |
| Card, panel | Working: 2 px |

No pills. No large round corners on buttons, fields or cards.

## Buttons

48 px tall. Label in Plus Jakarta Sans 600 at 16 px. 16 px of space left and right. 2 px corner. Only the colour changes between states: no lift, shadow, scale or slide. Hover arrives in 80 ms, press is instant, release takes 160 ms.

| Ground | Default | Hover | Pressed | Label |
|---|---|---|---|---|
| White, Paper | Blue `#3846E6` | `#2A2CCC` | `#1F20A1` | White |
| Blue | Volt `#BBFF4F` | `#9CDD1B` | `#89C50F` | Ink |
| Volt | Ink `#14211A` | `#303934` | `#424B46` | Volt |
| Ink panel (class `a-on-dark`) | Volt `#BBFF4F` | `#9CDD1B` | `#89C50F` | Ink |

**Switched off:**

| Ground | Fill | Label |
|---|---|---|
| White, Paper, Blue, volt | neutral 100 `#E5E9E7` | neutral 600 `#565F5A` |
| Ink panel | neutral 800 `#303934` | neutral 200 `#CBD0CD` |

The label stays readable at 5.39:1. Never fade a control with opacity.

```html
<button class="a-button" type="button">Book a demo</button>
<button class="a-button" type="button" disabled>Book a demo</button>
<a class="a-link" href="/ranking">See a ranking</a>
```

- Not decided: an outlined or quiet second button. Do not invent one. Until it is, make the second action a link in Plus Jakarta Sans 600, as in the example.
- Label: a verb and its object, in sentence case.
- Icon in a button: 12 px from the word, the same colour.
- Arabic button: Azm X 500, the same height.

## Fields

A White sheet on every ground, so the typed text always sits on White.

| Part | Value |
|---|---|
| Height, corner | 48 px, 2 px |
| Label | Above, always visible. Plus Jakarta Sans 600, 13 px, 8 px from the field |
| Typed text | Azm X 400, 17 px, Ink |
| Placeholder | neutral 600 `#565F5A`. An example, never the label |
| Edge | 1 px: neutral 400 `#858D89` on White and Paper, White on the Blue, Ink on the volt |
| Switched off | neutral 100 fill, neutral 200 edge, neutral 700 text |
| Error | 2 px edge in red `#A90F03`, and a message below |

```html
<div class="a-field">
  <label class="a-field__label" for="email">Work email</label>
  <input class="a-field__input" id="email" type="email" aria-invalid="true" aria-describedby="email-error">
  <p class="a-field__error" id="email-error">Enter your work email to continue.</p>
</div>
```

The message says what to do, not what went wrong. Its colour: red on White and Paper, White on the Blue, Ink on the volt. The square "!" beside it takes the same colour.

## Focus

A 2 px line, 2 px away from the control, on keyboard focus only. Never remove it.

| Ground | Ring |
|---|---|
| White, Paper | blue 400 `#6984ED` |
| Blue | White |
| Volt | Ink |
| Ink panel | White |

## Status messages

One colour is added for status, the red, and only for errors. Each status has its own shape and its own word.

| Status | Chip | Colour |
|---|---|---|
| Error | Square with "!" | red `#A90F03` |
| Warning | Triangle with "!" | Ink |
| Success | Square with a check | Blue |
| Note | Square with "i" | neutral 600 |

The message sits on a White sheet: a 1 px neutral 200 outline on White and Paper, 1.5 px Ink on the volt, none on the Blue or an Ink panel. Words are Ink. A form's error summary has a 2 px red outline all round.

**No coloured stripe down one side** of an alert, a card or a row. The chip and the title carry the status.

## Score bands

| Score | Word | Colour | Bars filled |
|---|---|---|---|
| 0 to 2.9 | Poor | red `#A90F03` | 1 |
| 3.0 to 5.9 | Below average | orange `#D75A08` | 2 |
| 6.0 to 7.9 | Average | yellow `#D4C011` | 3 |
| 8.0 to 10 | Strong | green `#088E56` | 4 |

Working: the words. "Average" is the product's own; the others await confirmation.

- A score always has its number, its word and the four-bar mark. The colour only repeats them: the yellow is 1.85:1 on White and cannot stand alone.
- Band colours are for data marks only: bars, the four-bar mark, chart marks. Never a ground, button, link or word, and never text on top.
- Only on White or Paper. On the Blue, the volt or Ink, put the score on a White card with `data-mode="bright"`.
- The band red and the error red are the same colour. Keep a low score and an error message apart.

The four-bar mark is 16 px, with bars 3 px wide:

```html
<span class="a-band" data-band="average">
  <svg class="a-bars" viewBox="0 0 16 16" aria-hidden="true">
    <rect x="0" y="10" width="3" height="6"/>
    <rect x="4.333" y="6.667" width="3" height="9.333"/>
    <rect x="8.667" y="3.333" width="3" height="12.667"/>
    <rect x="13" y="0" width="3" height="16"/>
  </svg>Average</span>
```

Set `data-band` to `poor`, `below-average`, `average` or `strong`.

## Your product's mark

On White and Paper the volt marks one thing: the reader's own product, so they find themselves first.

- A volt fill under the product's **name**, in Ink, Plus Jakarta Sans 700, 3 px and 7 px of space, 2 px corner. Class `a-yours`.
- Once in a view. Never under a score, on a bar or on a row.
- Never on the leader or number 1. If the reader's product ranks first, use no volt at all.
- Nothing else marks first place: no crown, medal, bold row or different colour.
- Exception: where one score alone is the whole image, a volt tag with Ink type sits beside it. The figures stay plain.

## Verdict

Two products side by side, the gap, and what to do.

- A Paper card with 32 px of space (16 px at the sides on a phone), in two equal columns, on phones too.
- Left: the reader's product, with its mark. Right: "The leader" or the product's name, plain.
- Scores in Plus Jakarta Sans 800, about 52 to 56 px, with `/10` at half size.
- A neutral 200 hairline, then "Gap 1.3" and the tag "Fix first".
- "Fix first" is White with a 1.5 px Ink outline, 700 at 14 px. On a 1080 px social canvas or a slide the outline is 2 px: see `templates.md`. Never volt or red.
- Say "Sample data" whenever the numbers are not real.

## Ranking

A White card on Paper. Highest score first. Each row, about 56 px with a neutral 100 hairline: name, bar, score, four-bar mark and word.

- Bar: 14 px tall, in its band's colour, on a neutral 50 track. The full track is 10. Square at the start, 2 px at the end.
- Score: `7.4/10`, 600, tabular, aligned to the end.
- The reader's product has the volt under its name and nothing else.
- On a phone the row becomes two lines: name and score, then bar and word.

```html
<ol class="a-ranking">
  <li class="a-ranking__row" data-band="average" style="--score: 7.4">
    <span><span class="a-yours">Your product</span></span>
    <span class="a-ranking__bar"></span>
    <span class="a-score">7.4/10</span>
    <span class="a-band" data-band="average">…</span>
  </li>
</ol>
```

## Report result

A label, one score at 56 px, its band, and one line to compare it with, such as "Category median 7.1". No frame.

## Score chip

A single number with its label, for covers, openings and social posts. It is not in the CSS file; build it from this.

| Part | Value |
|---|---|
| Size | 56 px tall, 24 px at the sides, 12 px between number and label, 13 px corner |
| Number | Plus Jakarta Sans 800, 28 px, tabular, one decimal |
| Label | Plus Jakarta Sans 600, 20 px |
| On White or Paper chip | Ink number, neutral 600 label |
| On Ink chip | White number, neutral 200 label |
| On volt chip | Ink number, Ink label. The reader's own product only, one in a view |

On a Blue ground use the White chip. There is no Blue chip. No chip marks a leader.

## Accessibility floor

Both tests must pass, on the rendered page, at desktop width and at 390 px.

| Text | WCAG 2.2 | APCA |
|---|---|---|
| Body, small text, labels | 4.5:1 | Lc 75 |
| 16 px at 600 and up, or 24 px and up | 4.5:1, or 3:1 from 24 px | Lc 60 |
| Headlines from 36 px, or 24 px at 700 | 3:1 | Lc 45 |
| Field edges, focus rings, icons | 3:1 | |

- Never put dark text on a mid-tone fill. It can pass WCAG and still be hard to read.
- Never rely on colour alone: add a word, a number or a shape.
- Touch targets are 48 px tall.
- Every field has a visible label. Every input error is tied to its field with `aria-describedby`.
- Respect reduced motion. A state may change colour at once.

## Do not

- Put a coloured stripe or edge on a card, alert or row.
- Add shadows, glows, glass or outlines to make a card stand out.
- Use opacity for a switched-off state or for grey text.
- Put the volt button on White or Paper. There the button is Blue.
- Colour a score's figures or its decimal point.
- Mark number 1.
- Draw a fake screen. Use a real capture, or leave it out and say so.

## Open

| Subject | Status |
|---|---|
| Quiet or outlined button | Not decided |
| Widest web page, breakpoints | Not decided |
| Card and panel corner | Working, 2 px |
| Band words other than "Average" | Working |
| One decimal or two | Working, one |

## Check before you ship

- [ ] Every space is one of the twelve steps.
- [ ] At most one volt mark in each view on White or Paper, and never a volt button there.
- [ ] Scores have a number, a word and a mark.
- [ ] Focus is visible on every ground.
- [ ] Contrast measured on the rendered page, both tests.
- [ ] Looked at on a phone, not only measured.
