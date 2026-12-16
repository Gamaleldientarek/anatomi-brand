# Charts and chart glyphs

The 36 chart glyphs in eight families, the score and review colours, and the rules for drawing a real chart. Read this before placing a glyph, colouring a score or building any chart, ranking or result view.

Contents: 1 Glyph or chart · 2 The eight families · 3 The 36 glyphs · 4 Construction and sizes · 5 Tones and grounds · 6 How to place a glyph · 7 Score colours · 8 Review colours · 9 Drawing a score · 10 Your product and the leader · 11 Chart rules · 12 Asset index · 13 Open

## 1. Glyph or chart

| | Chart glyph | Chart |
|---|---|---|
| What it is | An image of a question, drawn from made-up values | Real data a reader can read |
| Colour | One ink in two or three tones | Ink and neutrals, plus score colours on score marks |
| Numbers, labels, legend | None inside it | Required |
| Weight | Heavy, 2.5 units on 24 | Light marks, thin rules |

A glyph never stands in for data. Never put a real number beside a glyph in a way that suggests the glyph shows it.

## 2. The eight families

Choose the family by the question the reader is asking.

| Family | Question | Use when | Not when |
|---|---|---|---|
| Score | How good is it? | One product's score, or its five dimensions | Two or more products are compared: use Rank or Gap |
| Rank | Who leads? | The order is the message | The distance matters more: use Gap |
| Gap | How far behind? | The difference to the leader or to a target | Many products are ranked: use Rank |
| Trend | Where is it heading? | One measure over time or across releases | There is only one point in time |
| Distribution | How is the field spread? | Where one product sits among many | Only a handful of named products: use Rank |
| Composition | What is it made of? | The parts add up to one whole | The parts do not add up, or the sets overlap |
| Journey | How does the flow run? | Screens and steps in sequence, a branching flow | Flow volumes or step times would be stated as facts |
| Coverage | How much do we cover? | The size and reach of the benchmark | Only beside a dated, sourced figure |

The five scoring dimensions are usability, utility, accessibility, visual design and UX writing.

## 3. The 36 glyphs

The solid mark is the answer to the glyph's question. It never means "first" or "best". P marks a glyph that uses the pale tone.

| Glyph | Its question | The solid mark |
|---|---|---|
| Score: Gauge (P) | What is the score out of ten? | The filled arc |
| Score: Pips (P) | How many points of ten? | The last point reached |
| Score: Radar | How does it score on five dimensions? | The weakest dimension |
| Score: Dimensions (P) | Which dimension holds it back? | The lowest row |
| Rank: Columns | Where do we rank? | Your product, the third bar |
| Rank: Bars | Where do we stand? | Your bar, third of four |
| Rank: Lollipop | How close is the field? | Your product, third |
| Rank: Bump | Who moved up? | The product climbing from third to second |
| Gap: Lead | How big is the gap to No. 1? | The gap |
| Gap: Target | How far to the target? | The target line |
| Gap: Delta | Where are we ahead, where behind? | The widest shortfall |
| Gap: Dumbbell | How far apart, item by item? | The row with the widest gap |
| Gap: Closing | Is the gap closing? | Your line |
| Trend: Line | Is it improving? | Where it stands now |
| Trend: Area (P) | How much has built up? | Where it stands now |
| Trend: Step | What changed at each release? | Where it stands now |
| Trend: Band | Is it inside the usual range? | The reading outside the limits |
| Distribution: Histogram | Where does the field sit? | Your bin |
| Distribution: Barcode | Where do the others cluster? | Your tick |
| Distribution: Box | What is the typical range? | The outlier |
| Distribution: Scatter | How do two measures relate? | The product apart from the rest |
| Distribution: Heat (P) | Where does it concentrate? | The peak |
| Composition: Segments | How does the whole split? | The largest part |
| Composition: Stack (P) | How does the mix change? | The part that grew |
| Composition: Treemap (P) | How big is each part? | The part in question |
| Composition: Waterfall | What adds up to the total? | The total |
| Composition: Butterfly | How do two groups compare? | The row where the second group leads |
| Journey: Screens | Which screen holds it back? | The weakest screen |
| Journey: Path | How many steps does it take? | The shortest path |
| Journey: Split (P) | Where does the flow split? | The main path |
| Journey: Time | Which step takes longest? | The longest step |
| Coverage: Matrix (P) | Which apps and journeys are covered? | The newest entry |
| Coverage: Share (P) | How big is our share? | Your part |
| Coverage: Overlap (P) | What do both cover? | The shared part |
| Coverage: Depth (P) | How deep does it go? | The entry in question |
| Coverage: Sizes | How big is each set? | The smallest set |

