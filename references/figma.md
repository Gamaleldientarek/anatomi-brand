# Figma

The map of the Anatomi Figma file: pages, variables, modes, styles and components with their IDs, how to bind to them, and the safety rules. Read this before reading from or writing to the file.

Contents: 1 Safety rules · 2 The file and its pages · 3 Collections and modes · 4 How to bind · 5 Colour roles · 6 Primitives · 7 Space and shape · 8 Type · 9 Patterns · 10 Gradients · 11 Components · 12 Code · 13 Not in Figma yet

IDs were correct when this file was written. Confirm an ID by name before you rely on it.

## 1. Safety rules

1. **Ask before any write.** Say what will change, on which page, and wait for a clear yes. Reading needs no permission.
2. **Make a restore point first.** Save a named version in the version history before the write.
3. **Check that nobody else is editing.** The owner sometimes edits the logo and the pages by hand.
4. **Guard each change.** Change a text or value only if the old one is exactly what you expect. Stop if it is not.
5. **Read back.** After the write, read the values again and take a screenshot. Report what you read, not what you meant to write.
6. **Never touch the page `Anatomi Playground `.** It is the archive. Do not edit, bind, move or delete anything in it.
7. **The logo is always an instance of `Logo Main`.** Never a copy, a detached or flattened group, or a pasted SVG. Only the owner edits the main component.
8. **Hidden nodes export blank.** Show the node, capture it, hide it again.
9. Do not publish the library, share the file or change its permissions without a yes.

## 2. The file and its pages

File: "Anatomi New Branding '27". Ask the brand owner for the link and for access; the file key is not kept here.

| Page | ID | What it is | May you write? |
|---|---|---|---|
| `Anatomi Playground ` (trailing space) | `0:1` | The archive. Also holds the component `Logo Main` | Never |
| `Thumbnail` | `1:2` | The file cover, frame `14:857` | Ask |
| `Anatomi Official Branding` | `9:268` | The library: variables, icons, patterns, score chip, guideline master | Ask |
| `Anatomi Brand Guideline` | `18:2257` | The guideline, 106 pages of 1920 by 1080 | Ask |

On `Anatomi Official Branding`:

- Frame `9:269` is a quick view of colour and type. It is a cheat sheet, not a deliverable and not a style reference.
- Sections `14:948` and `14:1817` hold early guideline pages. They are superseded. Do not copy from them.

## 3. Collections and modes

| Collection | ID | Modes |
|---|---|---|
| Primitives | `VariableCollectionId:9:196` | Value |
| Colour | `VariableCollectionId:9:222` | Bright `9:1` (default), Blue `14:3`, Volt `14:4` |
| Type | `VariableCollectionId:9:244` | Value |
| Shape | `VariableCollectionId:14:946` | Default `14:5` |
| Space | `VariableCollectionId:32:11469` | Desktop `32:6` (default), Phone `32:7` |
| Pattern | `VariableCollectionId:32:11536` | Ink on White `32:8` (default), Blue on White `32:9`, Ink on Paper `32:10`, Blue on Paper `32:11` |

Every variable ID below is short. The full form is `VariableID:` plus the number, for example `VariableID:9:232`.

## 4. How to bind

1. Bind fills, strokes and type to **roles** in Colour, Type, Space, Shape and Pattern. Never to a raw value. Use a primitive only where no role fits.
2. **Set the mode on the frame, not the colour on each layer.**

| You are drawing | Colour mode |
|---|---|
| A White or Paper page or section | Bright. It is the default, so set nothing |
| A bold section on the Blue | Blue |
| A volt section | Volt |
| A White card inside a bold section | Bright again, on the card |
| An Ink panel inside a section | Keep the section's mode. Use `ground/dark`, `text/on-dark` and the `on-dark` roles |

3. Set Space to Phone on phone frames.
4. Choose a pattern's colourway with the Pattern mode in Bright. In Blue and Volt sections the section decides the colourway and the Pattern mode changes nothing.
5. To change a brand colour everywhere, edit its primitive. Ask first: the colours are approved.
6. Never edit gradient stops by hand. They are computed.
7. Space variables are scoped to gaps. If a padding field does not offer them, type the same number and note it.

## 5. Colour roles

What each role points to in each mode.

