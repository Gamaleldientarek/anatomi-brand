# Patterns

The lit grid: six pattern families, their sizes, colourways, tiling, cropping and limits. Read this before placing any texture behind or beside content, on a page, a slide, a post or a cover.

Contents: 1 The idea · 2 The six families · 3 Sizes · 4 Colourways · 5 How to tile · 6 Cropping and placing · 7 What never shares a view · 8 The marks · 9 Do not · 10 Asset index · 11 Open

## 1. The idea

- A pattern is a complete grid of one mark taken from the logo. Every place in the grid holds a mark. A mark is either at rest (faint) or lit (solid).
- Data decides which marks are lit. Nobody places a lit mark for effect.
- One brand colour per field: the rest tone is the same colour at low opacity.
- No mark is picked out. Coming first, leading or scoring highest gives a mark no second colour and no larger size.
- A pattern is texture made of data, not a chart. The shipped tiles are drawn from specimen data with fixed seeds. Never label them as product data and never ask a reader to read a value from them.
- Patterns stand still. No entrance, no lighting up, no drift. The landing page is the one place a bend may be proposed: see `web.md`.

## 2. The six families

| Family | What it means | What the marks are | What lights | Lit |
|---|---|---|---|---|
| Score | How good each part is | Blocks of 5 by 5 cards, one block a product, one card a journey | Cards scoring 6 or more, filled from the foot | 63% |
| Rank | Who leads, and by how much | Rows of standing legs, ten products a ranking, each leg drawn to 10 | Each leg up to its score | 50% |
| Gap | One product against the leader | Pairs of cards, the product in front, the leader behind | The leader's card where it shows: the wider the band, the wider the gap | 46% |
| Journey | How many screens a task takes | Steps along a track, nine places to a track | The screens used | 75% |
| Trend | How a score moves from release to release | Columns of eight levels, sheared along the logo's lean | One level in each column | 12.5% |
| Spread | Where a market's products sit across the scores | Seven columns of five leaning segments, scores 3 to 10 | As many segments as products at that score | 35% |

Choose the family by what the content is about (guidance, read from the meanings above):

| The content says | Use |
|---|---|
| A score, a result, a report | Score |
| A ranking, leaders, a benchmark; the cover and the opening of a landing page | Rank |
| Distance to the leader, what to fix | Gap |
| A flow, steps, screens, an audit of a journey | Journey |
| Change over time, releases | Trend |
| A market, a sector, many products at once | Spread |

Gap is the only name of the third family. In older files it can appear under another name; use Gap.

## 3. Sizes

A size is the number of pixels one card width takes.

| Size | Card width | Gap family | Where (Working) |
|---|---|---|---|
| Open | 48 px | 48 px | Heroes, covers, large fields |
| Regular | 24 px | 24 px | Section bands, slides |
| Dense | 12 px | 20 px | Small cards, small posts |

- Gap is never drawn under 20 px a card width. At 20 px the ring between its two cards is 2 px; below that the ring closes and the pair reads as one blob.
- Nothing is drawn smaller than dense.
- Use the three sizes as they are. Do not scale a tile to an in-between size.

Tile sizes in px, width by height:

| Family | Open | Regular | Dense |
|---|---|---|---|
| Score | 1872 × 1872 | 936 × 936 | 468 × 468 |
| Rank | 2352 × 960 | 1176 × 480 | 588 × 240 |
| Gap | 2592 × 672 | 1296 × 336 | 1080 × 280 |
| Journey | 1764 × 3600 | 882 × 1800 | 441 × 900 |
| Trend | 1764 × 1296 | 882 × 648 | 441 × 324 |
| Spread | 2352 × 1152 | 1176 × 576 | 588 × 288 |

## 4. Colourways

Six, and only six. Contrast is the lit mark against its ground.

