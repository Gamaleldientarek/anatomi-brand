# Logo

The Anatomi logo: its artwork, colour, lockups, space, sizes, favicon and placing. Read it before you place, size, export or check the logo anywhere.

**Contents:** the files · what the logo is · colour by ground · which version goes where · main lockup · beside lockup · clear space · smallest sizes · the mark alone · favicon · Arabic pages · not used now · do not · placing in Figma · placing in code · check before you ship

The logo is locked. Never redraw, restyle, retype or generate it. Use the files.

## The files

All sit in `assets/logo/`. Each comes as `-ink` (`#14211A`), `-white` (`#FFFFFF`) and, with no suffix, `currentColor` for inlining.

| File | What it is | Width to height |
|---|---|---|
| `anatomi-logo.svg` | The logo: the mark and the wordmark | 6.05 : 1 |
| `anatomi-lockup-main.svg` | The logo with its line centred under the letters | 4.65 : 1 |
| `anatomi-lockup-beside.svg` | The logo with its line in two rows to the right | 9.22 : 1 |
| `anatomi-mark.svg` | The mark alone, in a square frame | 1 : 1 |

The line in both lockups is outlined, so no font is needed. Every file is cropped to its ink (the mark to its square), so **add the clear space yourself**.

An outlined Arabic lockup is not in this folder. If you need one, say so and ask for it. Do not set it yourself.

## What the logo is

Two cards, one in front of the other, then the word ANATOMI in capitals. The cards are two screens held side by side: what Anatomi does.

The two units to measure with:

- **H**, the cap height of the letters: 166.227 units in the artwork.
- **U**, the width of one card: 108.936 units, or 0.655 H.

| Part | Measure |
|---|---|
| Card | 1 U wide, 29/22 U tall |
| Card corner | 0.24 of the card's width |
| Gap between the cards | 0.1 U |
| Front card leans | 16.1 degrees |
| Back card leans | 26.1 degrees, the same lean as the left leg of the first A |
| Mark | 1.203 H tall, 1.755 U wide. It rises 0.084 H above the capitals and dips 0.120 H below the baseline |
| First A | No crossbar. This is correct, not an error |
| Second A | Keeps its crossbar |

The 0.24 corner is the source of the corner on brand icons and the score chip.

## Colour by ground

One ink, always. The whole logo, line included, is either Ink or White.

| Ground | Logo | Contrast |
|---|---|---|
| White `#FFFFFF` | Ink | 16.64:1 |
| Paper `#F6F3EA` | Ink | 15.00:1 |
| Volt `#BBFF4F` | Ink | 13.89:1 |
| Blue `#3846E6` | White | 6.59:1 |
| Ink `#14211A` | White | 16.64:1 |

- Never set the logo in the Blue or the volt, and never colour the mark apart from the word.
- On the mist gradient use Ink.

## Which version goes where

| Situation | Use |
|---|---|
| Other copy on the page already explains Anatomi: site header, slide footer, email header, report page | The logo without a line |
| Nothing else explains Anatomi: cover, closing frame, site footer, stand, profile banner | Main lockup |
| The same, in a wide and shallow space: footer bar, email signature | Beside lockup |
| A square or a circle: profile picture, app icon, favicon | The mark alone |

- Never show the tagline twice in one view. If the line is already set as a headline, use the logo without it.
- Where the logo is the only thing on a surface, carry the positioning line as text: "The expert-scored UX benchmark for digital products, built in Saudi Arabia and read against the world's best."
- Where that is too long, the descriptor is **"UX benchmarking platform"**. Set it apart from the logo as ordinary text, never locked to it.

Common sizes in use: site header 166 px wide, slide footer 160 px wide beside the page number, email header Ink on White with a hairline below.

## Main lockup

The line is "Two screens. One verdict." with two full stops, on one line, centred under the letters.

| Part | Measure |
|---|---|
| Typeface | Plus Jakarta Sans 600, no tracking |
| Height of the capitals | 0.24 H |
| Space between the letters and the line | 0.24 H, so the line's baseline sits 0.48 H below the wordmark's |
| Centre | Midway between the foot of the first A and the right edge of the I. The mark does not count |
| Width of the line | 0.64 of the wordmark |

Do not align the line to the left edge, and do not centre it under the whole logo with the mark included. Both look wrong and both are mistakes people make.

## Beside lockup

Two rows, "Two screens." over "One verdict.", to the right of the I.

| Part | Measure |
|---|---|
| Typeface | Plus Jakarta Sans 600, no tracking |
| Height of the capitals | 0.38 H |
| First row | Its capitals hang from the top of the wordmark |
| Second row | Sits on the wordmark's baseline |
| Space between logo and line | 1 U. No rule or divider |

## Clear space

Keep one card, 1 U, clear on every side. Measure from the outermost ink of the version you use, line included.

U is 0.09 of the logo's width:

| Logo width | Clear space | Use this step |
|---|---|---|
| 120 px | 10.8 px | 12 px |
| 166 px | 14.9 px | 16 px |
| 210 px | 18.9 px | 24 px |
| 320 px | 28.8 px | 32 px |

A 120 px logo with its clear space needs a bar at least 41 px tall.

## Smallest sizes

Working. These are the sizes in use, not yet signed off one by one. Width always means the width of the logo part, without a line beside it.

| Version | Screen | Print |
|---|---|---|
| Main lockup | 210 px | 55 mm |
| Beside lockup | 140 px (213 px overall) | 48 mm |
| Logo without a line | 120 px | 48 mm wide, or 8 mm tall where it is cut or embroidered |
| Mark alone | 16 px | 4 mm |

Too narrow for the main lockup? Drop the line. Too narrow for the logo? Use the mark.

## The mark alone

For square spaces only, where the name is already shown next to it, as in a profile.

- Container: a square or circle 3 U across. The mark is about 0.61 of the height.
- Centre the mark by the smallest circle that holds it, not by its box. `anatomi-mark.svg` is already framed so that a centred image does this closely.
- Square container corner: 0.24 of the side. Where a platform rounds the corner itself, supply a full square.
- White mark on an Ink square is the app icon. It holds on any frame.

## Favicon

The files are in `assets/favicon/`, with a README. Nothing is redrawn for small sizes.

- `favicon.svg`: Ink in a light browser, White in a dark one.
- `favicon.ico` and the phone icons: the White mark on an Ink square.

Copy the files to the site's root and paste this into the head:

```html
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
```

Keep `sizes="32x32"`: it makes a browser that reads the SVG pick the SVG.

## Arabic pages

- The Latin logo is the only logo. Never mirror it, flip the mark, or retype the name in Arabic. Working: no Arabic wordmark exists.
- Arabic landing page header: the logo alone, 166 px wide, on the right.
- Arabic landing page footer: the Arabic lockup, with the logo at least 250 px wide. Use the logo alone until you have the artwork.
- The Arabic line in the lockup, which means "Face to face with the leaders.":

  وجهًا لوجه مع المتصدّرين.

For whoever draws the Arabic artwork: thmanyah sans 500, used here and nowhere else; the alef 0.27 H tall; the same baseline as the English line; centred under the letters, 0.61 of the wordmark wide. The smallest logo width is 250 px or 65 mm.

## Not used now

- The stacked logo, with the mark above the word.
- The wordmark without the mark.

Do not make them. If a space seems to need one, use the mark alone.

## Do not

- Set the logo in Ink on the Blue (2.52:1), or in volt on White (1.20:1).
- Use two inks, a gradient, an outline, a shadow or a glow.
- Turn, stretch, skew or mirror it.
- Change the lean of a card, or the gap between the cards.
- Add a crossbar to the first A.
- Retype the name or the line in another font or weight.
- Put a rule between the logo and its line.
- Use a size below the smallest, or let anything into the clear space.
- Trace it, rebuild it or ask an image model to draw it.
- Use "Every journey, scored." as a line under the logo.

## Placing in Figma

1. Use an instance of the main component, named `Logo Main`, in the Anatomi Figma file. It is 1204 x 244.
2. Never detach, flatten or copy it, and never paste an SVG in its place. An instance takes every later edit.
3. Recolour by the fill on the instance: Ink or White, bound to the brand colour variables.
4. Resize with the proportions locked.
5. Never edit the main component.

No access to that file? Import the SVG from `assets/logo/` and say in your handover that it is not linked.

## Placing in code

Inline the `currentColor` file, so one piece of markup serves every ground:

```html
<a class="site-logo" href="/" aria-label="Anatomi, home">
  <!-- paste assets/logo/anatomi-logo.svg here, and set aria-hidden="true" on it -->
</a>
```

```css
.site-logo { color: var(--color-text-primary); }
.site-logo svg { display: block; width: 166px; height: auto; }
```

`--color-text-primary` is Ink in the Bright and Volt modes and White in the Blue mode, so the logo is always right. On an Ink panel set `color: var(--white)`.

Remove the fixed `width` and `height` from the pasted SVG, or override them as above. Keep the `viewBox`.

An image tag works too, with the file for the ground:

```html
<img src="/logo/anatomi-logo-white.svg" width="166" height="27" alt="Anatomi">
```

For a lockup, the alternative text is "Anatomi. Two screens. One verdict."

In PowerPoint, Word or Google Slides, place the `-ink` or `-white` SVG. If the program cannot read SVG, export a PNG at twice the size you need, from the SVG.

## Check before you ship

- [ ] The first A has no crossbar. If it has one, the file is an old one.
- [ ] One ink: Ink on light, White on dark.
- [ ] One card of clear space on every side.
- [ ] At or above the smallest size.
- [ ] The tagline appears once in the view, with two full stops.
- [ ] In the main lockup the line is centred under the letters, not under the mark.
