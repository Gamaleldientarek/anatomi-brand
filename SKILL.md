---
name: anatomi-brand
description: "Apply the official Anatomi brand to any deliverable. Use whenever work is for Anatomi (أناتومي, goanatomi.ai), the expert-scored UX benchmarking platform built in Saudi Arabia: landing pages and web sections, product UI, decks, reports, social posts, emails, documents, Figma work, charts and score visuals, icons, patterns, motion, copy, taglines, and any Arabic or RTL version. Use it when someone mentions Anatomi colours, the volt #BBFF4F with the Blue #3846E6, the two-cards logo, 'Two screens. One verdict.', benchmark or journey scores, the lit-grid patterns, or asks to check whether something is on brand for Anatomi, even if they only say 'the benchmark product' or misspell it as Anatomy. Provides strategy and claims rules, voice, approved English and Arabic lines, logo and lockup files, design tokens in CSS and JSON with three modes, typography, components, 126 pattern tiles, 36 chart glyphs, 18 brand icons, deck, social and email templates, the Figma map, and a contrast and brand checker."
---

# Anatomi brand

Anatomi is a UX benchmarking platform for digital product teams, built in Saudi Arabia. It takes apart real customer journeys, has experts score each one from 0 to 10 on five dimensions (usability, utility, accessibility, visual design, UX writing), and shows the gap to the leaders and what to fix first.

**One-line ethos:** a calm, bright page where the number does the talking. Boldness lives in scale and in the score, not in decoration.

| | |
|---|---|
| Tagline | Two screens. One verdict. |
| Brand idea | The anatomy of great products. |
| Promise | See where your product stands, and what to fix first. |
| Voice | The Analyst-Curator: precise, insightful, calm, modern, practical |
| On AI | Experts score, AI organises. Never lead with "AI-powered" |
| Lead audience | Heads of product, UX, design and digital at banks, fintechs, telecoms and insurers |

This is a brand of its own. Never mix in the colours, type, logo or voice of AZM X, Colab, Majarah or any other brand, and never name AZM X in Anatomi's own work outside a legal line.

## The rule people break most

**On White and Paper pages, the volt marks one thing per view: the reader's own product.** It is a fill under the product's name, with Ink words on it. It is never text, a line, a bar or a button there, never behind a score, and never on number 1. If the reader's product ranks first, the view carries no volt.

Nothing else marks a leader either: no crown, no larger size, no second colour. The reader needs to find themselves first; the ranking already says who leads.

On the Blue, the volt becomes the button. A White card standing on the Blue may still carry the volt under the product's name, so an opening can show both.

## Core values

| Colour | Hex | Job |
|---|---|---|
| White | `#FFFFFF` | First ground |
| Paper | `#F6F3EA` | Second ground |
| Blue | `#3846E6` | Actions, and the bold ground |
| Ink | `#14211A` | Words |
| Volt | `#BBFF4F` | The one accent |
| Red | `#A90F03` | Errors, the lowest score band and complaints only |

Use them to the digit. Score bands also use orange, yellow and green, on data marks only: see `references/colour.md`.

Set a mode on the section, then use roles inside it: `data-mode="bright"` (default), `"blue"` (White words, volt button) or `"volt"` (Ink words, Ink button, used rarely).

| Type | Use |
|---|---|
| Plus Jakarta Sans 600, 700, 800 | Headlines, labels, buttons, every score |
| Azm X 400, 500 | Running text in both languages |
| thmanyah sans 700, 900 | Arabic headlines |

Scores are written `7.4/10`: Western digits, one decimal, tabular, plain Ink. Buttons and fields are 48 px tall with a 2 px corner.

## Where to look

Read the file for the task before you start. Do not work from this page alone.

| Task | Read |
|---|---|
| Any copy, headline, post or report | `references/voice-and-messaging.md`, then the claims register in `references/strategy.md` |
| Positioning, audience, what to argue | `references/strategy.md` |
| Any Arabic or RTL | `references/arabic.md` first, before laying anything out |
| Any colour choice, status, score colour or gradient | `references/colour.md` |
| Placing the logo, lockup or favicon | `references/logo.md` |
| Setting type, or writing a score | `references/typography.md` |
| A page layout, button, field, card, ranking | `references/layout-and-components.md`, `assets/components/` |
| A deck, social post, email or report | `references/templates.md`. Start a deck, post or email from `assets/templates/`; a report is built from the components |
| A website or landing page | `references/web.md`, then layout and motion |
| A chart, or a small data picture | `references/charts-and-glyphs.md` |
| A pattern | `references/patterns.md` |
| Icons | `references/icons.md` |
| Screens, hero images, cover images | `references/imagery.md` |
| Anything that moves | `references/motion.md`, `assets/motion/` |
| Reading or writing the Figma file | `references/figma.md` |
| Before anything leaves your hands | `references/delivery.md` |

## Working method

1. **Find the job and the reader.** If no audience is given, write for leaders.
2. **Read the reference files** in the table above.
3. **Start from an asset**: a template, the components, the tokens. Link `assets/tokens/anatomi-tokens.css` instead of typing hex values.
4. **Choose the ground.** White first, Paper second. The Blue for an opening, a close or one strong moment.
5. **Write the number first**, then what it means, then what to fix first.
6. **Place the one volt mark**, or decide the view has none.
7. **Check.** Run the checker, then look at the rendered result at real size:

```bash
python3 scripts/brand-check.py --scan page.html styles.css
python3 scripts/brand-check.py --pair "#565F5A" "#F6F3EA" --size 15
```

The checker cannot count volt marks, judge a layout or read a claim. Do those yourself with `references/delivery.md`.

## Guardrails

| Do not | Because |
|---|---|
| Redraw, retype or "fix" the logo | The first A has no crossbar on purpose. Use the files |
| Deliver in a fallback font | Line breaks and weight change. If a font is missing, stop and say which |
| Commit, upload or host an Azm X or thmanyah sans file | They are licensed. Name the family only, and ask before any live page serves them |
| State a count of apps, journeys or screens | It needs a dated source from the brand owner |
| Show an example score unlabelled, or attach one to a real company | It would read as a real finding |
| Set dark words on a mid-tone, or pass a colour on WCAG alone | Every pair must also pass APCA |
| Fade a switched-off control with opacity | The label becomes unreadable. Use the disabled roles |
| Add illustration, stock photos, 3D or people | The product is the picture: screens, scores, glyphs, patterns, gradients |
| Put a coloured bar down one side of a card or alert | The shape, the word and the title carry status |
| Animate a pattern, bounce, or move a button | Motion is calm and exact. Only the score, the screens and the verdict arrive |
| Number the callouts on a specimen | A leader line and a plain label are enough |
| Say library, repository, flow, "the region" or "actionable insights" | Say benchmark, journey, Saudi Arabia or the Gulf, what to fix first |

## When it is not decided

The references mark a point **Working** (use it, and say so) or **Open** (ask). Do not settle an open point yourself. The main ones: the landing page direction, serving the licensed fonts on a live site, the words and cut-offs of the score bands, product counts, and a Saudi native speaker's read before any Arabic is published.

If the request conflicts with a rule here, say so in one sentence and follow the brand owner's answer.
