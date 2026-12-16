# Imagery

What an Anatomi image is made of, how screens, verdicts and scores are shown, which fields and gradients sit behind them, and what is never used. Read this before making or choosing any picture, hero, social post, cover or slide image.

Contents: 1 The rule · 2 The five ingredients · 3 Screens · 4 The pair and its verdict · 5 A score as the image · 6 Fields and gradients · 7 By format · 8 Numbers and names in images · 9 Generated images · 10 Do not · 11 Open

## 1. The rule

Evidence, not illustration. Every image is made of the product or of its data, and nothing is drawn. If an idea cannot be shown with the five ingredients, say it in words.

## 2. The five ingredients

| Ingredient | What it is | See |
|---|---|---|
| Real product screens | Captures of real products, in plain frames | Section 3 |
| The score as a numeral | `7.4/10`, large, plain | Section 5 |
| Chart glyphs | 36 one-ink glyphs, each a question | `charts-and-glyphs.md` |
| Patterns of data | The lit grid, six families | `patterns.md` |
| Fields of one colour family | White, Paper, the Blue, the volt, three gradients | Section 6 |

- One hero ingredient to a view. The others stay small or stay out.
- Bright first: White or Paper is the default ground. The Blue and the volt are for selected sections.
- The signature image is the pair: two screens side by side with one verdict. Use it when the message is comparison.

## 3. Screens

- Use real captures of real products. Keep them as captured: no retouching, no recolouring, no redrawn interface.
- Upright and square to the page. Never tilted, turned in space or fanned out.
- Whole, or cut on a straight edge where the layout needs it. A cut runs parallel to the screen's edge.
- The frame corner is **0.024 of the capture's short side**: 19.6 px on a capture 817 px across, 9 px on one 375 px across. The logo card's 0.24 corner is wrong here, because it cuts interface away.
- No phone, laptop or browser frame drawn around a capture.
- A hairline separates a White screen from a White ground. Give both screens of a pair the same line.

```css
.capture {
  --short: 320px;                          /* the capture's short side as shown */
  width: var(--short);
  border-radius: calc(var(--short) * 0.024);
  overflow: hidden;
  box-shadow: 0 0 0 1px #E5E9E7;           /* neutral 100 hairline, not a shadow */
}
.capture img { display: block; width: 100%; height: auto; }
```

**Notes on a screen.** A plain Ink leader line from the point to a short label in Ink. Five at most. No numbered dots, no volt dot, and none marked as first.

**Alt text.** Say which screen it is and what the reader should see in it: "Transfer screen, the fee appears only after the last step."

**No real screen yet?** A stand-in is for internal layout only. Label it "Sample screen" and never hand it over as finished work. Do not invent a product's interface and present it as real.

When a screen is shown only as a shape, for example in a small diagram, use two cards of the logo's proportion: 1 wide, 29/22 tall, corner 0.24 of the width, 0.1 of the width between them.

## 4. The pair and its verdict

Two screens in reading order, then one verdict under or beside them.

| Part | Light view, White or Paper |
|---|---|
| Your product's name or label | Ink on a volt fill, Plus Jakarta Sans 700, corner 2 px |
| The other product's name | Plain Ink, same size and weight position |
| Both scores | Plain Ink, same size |
| The gap | Ink, with a true minus or a plus |
| "Fix first" tag | White, Ink text, Ink outline 1.5 px, corner 2 px |

- The volt sits behind the name, never behind the score and never on the tag. It is the only volt in the view.
- If your product ranks first, there is no volt in the view.
- Both screens get the same size and treatment. The leader gets no mark of any kind.
- A colour band or a ranking bar in the verdict follows the score colours in `charts-and-glyphs.md`.

```html
<div class="verdict">
  <section>
    <figure class="capture"><img src="transfer-a.png" alt="Transfer screen of Product A"></figure>
    <p><span class="yours">Product A</span></p>
    <p class="score">6.1/10</p>
    <p class="tag">Fix first: accessibility</p>
  </section>
  <section>
    <figure class="capture"><img src="transfer-b.png" alt="Transfer screen of Product B"></figure>
    <p>Product B</p>
    <p class="score">8.4/10</p>
  </section>
  <p class="note">Sample data</p>
</div>
```

