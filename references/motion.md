# Motion

The motion system: durations, curves, travel, how a score, a pair, a bar and a button move, and what happens with reduced motion. Read this before animating anything in a page, a product screen or a video.

Contents: 1 Character · 2 Durations and travel · 3 Curves · 4 Blocks arriving · 5 The score · 6 The pair · 7 Buttons and fields · 8 What stays still · 9 Reduced motion · 10 The shipped files · 11 By hand · 12 Check before shipping · 13 Open

## 1. Character

Calm and exact. Motion shows the order to read in and then stops. It adds no meaning: everything it says is also on the still page.

- Every number is in the page, at its true value, before anything moves.
- One group moves at a time.
- Nothing bounces or overshoots. A bar that swings past its score shows a score the product does not have.
- Nothing singles out number 1. The leader arrives like every other row.
- Nothing loops, and nothing runs past 5 seconds.

## 2. Durations and travel

Each duration is a spacing step read as 20 ms a pixel, so distance and time always agree.

| Token | Time | Step | For |
|---|---|---|---|
| `--duration-press` | 80 ms | 4 px | Hover; the delay between the two screens of a pair |
| `--duration-state` | 160 ms | 8 px | Release, small changes of state, fades, reduced motion |
| `--duration-enter` | 240 ms | 12 px | A verdict, a menu, a small panel |
| `--duration-move` | 320 ms | 16 px | A card, a screen |
| `--duration-reveal` | 480 ms | 24 px | A large section |
| `--duration-fill` | 640 ms | 32 px | A bar drawing, a score counting |

- Things travel 8, 12, 16 or 24 px and nothing else, each in its own time from the table. 24 px is the limit.
- Things rise into place: they start below and move up while they fade in.
- Do not stretch a duration for effect. If it feels fast, move less.

## 3. Curves

| Token | Value | For |
|---|---|---|
| `--ease-settle` | `cubic-bezier(0.2, 0, 0, 1)` | Every arrival and every change of state |
| `--ease-leave` | `cubic-bezier(0.4, 0, 1, 1)` | Only what leaves for good |

What leaves goes one step faster than it came: a panel that entered in 240 ms over 12 px leaves in 160 ms over 8 px.

## 4. Blocks arriving

- A card rises 16 px in 320 ms. A small panel rises 12 px in 240 ms. A large section rises 24 px in 480 ms.
- A block arrives once, the first time it comes into view. It does not replay on the way back up.
- Rows of a ranking arrive together as one block. Their bars then draw together.
- The volt behind a product's name arrives with its row. It never appears later, and never pulses.
- The first screen of a page must be readable without waiting. Do not hold back the headline.

## 5. The score

A score counts up from 0.0 to its value in 640 ms on the settle curve, once, while its bar draws over the same time.

| Elapsed | 0 ms | 80 | 160 | 240 | 320 | 480 | 640 |
|---|---|---|---|---|---|---|---|
| Shown for 7.4 | 0.0 | 1.9 | 4.5 | 5.8 | 6.5 | 7.2 | 7.4 |

- The true figure stays in the page from the first frame, so a screen reader, a search engine and a copied line read `7.4`. The count is a visual copy laid over it.
- Figures are tabular and the space is the final one, so nothing around the score shifts.
- The count starts after the card that holds it has landed.
- The bar draws from the reading edge: from the left, or from the right in a right-to-left page. Its colour is the final band colour from the first frame. It does not pass through the other bands.
- "/10", the band word and the label do not move.
- Only a score counts. Dates, prices and counts of things appear at their value.

## 6. The pair

Two screens, then one verdict, 640 ms in all.

| Part | Starts | Moves | Takes | Ends |
|---|---|---|---|---|
| First screen | 0 ms | Up 16 px | 320 ms | 320 ms |
| Second screen | 80 ms | Up 16 px | 320 ms | 400 ms |
| Verdict | 400 ms | Up 12 px | 240 ms | 640 ms |

- The order is the reading order, so on a right-to-left page the right screen comes first. The score never decides the order.
- Both screens move in exactly the same way.
- Scores inside the verdict start counting once it has landed.

## 7. Buttons and fields

Only colour changes. A button never moves, grows, sinks or casts a shadow.

| Event | Time |
|---|---|
| Hover | 80 ms |
| Press | At once, in the same frame |
| Release | 160 ms |
| Focus ring | At once, never faded in |