## 4. Construction and sizes

- A square cell of 24 units. Marks stay inside 2 to 22. The gap between marks is 1 unit.
- A data line is 2.5 units, a reference line 1 unit. An end point has a radius of 2.5, a dot in a field 1.5. Ends and joins are round. No dashes.
- Corners are 0.24 of the mark's own short side, the logo card's ratio. Bars stand square on the baseline. Parts of one whole round only their outer corners.
- Smallest size 24 px, for all 36. Under that, eight of them lose their form. There is no 16 px cut: use an interface icon instead (see `icons.md`).
- Beside a heading or in a list: 32 or 48 px.
- As a hero: in a card of the logo's proportion, 22 wide by 29 tall, corner 0.24 of the width. The cell takes 18 of the 22 parts. The glyph's name sits in the band of 7 parts below.

## 5. Tones and grounds

One ink, up to three tones. Each tone is a group with a class.

| Class | Opacity | Role | Contrast, Ink on White | Ink on Paper | White on Ink |
|---|---|---|---|---|---|
| `tone-signal` | 1 | The answer, exactly one a glyph | 16.64:1 | 14.99:1 | 16.64:1 |
| `tone-data` | 0.61 | The data | 4.60:1 | 4.45:1 | 6.90:1 |
| `tone-rest` | 0.34 | Scale, rest or lowest step, in 12 glyphs | 2.12:1 | 2.09:1 | 3.08:1 |

- The pale tone is a plain fill. Do not outline it. It carries nothing the reader must see to get the answer.
- On the Blue use White, two tones only: set the mid tone to 0.56 (3.14:1). The 12 glyphs marked P never go on the Blue.
- Blue on White also takes two tones only, mid at 0.62 to 0.66. Blue on Paper cannot hold two tones: use Ink.
- Glyphs stay one ink. Never use score colours, the volt or a second colour inside one.

## 6. How to place a glyph

Inline the file, or use it through `<symbol>` and `<use>`, so the ink follows `color`. As an `<img>` or a background it paints black.

```html
<figure class="glyph">
  <svg viewBox="0 0 24 24" aria-hidden="true"><!-- contents of anatomi_glyph_gap_01_lead.svg --></svg>
  <figcaption>How big is the gap to No. 1?</figcaption>
</figure>
```

```css
.glyph svg { width: 48px; height: 48px; color: #14211A; }
.glyph .tone-data { opacity: var(--mid, 0.61); }
.on-blue .glyph svg { color: #FFFFFF; }
.on-blue .glyph { --mid: 0.56; }
```

- The glyph carries no number, label, axis or legend. Its name or question sits beside it in a page text colour, never in a glyph tone.
- A single score is set as a number first. Gauge, Pips and Share never replace the number.
- Hide the glyph from assistive technology when the question is written beside it. Otherwise keep its title and `role="img"`.

## 7. Score colours

For drawn scores only: a ranking bar, a gauge arc, the four-bar mark, a score point in a chart.

| Band (Working) | Range (Working) | Colour | Token |
|---|---|---|---|
| Poor | 0.0 to 2.9 | `#A90F03` | `--color-score-poor` |
| Below average | 3.0 to 5.9 | `#D75A08` | `--color-score-below-average` |
| Average | 6.0 to 7.9 | `#D4C011` | `--color-score-average` |
| Strong | 8.0 to 10 | `#088E56` | `--color-score-strong` |
| Empty part of a mark | | `#E5E9E7` | `--color-score-empty` |
| Track behind a bar | | `#F4F8F6` | `--color-score-track` |

The four colours are decided. The band words and the cut-offs are starting points that the product team confirms.

- Colour never stands alone. Beside every coloured mark write the number and the band word, in Ink.
- The figure itself is never coloured, and no text sits on a score colour.
- Draw score marks on White or Paper only. On the Blue, on the volt or on Ink, put them in a White card.
- Use the full colour, never a tint or a transparency.
- Yellow is 1.85:1 on White, so it cannot carry meaning without its number and word.
- Score colours are for data marks only: never a ground, a button, a link, a border or a word.
- The Blue marks no score. It means action and brand.

**The four-bar mark** (Working in its final drawing). A 16 px box, four bars each 3 px wide, 6, 9.33, 12.67 and 16 px tall, standing on one baseline. Poor fills one bar, Below average two, Average three, Strong four. The rest take the empty colour. It lets a reader who cannot tell the colours apart read the band.

## 8. Review colours

| Review | Colour | Token |
|---|---|---|
| Complaint | `#A90F03` | `--color-review-complaint` |
| Mixed | `#A7AEAA` | `--color-review-mixed` |
| Praise | `#088E56` | `--color-review-praise` |