| Folder and marks | Ground | Rest opacity | Rest shows as | Lit contrast |
|---|---|---|---|---|
| `ink-on-white` `#14211A` | White `#FFFFFF` | 0.11 | `#E5E7E6` | 16.64:1, Lc 103.6 |
| `blue-on-white` `#3846E6` | White `#FFFFFF` | 0.14 | `#E3E5FC` | 6.59:1, Lc 81.7 |
| `ink-on-paper` `#14211A` | Paper `#F6F3EA` | 0.11 | `#DDDCD3` | 15.00:1, Lc 96.4 |
| `blue-on-paper` `#3846E6` | Paper `#F6F3EA` | 0.15 | `#DAD9E9` | 5.94:1, Lc 74.5 |
| `white-on-blue` `#FFFFFF` | the Blue `#3846E6` | 0.15 | `#5662EA` | 6.59:1, Lc 86.8 |
| `ink-on-volt` `#14211A` | the volt `#BBFF4F` | 0.12 | `#A7E449` | 13.89:1, Lc 91.6 |

- Match the colourway to the section's ground. A tile laid on a different ground has the wrong rest tone.
- The volt is a ground here, never the marks.
- There is no colourway for an Ink ground. Do not make one.
- Patterns take no gradient, so they do not sit on Mist, Blue soft or the Turn.

## 5. How to tile

Colourway files carry their colour. Use them as a CSS background at native size, repeating on both axes with no offset.

```css
.band {
  background-color: #3846E6;
  background-image: url("../assets/patterns/colourways/white-on-blue/anatomi_pattern_rank_regular_white-on-blue.svg");
  background-size: 1176px 480px;   /* the tile's own size, from the table */
  background-repeat: repeat;
}
```

Masters use `currentColor`. Use them inline, or as a mask when the colour comes from a token. As an `<img>` or a background a master paints black.

```css
.field {
  position: relative;
  background: #FFFFFF;
}
.field::before {
  content: "";
  position: absolute;
  inset: 0;
  background: #14211A;
  -webkit-mask: url("../assets/patterns/masters/anatomi_pattern_rank_regular.svg") 0 0 / 1176px 480px repeat;
  mask: url("../assets/patterns/masters/anatomi_pattern_rank_regular.svg") 0 0 / 1176px 480px repeat;
}
```

A master's rest group is fixed at `fill-opacity="0.11"`, which is right for Ink on White or on Paper. For any other pairing inline the file and set the opacity from section 4, or use the colourway file. Prefer the colourway file.

A pattern carries no information, so hide it from assistive technology: `aria-hidden="true"` on an inline SVG, or a CSS background.

In the brand's Figma file each family is a component (`Pattern/Score`, `Pattern/Rank`, `Pattern/Gap`, `Pattern/Journey`, `Pattern/Trend`, `Pattern/Spread`) with a Size property of Open, Regular or Dense. Colour follows the mode of the section it sits in. Place it at its own size and crop with a frame that clips.

## 6. Cropping and placing

- The field runs off every edge of its area. No margin of empty ground between the pattern and the edge of its band.
- Any crop of a tile is valid, because the grid has no centre and no focal mark.
- Where the field ends inside the layout, for example the top of a band along the foot of a page, end it in the clear gap between two rows, on whole marks. Never cut a row in half there.
- Text, buttons and the logo never sit on the marks. Put them on clear ground above or beside the field.
- The pattern stops at the logo's clear space, one card of the logo on every side.
- A White or Paper card may sit in front of a field if the card is opaque and holds the text.
- The proven placing: the Blue, the headline and button on clear ground, and a Rank field in White along the foot, its top edge on a clear row. The cover and the landing page's opening use it.

Where to end a field, measured on the shipped tiles in card widths from the top of the tile:

| Family | Widest clear strip | Comes back every | Regular, centre of the first strip |
|---|---|---|---|
| Score | 8.04 to 9.83, between blocks | 9.75 | 214 px, then every 234 px |
| Rank | 3.75 to 4.25 | 4 | 96 px, then every 96 px |
| Gap | 2.33 to 2.94 | 2.8 | 63 px, then every 67.2 px |
| Journey | 0.75 to 1.25 | 1 | 24 px, then every 24 px |
| Trend | 6.21 to 7.29, between bands | 6.75 | 162 px, then every 162 px |
| Spread | 5.0 to 6.23, between markets | 6 | 135 px, then every 144 px |