| Section | Default | Hover | Pressed | Label | Focus ring |
|---|---|---|---|---|---|
| White, Paper | `#3846E6` | `#2A2CCC` | `#1F20A1` | White | `#6984ED` |
| The Blue | `#BBFF4F` | `#9CDD1B` | `#89C50F` | Ink | White |
| The volt | `#14211A` | `#303934` | `#424B46` | `#BBFF4F` | Ink |

An error message appears in place with a 160 ms fade. Do not shake the field.

## 8. What stays still

- Patterns, always. No entrance, no lighting up, no parallax.
- The gradients. The Turn scrolls with the page and nothing in it animates.
- The logo. It never draws itself, spins or splits into its two cards.
- Captured screens, once they have landed.
- Body text. Do not animate words or letters.

## 9. Reduced motion

With `prefers-reduced-motion: reduce`:

- Nothing travels. Each arrival is a 160 ms fade in place, and a pair arrives together.
- Scores and bars are at their value at once. No count.
- Button colours still change.

## 10. The shipped files

`assets/motion/anatomi-motion.css` and `assets/motion/anatomi-motion.js`. No dependencies. They do everything in sections 4 to 6 and 9.

```html
<link rel="stylesheet" href="assets/motion/anatomi-motion.css">
<script src="assets/motion/anatomi-motion.js" defer></script>

<div data-anm="rise">
  <span data-anm="score">7.4</span>/10
  <span data-anm="bar" style="height:16px;background:#F4F8F6"><i style="width:74%;background:#D4C011"></i></span>
</div>

<div data-anm="pair">
  <figure data-anm="screen">...</figure>
  <figure data-anm="screen">...</figure>
  <div data-anm="verdict"><span data-anm="score">6.1</span>/10</div>
</div>
```

| Attribute | Does |
|---|---|
| `data-anm="rise"` | Rises 16 px in 320 ms. Add `data-anm-step="enter"` for 12 px or `"reveal"` for 24 px |
| `data-anm="pair"` | Runs the sequence in section 6 on its `screen`, `screen` and `verdict` children |
| `data-anm="score"` | Counts up. Holds only the figure, such as `7.4`; anything else is left alone |
| `data-anm="bar"` | Draws its first child, whose width is set inline at the true value |
| `.anm-button` | The button timing of section 7; set the colours yourself |
| `.anm-leaving` | Add it to send a block away, then remove the block on `animationend` |

- The order in the source is the order of arrival. Set `dir="rtl"` on the page and the layout and the bars follow.
- Scores and bars inside a `rise` or a `pair` wait until it has landed.
- Without JavaScript nothing is hidden. Printed pages show the finished state. In forced colours the count is skipped.
- For content added later call `AnatomiMotion.init(container)`. To replay one count call `AnatomiMotion.countUp(element)`.
- The tokens have the same names and values as `assets/tokens/anatomi-tokens.css`; loading both is safe.
- A block that is already above the window when the page opens, as after a link to an anchor, shows at once.

Do not put `rise` inside `rise` or `pair`: one block, one arrival.

## 11. By hand

For a component that does not use the files:

```css
.panel { animation: rise 240ms cubic-bezier(0.2, 0, 0, 1) backwards; }
@keyframes rise { from { opacity: 0; transform: translateY(12px); } }

@media (prefers-reduced-motion: reduce) {
  .panel { animation: fade 160ms linear backwards; }
  @keyframes fade { from { opacity: 0; } }
}
```

In a motion library, use the same numbers:

```js
const settle = [0.2, 0, 0, 1];
const card = { initial: { opacity: 0, y: 16 }, animate: { opacity: 1, y: 0 }, transition: { duration: 0.32, ease: settle } };
```

Turn springs off: a spring overshoots. Animate only `opacity`, `transform` and the button's `background-color`.

## 12. Check before shipping

1. Turn JavaScript off: every number and block is there.
2. Turn on reduced motion: nothing travels or counts.
3. Read a score with a screen reader while it counts: it says the true value.
4. Scroll fast to the foot of the page: nothing stays hidden.
5. In Arabic the right screen comes first and bars draw from the right.
6. No text moves sideways while a score counts.

## 13. Open

- The tokens are in code only, not yet in the brand's Figma file.
- The landing page may go further than this system where the page gains from it: see `web.md`. List each place it does. Everywhere else, ask first.
- Video and animated social posts have no rules of their own. Use the same times and curves.
- The right-to-left order is decided as a rule and tested in code, but no Arabic design shows it yet.