- Show a split as one segmented bar with 2 px gaps, and write the share of each part in Ink beside it.
- A review tag carries a sign as well as a colour: minus, tilde or plus (Working in its final drawing).
- Red `#A90F03` is also the interface's error colour. Do not put an error message beside a Poor score without words that tell them apart.

## 9. Drawing a score

- The number comes first and largest. Plus Jakarta Sans, tabular figures, Western digits in both languages.
- One decimal (Working): `7.4`, `8.0`. The scale follows with no space: `7.4/10`.
- The decimal point is never coloured. The figures are Ink on White, Paper and the volt, and White on the Blue.
- A change takes a true minus, U+2212, or a plus: `−0.6`, `+1.3`.
- In a right-to-left line isolate it: `<bdi dir="ltr">7.4/10</bdi>`.
- A ranking bar starts at zero, runs to ten, and takes the colour of its band. Every bar in a ranking follows the same rule, the reader's own and the leader's alike.

```html
<li class="row">
  <span class="name">Product B</span>
  <span class="track"><i style="width:74%;background:var(--color-score-average,#D4C011)"></i></span>
  <span class="score">7.4/10</span>
  <span class="band">Average</span>
</li>
```

**Score chip.** A small block with a value and a label, for a result at a glance. 56 px high, 24 px at the sides, 12 px between, corner 13 px (0.24 of the height). Value Plus Jakarta Sans 800 at 28 px, label 600 at 20 px.

| Ground of the chip | Value | Label |
|---|---|---|
| White or Paper | Ink | Neutral 600 |
| Ink | White | Neutral 200 |
| The volt | Ink | Ink |

One volt chip in a view at most, for the reader's own product. It never marks a leader.

## 10. Your product and the leader

- **Nothing marks number 1.** No crown, no volt, no heavier bar, no larger type, no badge for the leader. Its position already says it.
- On White and Paper the reader's own product is marked with the volt as a fill behind its name or label, with Ink type on it. Corner 2 px. Once in a view.
- The volt never sits behind a score, and is never a bar, a line or a text colour on a light ground.
- If the reader's product ranks first, leave the volt out of the view.
- In a verdict the "Fix first" tag is White with an Ink outline.

## 11. Chart rules

- One chart answers one question. Write the question or the finding as the title.
- Label marks directly. Use a legend only when direct labels cannot fit.
- Axis lines, ticks and neutral marks take neutral 400 `#858D89` or darker, which holds 3:1. Text takes neutral 600 or Ink.
- Bars start at zero. Scores always run on the full scale of ten.
- Highlight with Ink against neutrals. Do not bring in a new hue to highlight.
- More than three series: split into small multiples. A categorical palette for more than three series is not decided.
- Mark sample values "Sample data" on the chart itself. Real values carry the source and the date.
- Product metrics such as the number of apps, screens or journeys covered need a dated source from the brand owner. Without one, do not state them.
- Keep every value in the page as text, or in a table beside the chart.

Never: pie, donut, dual axis, 3D, hatching or texture fills, gradients in marks, radar as a large image on a dark ground, colour alone to tell two series apart, a leader highlight.

Motion for bars and scores is in `motion.md`.

## 12. Asset index

`assets/chart-glyphs/`, 36 SVG files, 31 KB in all. Name: `anatomi_glyph_<family>_<number>_<name>.svg`.

| Family | Files |
|---|---|
| `score` | `01_gauge` `02_pips` `03_radar` `04_dimensions` |
| `rank` | `01_columns` `02_bars` `03_lollipop` `04_bump` |
| `gap` | `01_lead` `02_target` `03_delta` `04_dumbbell` `05_closing` |
| `trend` | `01_line` `02_area` `03_step` `04_band` |
| `distribution` | `01_histogram` `02_barcode` `03_box` `04_scatter` `05_heat` |
| `composition` | `01_segments` `02_stack` `03_treemap` `04_waterfall` `05_butterfly` |
| `journey` | `01_screens` `02_path` `03_split` `04_time` |
| `coverage` | `01_matrix` `02_share` `03_overlap` `04_depth` `05_sizes` |

## 13. Open

- Band words and cut-offs, the number of decimals, and the final drawing of the four-bar mark and review tags.
- A colour set for charts with more than three series.
- Whether the product reports flow volumes, step times or a score for each release. Until confirmed, do not show them as real.
- Right-to-left mirroring of the glyphs. Use them as drawn.
- `currentColor` and group opacity are not tested in slide software. Export to PNG or PDF if an import loses them.