Double the pixels for open, halve them for dense; for Gap dense multiply card widths by 20. A field along the foot that starts mid-tile is set with `background-position`. Only Score and Gap have clear vertical strips, so only they can end on whole marks at the side (Score at 7.8 card widths and its multiples). Look at the render before shipping: the cut must pass through no mark.

## 7. What never shares a view

- **Trend and Journey never share a view.** Both are made of the step, so side by side they read as one broken pattern. Treat one page, one slide or one screen as the view.
- **One pattern to a view** (Working).
- A view has one hero ingredient. If it is a pattern, the score, screen or glyph beside it stays small.

## 8. The marks

For checking a drawing, not for making a new one. The unit is one card width.

| Mark | Geometry | Used by |
|---|---|---|
| Card | 1 wide, 29/22 tall, corner 0.24, turned 16.105° clockwise | Score, Gap |
| Leg | 0.49 wide, leaning 26.105° (0.49 across for 1 up), flat ends | Rank, Spread |
| Step | The leg lying down: 0.98 × 0.49 in Journey, 0.49 long in Trend | Journey, Trend |
| Ring | 0.1 of clear ground between a front card and the one behind | Gap |

Only three angles exist: 0°, 16.105° and 26.105°. The grid module of the legs is 0.245.

Counts in one tile: Score 530 cards, Rank 512 shapes, Gap 279, Journey 2,079 steps, Trend 1,632, Spread 708.

## 9. Do not

- Use the volt as the colour of the marks, or light one mark in the volt.
- Enlarge, recolour or outline one mark to signal a leader, a winner or number 1.
- Put type, a logo, a button or a data figure on the marks.
- Scale, rotate, skew, stretch or mirror a tile, or change its opacity.
- Add strokes, gradients, shadows, blur or a second colour.
- Animate it: no fade in, no lighting sequence, no parallax, no loop.
- Draw a new family, or a layered, isometric or textile version of one. Other families were drawn and turned down. Ask before proposing a seventh.
- Draw Gap under 20 px a card width.
- Present a pattern as a chart with real data. For data, use a chart (see `charts-and-glyphs.md`).

## 10. Asset index

All under `assets/patterns/`. 126 SVG files, 5.36 MB in all. Each has a title and a description, no font, no link and no script.

| Folder | Files | Name |
|---|---|---|
| `masters/` | 18 | `anatomi_pattern_<family>_<size>.svg` |
| `colourways/ink-on-white/` | 18 | `anatomi_pattern_<family>_<size>_ink-on-white.svg` |
| `colourways/blue-on-white/` | 18 | `anatomi_pattern_<family>_<size>_blue-on-white.svg` |
| `colourways/ink-on-paper/` | 18 | `anatomi_pattern_<family>_<size>_ink-on-paper.svg` |
| `colourways/blue-on-paper/` | 18 | `anatomi_pattern_<family>_<size>_blue-on-paper.svg` |
| `colourways/white-on-blue/` | 18 | `anatomi_pattern_<family>_<size>_white-on-blue.svg` |
| `colourways/ink-on-volt/` | 18 | `anatomi_pattern_<family>_<size>_ink-on-volt.svg` |

`<family>` is `score`, `rank`, `gap`, `journey`, `trend` or `spread`. `<size>` is `open`, `regular` or `dense`.

Ship only the tiles a page uses. Serve them compressed: they are long lists of similar shapes.

## 11. Open

- Right-to-left versions are not built. On a right-to-left page use the tiles as they are and do not mirror them.
- Where each size goes, and one pattern to a view, are working rules.
- Seams were checked in Chrome. Print, Safari and Firefox are not measured: check before a large print run.