| Role | ID | Bright | Blue | Volt |
|---|---|---|---|---|
| `brand/blue` | `9:223` | blue/600 | blue/600 | blue/600 |
| `brand/volt` | `9:224` | volt | volt | volt |
| `brand/ink` | `9:225` | neutral/950 | neutral/950 | neutral/950 |
| `brand/paper` | `9:226` | paper | paper | paper |
| `brand/white` | `9:227` | white | white | white |
| `ground/first` | `9:228` | white | blue/600 | volt |
| `ground/second` | `9:229` | paper | blue/700 | volt |
| `ground/dark` | `9:230` | neutral/950 | blue/700 | neutral/950 |
| `ground/mist` | `9:231` | blue/200 | blue/600 | volt |
| `text/primary` | `9:232` | neutral/950 | white | neutral/950 |
| `text/secondary` | `9:233` | neutral/700 | white | neutral/950 |
| `text/small-print` | `9:234` | neutral/600 | white | neutral/950 |
| `text/muted` | `9:235` | neutral/600 | white | neutral/950 |
| `text/on-dark` | `9:236` | neutral/100 | white | neutral/100 |
| `text/link` | `14:536` | blue/700 | white | neutral/950 |
| `action/default` | `9:237` | blue/600 | volt | neutral/950 |
| `action/hover` | `9:238` | blue/700 | volt-hover | neutral/800 |
| `action/pressed` | `9:239` | blue/800 | volt-pressed | neutral/700 |
| `action/label` | `14:537` | white | neutral/950 | volt |
| `action/on-dark` | `9:240` | blue/200 | white | blue/200 |
| `action/on-dark-fill` | `14:538` | volt | volt | volt |
| `action/on-dark-label` | `14:539` | neutral/950 | neutral/950 | neutral/950 |
| `focus/ring` | `9:241` | blue/400 | white | neutral/950 |
| `border/field` | `9:242` | neutral/400 | white | neutral/950 |
| `signal` | `9:243` | volt | volt | volt |
| `action/on-dark-fill-hover` | `14:940` | volt-hover | volt-hover | volt-hover |
| `action/on-dark-fill-pressed` | `14:941` | volt-pressed | volt-pressed | volt-pressed |
| `focus/ring-on-dark` | `14:942` | white | white | white |
| `field/fill` | `14:943` | white | white | white |
| `field/text` | `14:944` | neutral/950 | neutral/950 | neutral/950 |
| `field/placeholder` | `14:945` | neutral/600 | neutral/600 | neutral/600 |
| `status/error` | `32:15811` | red | red | red |
| `status/error-text` | `32:15812` | red | white | neutral/950 |
| `status/warning` | `32:15813` | neutral/950 | neutral/950 | neutral/950 |
| `status/success` | `32:15814` | blue/600 | blue/600 | blue/600 |
| `status/info` | `32:15815` | neutral/600 | neutral/600 | neutral/600 |
| `action/disabled-fill` | `32:15816` | neutral/100 | neutral/100 | neutral/100 |
| `action/disabled-label` | `32:15817` | neutral/600 | neutral/600 | neutral/600 |
| `action/on-dark-disabled-fill` | `32:15818` | neutral/800 | neutral/100 | neutral/800 |
| `action/on-dark-disabled-label` | `32:15819` | neutral/200 | neutral/600 | neutral/200 |
| `field/disabled-fill` | `32:15820` | neutral/100 | neutral/100 | neutral/100 |
| `field/disabled-border` | `32:15821` | neutral/200 | neutral/200 | neutral/200 |
| `field/disabled-text` | `32:15822` | neutral/700 | neutral/700 | neutral/700 |
| `score/poor` | `32:15823` | red | red | red |
| `score/below-average` | `32:15824` | orange | orange | orange |
| `score/average` | `32:15825` | yellow | yellow | yellow |
| `score/strong` | `32:15826` | green | green | green |
| `score/empty` | `32:15827` | neutral/100 | neutral/100 | neutral/100 |
| `score/track` | `32:15828` | neutral/50 | neutral/50 | neutral/50 |
| `review/complaint` | `32:15829` | red | red | red |
| `review/mixed` | `32:15830` | neutral/300 | neutral/300 | neutral/300 |
| `review/praise` | `32:15831` | green | green | green |

Orange, yellow, green and the score and review roles are for data marks on White and Paper only, never for text. Red is also the error colour.

If the two disabled pairs in the Blue mode read blue 700 or blue 800 with blue 200 in the file, report it and ask before correcting it. Neutral 100 under neutral 600 is the approved pair.

## 6. Primitives

