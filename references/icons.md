# Icons

Which icon set to use where, and how Anatomi's own 18 icons are drawn, named and placed. Read this before adding any icon to an interface, a page or a slide.

## 1. Two sets, two jobs

| | Interface icons | Anatomi's own icons |
|---|---|---|
| Set | Tabler Icons 3.55.0, outline | 18 icons, `assets/icons/` |
| For | Controls and signs: menu, search, close, arrow, filter, download, status | Ideas that belong to the brand: dimensions, sectors, the method |
| Sizes | 16 px and up | 24 px and up |
| Stroke | 2 on a 24 grid | 2 on a 24 grid |

- Anything under 24 px is Tabler, always. The brand icons are not drawn for it.
- Anything that acts on the interface is Tabler, at every size.
- Do not mix in a third set, even if an existing page uses one.

An icon is not a chart glyph. A glyph pictures a question about data and has tones (see `charts-and-glyphs.md`). An icon names a thing and is one line weight.

## 2. Tabler in the interface

- Install `@tabler/icons` (SVG) or a framework package such as `@tabler/icons-react`, version 3.55.0.
- MIT licence. Keep its copyright notice with any copies you ship.
- Outline by default, stroke 2, round caps and joins.
- The filled version of the same icon marks a chosen state only: a saved bookmark, the current page. Never use filled as decoration.
- Keep stroke 2 at every size. At 16 px the line still reaches 3:1 on White and on the Blue. A thinner stroke does not.
- Tabler's corners run near 0.20 of the short side, close to the logo card's 0.24, so the two sets sit together.

```jsx
import { IconBookmark, IconBookmarkFilled } from "@tabler/icons-react";

<button aria-pressed={saved} aria-label="Save this benchmark">
  {saved ? <IconBookmarkFilled size={20} /> : <IconBookmark size={20} stroke={2} />}
</button>
```

## 3. The 18 brand icons

**Scoring dimensions**

| File | Stands for | Drawn as |
|---|---|---|
| `usability` | Usability | A pointer on a card |
| `utility` | Utility | A wrench |
| `accessibility` | Accessibility | A figure with arms out, in a card |
| `visual-design` | Visual design | A circle behind a card |
| `ux-writing` | UX writing | A field with words and a text cursor |

**Sectors**

| File | Stands for | Drawn as |
|---|---|---|
| `banking` | Banking | A building with a pediment and three columns |
| `fintech` | Fintech | A payment card |
| `telecom` | Telecom | A mast with its signal |
| `insurance` | Insurance | An umbrella |
| `airlines` | Airlines | A plane from above |

**The product and the method**

| File | Stands for | Drawn as |
|---|---|---|
| `score` | The score | A gauge open at the foot, the needle past the middle |
| `compare` | Two screens side by side | Two equal cards |
| `expert` | Expert-scored | A person with a check |
| `ai` | AI organises | A spark and a plus |
| `journey` | A journey | A route from a start to a screen |
| `benchmark` | The benchmark | Three stacked cards |
| `fix-first` | What to fix first | A list in order of weight, with an arrow |
| `local-global` | Local eyes, global benchmark | A pin on a globe |

Notes on meaning:

- `benchmark` is the body of scored products. Call it the benchmark, never a library or a repository.
- `ai` says that AI organises. Experts score. Never place `ai` beside a score as if it produced it.
- `compare` is only this icon's name. The pattern and glyph family about distance to the leader is called Gap.
- A sector icon does not claim that the sector is covered. Check the claim before listing sectors.

## 4. The drawing rule

Use this to check a file or to brief a new icon. Do not draw one without asking.

- A 24 unit square, marks kept inside 2 to 22.
- One line of 2 units in `currentColor`, round caps and joins, no fill except dots.
- A container (screen, card, field, payment card) is the logo's card: outer corner 0.24 of its short side.
- Where one shape passes behind another, its line stops one unit short of the front line, with a round end. No overlapping lines.
- A dot is a filled circle 3 units across, or a point the width of the line.
- One idea an icon. No text, no second tone, no colour inside.

## 5. Placing a brand icon

The files have a `viewBox` and no width or height, so size comes from CSS. Inline them so the colour follows the text.

```html
<li class="dimension">
  <svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><!-- contents of anatomi_icon_usability.svg --></svg>
  <span>Usability</span>
</li>
```

```css
.icon { width: 24px; height: 24px; flex: none; color: #14211A; }
.on-blue .icon { color: #FFFFFF; }
```

| Ground | Icon colour |
|---|---|
| White, Paper, Mist | Ink `#14211A` |
| The Blue | White |
| The volt | Ink |
| Ink panel | White |

- The icon takes the colour of the text it stands beside. Do not give it a colour of its own.
- The volt is never an icon colour on a light ground, and no brand icon sits in a volt block. A small Tabler arrow or sign in Ink may sit inside a volt tag. Score colours never colour an icon.
- Good sizes are 24, 32 and 48 px. Scaling up thickens the line with the shape: let it, do not reset the stroke.
- A brand icon always stands beside its word. When the word is there, hide the icon from assistive technology with `aria-hidden="true"`.
- A button that holds only an icon needs an `aria-label` and a target of at least 24 by 24 px, 48 by 48 px for a main control.
- Do not build a feature grid that rests on icons alone. A real screen, a score or a glyph says more (see `imagery.md`).

In a right-to-left layout, Tabler's arrows and chevrons flip with the reading direction. Whether any brand icon flips is not decided: leave them as drawn.

In the brand's Figma file the 18 icons are components named `Icon/<Name>`, coloured by the text role, so they follow the section's mode.

## 6. Do not

- Draw, generate or borrow a brand icon beyond the 18. Use Tabler, or ask.
- Use a brand icon under 24 px, or in a control.
- Use an icon where a status needs a word. Errors, warnings and success carry a shape and a word.
- Use emoji as icons.
- Redraw the logo as an icon. The mark has its own files.

## 7. Asset index

`assets/icons/anatomi_icon_<name>.svg`, 18 files, 7 KB in all:

`accessibility` `ai` `airlines` `banking` `benchmark` `compare` `expert` `fintech` `fix-first` `insurance` `journey` `local-global` `score` `telecom` `usability` `utility` `ux-writing` `visual-design`

Tabler is not shipped here: install it from its package.

## 8. Open

- Whether any brand icon flips in a right-to-left layout.
- Print sizes are not decided.
- The exact meaning is fixed by the tables above. If a page needs an idea outside them, write the word and leave the icon out.
