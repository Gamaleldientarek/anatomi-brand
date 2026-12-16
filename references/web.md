# Web

What is fixed for the Anatomi website and landing page, how far the landing page may bend the rules, and what is still open. Read this before designing or building any web page for Anatomi.

## 1. Status first

- **The landing page direction is not chosen.** Do not pick one yourself or describe one as approved. Ask which direction applies.
- Do not use an existing Anatomi landing page layout as a base unless the owner names it.
- The landing page comes first. The guideline website follows.
- Deploying, buying a domain or connecting a form is outward-facing. Ask before each one, every time.

## 2. Fixed facts

| Part | Rule |
|---|---|
| Header | The logo alone, 166 px wide, in an 80 px bar. White on the Blue, Ink on White, Paper and the volt. No line under it |
| Header, Arabic page | The same logo, on the right, never mirrored |
| Footer, Arabic page | The lockup with the Arabic line, at least 250 px wide. Working until a Saudi native has read it |
| Favicon | The mark as it is: Ink on a light browser, White on a dark one. Files and head tags in `assets/favicon/` |
| Buttons | 48 px tall, 2 px corner. On White and Paper: the Blue with a White label. On the Blue: the volt with an Ink label. On the volt: Ink with a volt label. They change colour only and never move |
| Fields | A White sheet with Ink text on every ground, 2 px corner, a visible label |
| Text | Body 17 px. Display 68 px on desktop, 43 px on a phone. Full scale in `typography.md` |
| Icons | Tabler Icons for the interface. Its MIT licence notice must ship with the site. Anatomi's own icons for brand ideas, 24 px and up |
| Screens | Real product screens only, upright, whole, with permission to show them |
| Parent company | Not named in the brand's voice. Only in a legal line where the law requires it |

**The Turn**, the one gradient that joins light to dark:

- Once a page, from White into the Blue, into the closing section. Never from Paper or the volt.
- `var(--gradient-turn)`, at least 480 px tall on desktop and 440 px on a phone.
- It holds one White headline, in its last third, and nothing else. It scrolls with the page.
- Everywhere else grounds meet in a clean cut.

**Motion**, where the page does not bend it: six durations (80, 160, 240, 320, 480, 640 ms), two curves, travel of 8 to 24 px, no bounce. A score counts up from zero in 640 ms, with the true number already in the page. The two screens rise one after the other in reading order, then the verdict. Use `assets/motion/`.

**Arabic page.** The landing page exists in English and Arabic. The Arabic page is right-to-left: set `lang="ar" dir="rtl"`, use logical CSS properties, keep scores in Western digits inside `<bdi dir="ltr">`. Read `arabic.md`. Nothing in Arabic is published before a Saudi native has read it.

## 3. Latitude on the landing page

The landing page, and only the landing page, has room to be bolder than the rest of the brand. The owner wants it:

- modern and advanced in style
- rich in motion
- built from bright and dark sections
- fuller in content than a short hero page
- finished to a high level of detail

It may bend these, where the page is better for it:

| Rule | What may bend |
|---|---|
| Motion | More movement than the motion system allows, including on scroll |
| Patterns | They may move |
| The volt | Used more freely than once a view |
| Grounds | A section darker than the Blue, such as Ink |
| Gradients | Beyond the three approved ones |
| Imagery | Composed product visuals |
| Display type | Lighter weights of Plus Jakarta Sans |
| Corners | Larger on cards |

It never bends these:

- the logo, the three typefaces and the brand colours
- accessibility and reduced motion
- facts: no invented figure, client, quote or award
- privacy, permissions and the rule to ask before publishing

**List every bend beside the page** when you show it: what bends, where, and why the page gains. A bend is not a new rule. It applies to that page only.

## 4. Build floor

Every page meets these, whatever the direction:

1. The content is complete and readable with scripts switched off.
2. With `prefers-reduced-motion`, nothing travels: 160 ms fades, and values appear at once.
3. Anything that loops can be paused, and stops for reduced motion.
4. An element that enters on scroll triggers on its top edge, so a tall block still appears on a phone.
5. No sideways overflow at 390, 768, 1024, 1280, 1440 and 1920 px.
6. A real menu on a phone. Everything works by keyboard, with a visible focus ring.
7. Anchor targets clear the header with `scroll-margin-top`.
8. Scores use tabular figures, so a count-up does not shift the line.
9. Contrast is checked on the rendered page, in every section and state, on WCAG 2.2 AA and APCA.
10. Colours come from the tokens. Set `data-mode` on a section, not a colour on each element.

## 5. Content

- The promise: "See where your product stands, and what to fix first." Approved lines are in `voice-and-messaging.md`.
- Walk down from the promise to the positioning, the pillars, then proof. Never open on proof alone.
- Label every example score, screen, name and review as an example, on the page.
- Do not use product counts (apps, journeys, screens, updates a week). Use one only with a dated source from the brand owner.

## 6. Open: ask, do not improvise

- Which landing page direction, and whether the job is one page or a whole site.
- Hosting, web address, and who deploys.
- **Fonts on a server.** Plus Jakarta Sans is under an open licence. Ask for written permission that covers web use before serving Azm X or thmanyah sans. Until then name them in CSS and upload no font file. The fallbacks there only protect a visitor: they do not make a page ready to launch.
- Where the demo form sends, and its privacy note.
- Legal pages and company details.
- Verified figures, the scoring method and the weights of the five dimensions.
- Real product screens and permission to show them.
- The native Arabic read.