| Name | Value | ID |
|---|---|---|
| `blue/50` | #F5F7FE | `9:197` |
| `blue/100` | #E2E8FB | `9:198` |
| `blue/200` | #C1CEF7 | `9:199` |
| `blue/300` | #94AAF2 | `9:200` |
| `blue/400` | #6984ED | `9:201` |
| `blue/500` | #4960E9 | `9:202` |
| `blue/600` | #3846E6 | `9:203` |
| `blue/700` | #2A2CCC | `9:204` |
| `blue/800` | #1F20A1 | `9:205` |
| `blue/900` | #16177C | `9:206` |
| `blue/950` | #0F0F61 | `9:207` |
| `neutral/50` | #F4F8F6 | `9:208` |
| `neutral/100` | #E5E9E7 | `9:209` |
| `neutral/200` | #CBD0CD | `9:210` |
| `neutral/300` | #A7AEAA | `9:211` |
| `neutral/400` | #858D89 | `9:212` |
| `neutral/500` | #69706C | `9:213` |
| `neutral/600` | #565F5A | `9:214` |
| `neutral/700` | #424B46 | `9:215` |
| `neutral/800` | #303934 | `9:216` |
| `neutral/900` | #202B25 | `9:217` |
| `neutral/950` | #14211A | `9:218` |
| `volt` | #BBFF4F | `9:219` |
| `paper` | #F6F3EA | `9:220` |
| `white` | #FFFFFF | `9:221` |
| `volt-hover` | #9CDD1B | `14:938` |
| `volt-pressed` | #89C50F | `14:939` |
| `red` | #A90F03 | `32:15807` |
| `orange` | #D75A08 | `32:15808` |
| `yellow` | #D4C011 | `32:15809` |
| `green` | #088E56 | `32:15810` |

Ink is `neutral/950`. The Blue is `blue/600`.

## 7. Space and shape

| Role | ID | Desktop | Phone | Use |
|---|---|---|---|---|
| `space/tight` | `32:11482` | 8 | 8 | An icon and its label, a label and its field, the rows of a list |
| `space/control` | `32:11483` | 16 | 16 | The inside of a button, field or chip, left and right; every control is 48 px tall |
| `space/item` | `32:11484` | 24 | 16 | Inside a card, a headline and its lead, one card or field and the next, the gutter |
| `space/group` | `32:11485` | 48 | 32 | A heading and what follows it, one group and the next |
| `space/section` | `32:11486` | 96 | 64 | The top and the bottom of a page section |
| `space/margin` | `32:11487` | 64 | 16 | The page edge |

Guideline pages keep a 96 px margin and a 24 px gutter.

| Step | ID |
|---|---|
| `space/0` | `32:11470` |
| `space/2` | `32:11471` |
| `space/4` | `32:11472` |
| `space/8` | `32:11473` |
| `space/12` | `32:11474` |
| `space/16` | `32:11475` |
| `space/24` | `32:11476` |
| `space/32` | `32:11477` |
| `space/48` | `32:11478` |
| `space/64` | `32:11479` |
| `space/96` | `32:11480` |
| `space/128` | `32:11481` |

`radius/control` is `14:947`, 2 px: every brand button and every field.

## 8. Type

| Face | ID | Family |
|---|---|---|
| `face/latin` | `9:245` | Plus Jakarta Sans |
| `face/text` | `9:246` | Azm X |
| `face/arabic` | `9:247` | thmanyah sans |

| Role | Face | Style |
|---|---|---|
| display | `face/latin` | ExtraBold |
| heading | `face/latin` | Bold |
| label, figure | `face/latin` | SemiBold |
| lead | `face/text` | Medium |
| body | `face/text` | Regular |
| arabic-display | `face/arabic` | Black |
| arabic-heading | `face/arabic` | Bold |
| arabic-body | `face/text` | Regular |
| arabic-label | `face/text` | Medium |

Each role is a family and a style variable. Look them up by name in the Type collection. Sizes are not variables: take them from `typography.md`. Load a font before you change text, and stop if it is missing. Never let Figma replace a font.

## 9. Patterns

Section `32:11540` on `Anatomi Official Branding`.

| Component set | ID |
|---|---|
| `Pattern/Score` | `32:13885` |
| `Pattern/Rank` | `32:14057` |
| `Pattern/Gap` | `32:14169` |
| `Pattern/Journey` | `32:14251` |
| `Pattern/Trend` | `32:14402` |
| `Pattern/Spread` | `32:14559` |

- Property `Size`: Open (48 px a card width, default), Regular (24), Dense (12, Gap 20).
- Each variant is a 1920 by 1080 field. **Crop the frame. Never scale it**, or the marks leave their size.
- `_Pattern tile/<Family>/<Size>` in frame `32:11541` are the source tiles. Do not place them directly.