```css
.yours { display: inline-block; padding: 3px 7px; border-radius: 2px; background: #BBFF4F; color: #14211A; font-weight: 700; }
.tag   { display: inline-block; padding: 7px 10px; border: 1.5px solid #14211A; border-radius: 2px; background: #FFFFFF; color: #14211A; font-weight: 700; }
.score { color: #14211A; font-variant-numeric: tabular-nums; }
```

## 5. A score as the image

When one score is the whole image:

- The figures are plain: White on the Blue, Ink on White. Plus Jakarta Sans 800, tabular.
- A volt tag always stands beside the score, with Ink type, Plus Jakarta Sans 600, corner 2 px. It says what the number means: the band word, or what to fix, for example "Strong" or "Fix first: accessibility".
- The tag is the view's one volt mark.
- The decimal point is never coloured. No digit is coloured, outlined or filled with a pattern.
- Name the product or the journey, and the date, in small text.

This tag and the verdict's tag differ on purpose. A lone score has no product name to carry the accent, so the tag carries it. In a verdict the name carries it, so the tag is White.

## 6. Fields and gradients

Flat fields: White `#FFFFFF`, Paper `#F6F3EA`, the Blue `#3846E6`, the volt `#BBFF4F`. One field to an image. Do not split an image into two brand colours.

Three gradients exist, each inside one hue:

| Gradient | From, to | Use | Type on it |
|---|---|---|---|
| Mist | `#C1CEF7` to White, top to bottom | Light heroes | Ink only |
| Blue soft | `#6984ED` to the Blue, flat Blue from 60% down | Small fields and tiles | White, on the flat part only |
| The Turn | White to the Blue | Once on a page, at the close, into a Blue section | One White headline, in the last third only |

- The Turn is at least 480 px tall on a laptop and 440 px on a phone. It starts from White, never from Paper, and never goes into or out of the volt.
- The exact stops are in `../assets/tokens/anatomi-tokens.css`: `--gradient-mist`, `--gradient-blue-soft`, `--gradient-turn`. Use those. Two stops alone give a muddy middle.
- No other gradient: none across two hues, none from blue to green, none from Ink with a blue glow, no mesh, no noise.
- Every other change of ground is a clean cut.

## 7. By format

| Format | Ground | Hero |
|---|---|---|
| Landing page opening (Working: the page's direction is open, see `web.md`) | The Blue | The headline, with a Rank pattern in White along the foot, then a sample result on a White card |
| Document or guideline cover | The Blue | The White logo and title, a Rank pattern along the foot |
| Deck title slide | White | The main lockup with a Gap pattern at the right: see `templates.md` |
| Social post, one score | The Blue | The score and its volt tag |
| Social post, a verdict | White | The pair |
| Social post, news | The volt | Ink headline |
| Deck close | Flat Blue | The line, a volt button and the web address |
| Email header | White | The Ink logo over a hairline |

## 8. Numbers and names in images

- A number in an image is real, dated and named, or it is labelled "Sample". There is no third state.
- Product metrics such as how many apps, screens or journeys are covered need a dated source from the brand owner. Without one, do not put one in an image.
- Showing another company's screen or name in marketing needs permission, which is Open. Until then use the reader's own product, or an invented name labelled as a sample.
- Put text in the page, not in the bitmap, wherever the format allows.

## 9. Generated images

- Do not generate screens, people, objects, scenes or illustrations. They are outside the five ingredients.
- Generated gradients are not part of the decided system. Build the three gradients from their stops.
- If someone supplies a generated texture for a document, ask before using it. Measure it first: one hue, the Blue's, with no second colour, and text contrast checked at the worst point behind the type.

## 10. Do not

- Illustration of any kind: flat, 3D, isometric, line characters, mascots, blobs.
- Stock photography, portraits, handshakes, people pointing at screens.
- Device mock-ups, floating phones, tilted screens, a wall or a mosaic of small screens.
- Radar charts as a large image on a dark ground.
- Glow, glass, long shadows, light streaks.
- The volt as type, a line, a bar or a button on White or Paper.
- Marking the leader, or number 1, in any image.
- A decorative icon or glyph at hero size without the question it answers.

## 11. Open

- Real product screens for the brand's own materials are still to be supplied.
- Permission to show third-party screens and names.
- Photography of people has no rule because it is not used. Ask if a format demands it.