| Pattern variable | ID |
|---|---|
| `ground` | `32:11537` |
| `mark` | `32:11538` |
| `rest` (the faint tone, an opacity) | `32:11539` |
| `pattern/ground/white` | `32:11529` |
| `pattern/ground/paper` | `32:11530` |
| `pattern/mark/ink` | `32:11531` |
| `pattern/mark/blue` | `32:11532` |
| `pattern/rest/ink` | `32:11533` |
| `pattern/rest/blue-on-white` | `32:11534` |
| `pattern/rest/blue-on-paper` | `32:11535` |

The `pattern/` helpers sit in Colour and feed the three variables above. Do not bind to them.

## 10. Gradients

Paint styles. The trailing comma is part of the ID.

| Style | ID | Stops |
|---|---|---|
| `Gradient/Mist` | `S:5b74069802e17fb9af124f0431a43c352ca8bb8a,` | 7 |
| `Gradient/Blue soft` | `S:06559eaa8198539a086d9f56444f7522499e2879,` | 6 |
| `Gradient/The Turn` | `S:4e517106466df46ca23ddb5633501624a3eaa0e9,` | 31 |

## 11. Components

| Component | ID | Notes |
|---|---|---|
| `Logo Main` | `1:5527` | 1204 by 244, no variants. On the archive page. Instances only |
| `Score chip` (set) | `46:5513` | Variant `Ground`: White, Paper, Ink, Volt. Text properties `Value`, `Label`. One volt chip in a view, for the reader's product |
| `Plate/Header` | `18:2246` | Guideline page header. Properties Part, Chapter, Plate. Placed at 96, 60 |
| `Plate/Footer` | `18:2251` | Guideline page footer: the title and the page number only. Placed at 96, 972 |

The header and footer are masters in section `18:2245`. Change the master and every guideline page follows.

Icons, section `37:2721`, 24 by 24, stroke 2, bound to `text/primary`:

| Icon | ID |
|---|---|
| `Icon/Score` | `37:2727` |
| `Icon/Compare` | `37:2731` |
| `Icon/Benchmark` | `37:2736` |
| `Icon/Journey` | `37:2741` |
| `Icon/Fix first` | `37:2748` |
| `Icon/Expert scored` | `37:2753` |
| `Icon/AI organises` | `37:2758` |
| `Icon/Local and global` | `37:2765` |
| `Icon/Usability` | `37:2769` |
| `Icon/Utility` | `37:2772` |
| `Icon/Accessibility` | `37:2779` |
| `Icon/Visual design` | `37:2783` |
| `Icon/UX writing` | `37:2790` |
| `Icon/Banking` | `37:2797` |
| `Icon/Fintech` | `37:2802` |
| `Icon/Insurance` | `37:2806` |
| `Icon/Telecom` | `37:2814` |
| `Icon/Airlines` | `37:2817` |

Interface icons come from Tabler Icons, not from this file. See `icons.md`.

## 12. Code

Through a Figma plugin or bridge. The desktop app must be open with the bridge running.

```js
// Always the async getters.
const page = await figma.getNodeByIdAsync("9:268");
await page.loadAsync();

// Place the logo: an instance, recoloured by binding, never by redrawing.
const logo = await figma.getNodeByIdAsync("1:5527");
const mark = logo.createInstance();
mark.rescale(240 / mark.width);
frame.appendChild(mark);

// Put a frame in the Blue mode, so every role inside it follows.
const colour = await figma.variables.getVariableCollectionByIdAsync("VariableCollectionId:9:222");
frame.setExplicitVariableModeForCollection(colour, "14:3");

// Bind a fill to a role.
const ground = await figma.variables.getVariableByIdAsync("VariableID:9:228");
const paint = figma.variables.setBoundVariableForPaint(
  { type: "SOLID", color: { r: 1, g: 1, b: 1 } }, "color", ground);
frame.fills = [paint];

// Guarded text change: stop if the text is not what you expect.
const node = await figma.getNodeByIdAsync(id);
if (node.characters !== expected) throw new Error("Text changed since it was read: " + node.characters);
await figma.loadFontAsync(node.fontName);
node.characters = next;
return node.characters; // read back
```

After placing a logo, bind its vector fills to `text/primary` so it turns White on the Blue and Ink elsewhere, then check it on a screenshot.

## 13. Not in Figma yet

- Text styles, button and field components, and corners for cards and panels.
- The deck, social, email and report templates. They exist as code: see `templates.md`.
- Motion. See the motion files in `assets/motion/`.
- Whether the library is published to a team depends on the Figma plan. Open.
