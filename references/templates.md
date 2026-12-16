# Templates

Exact sizes, type, margins and volt placement for social posts, decks, emails, reports and documents. Read this before making any of them, then start from the files in `assets/templates/`.

Contents: 1 Starter files · 2 Rules every template shares · 3 Social posts · 4 Deck · 5 Email · 6 Report on screen · 7 Documents and print · 8 Not decided · 9 Check before you hand it over

## 1. Starter files

| File | What it holds |
|---|---|
| `assets/templates/deck.html` | Seven slides, 1920 by 1080: title, statement, three points, verdict, ranking, what to fix first, close |
| `assets/templates/social-blue.html` | 1080 by 1080, one score |
| `assets/templates/social-white.html` | 1080 by 1080, a verdict |
| `assets/templates/social-volt.html` | 1080 by 1080, news |
| `assets/templates/email.html` | 600 px email: header, body, signature. Logo PNGs in `assets/templates/email/` |
| `assets/templates/templates.css` | Shared pieces for the deck and the posts |

How to use them:

1. Copy the whole `assets/` folder structure, or fix the relative paths. The files read `../tokens/anatomi-tokens.css` and the tiles in `../patterns/`.
2. Replace every name, figure and finding. All of them are examples. Then delete the "Example figures" lines.
3. Replace each empty screen frame with a real captured screen. Never hand over an empty frame.
4. The typefaces are named, not shipped. Render on a machine where Plus Jakarta Sans and Azm X are installed. Never judge line breaks in a fallback typeface.
5. Export the deck by printing to PDF with background graphics on. Export each post by capturing the 1080 px artwork at scale 1 or 2.

The logo is inlined once per file and placed with `<use>`. Never edit its paths.

## 2. Rules every template shares

| Thing | Rule |
|---|---|
| Headlines, labels, figures | Plus Jakarta Sans: 800 for headlines, 700 for headings, 600 for labels |
| Running text and small print | Azm X 400, 500 for a lead |
| A score | Plus Jakarta Sans 800, tabular figures, tracking -0.02em, one decimal. "/10" at half the size, weight 700, no space before it |
| Score colour | Always the plain text colour. Never a fill behind a score, never a coloured decimal point |
| Corners | 2 px on buttons, tags and name marks. Screens: 0.024 of their short side |
| Logo | Ink on White, Paper and the volt. White on the Blue. The whole logo, not the mark, wherever it fits |
| Lockup | Only where nothing else explains Anatomi: a cover, an email signature. Beside a headline the logo stands alone |
| Pattern | One family in a view, still, never under text. End the band in the gap between rows |
| Labels | Sentence case, normal tracking. No tracked-out capitals; a one-word tag may use them, as in `typography.md` |
| Findings | One per post or slide, ending in what to fix first |

Where the volt goes:

| Ground | Volt |
|---|---|
| White or Paper, a verdict or ranking | Under the name of the reader's own product, once. None at all if that product ranks first |
| White or Paper, one score standing alone | A volt tag with Ink type beside the score |
| The Blue | The button, and the tag beside a single score |
| The volt | The ground is the accent. Mark the reader's product with an Ink panel instead |

The "Fix first" tag is White with a 2 px Ink outline in a verdict at these canvas sizes. It is volt only beside a single score. Nothing marks number 1 or the leader: no volt, no crown, no highlight.

Tag: Plus Jakarta Sans 600 at 30 px, padding 18 by 24, 12 px between icon and word, 2 px corner.

Use these heights for any band. Where a template below gives a rounded height, such as "about 160 px", take the nearest one here. Band heights that end cleanly at the regular size (24 px a card width):

| Family | Band height | Background size |
|---|---|---|
| Rank | 96, 192 or 288 px | 1176 by 480 |
| Score | 195 px, one block of five rows | 936 by 936 |
| Gap | Any multiple of 67.2 px | 1296 by 336 |

At the open size (48 px a card width) double every number.

## 3. Social posts

Three grounds, one for each kind of post. Do not swap them: the ground tells a follower what kind of post it is.

| Ground | Use it for | Size shown in the approved design | Starter |
|---|---|---|---|
| The Blue | One score is the picture | Square, 1080 by 1080 | `social-blue.html` |
| White | A verdict: two products, two scores | Portrait, 1080 by 1350 | `social-white.html`, adapted to a square |
| The volt | News: a new benchmark, sector or event | Story, 1080 by 1920 | `social-volt.html`, adapted to a square |

Margin 88 px on all sides at every size.

**Blue, square.** Needs: sector and market, one question, one score, one tag.

| Part | Value |
|---|---|
| Logo | White, 230 px wide, top left |
| Label | 600, 28 px |
| Question | 700, 56 px, line height 1.15 |
| Score | 800, 260 to 264 px, White |
| Tag | Volt, 30 px |
| Small print | Azm X 26 px |
| Pattern | Score, regular, White on Blue, along the foot |

**White, portrait.** Needs: journey, headline, two real screens, two scores, one tag.

| Part | Value |
|---|---|
| Pattern | Gap, regular, Ink on White, a band across the top, about 160 px |
| Label | 600, 28 px, neutral 600, starting at 216 px |
| Headline | 800, 72 px, line height 1.05, tracking -0.02em |
| Screens | Two, side by side, 404 px wide, 96 px apart |
| Names | 24 px. The reader's product in 700 on the volt, the other in 600 |
| Scores | 800, 96 px, Ink |
| Foot | Outlined tag left, logo 200 px right |

In the square starter each screen is 208 by 416 px with its name and score beside it, scores at 80 px, and no pattern.

**Volt, story.** Needs: what is new, a ranking of five or six, one action.

| Part | Value |
|---|---|
| Pattern | Rank, regular, Ink on volt, a band across the top, about 240 px |
| Headline | 800, 88 px, line height 1.04 (84 px in the square) |
| Lead | Azm X 34 px, line height 1.45 |
| Rows | Name 300 px, bar, score. Bars 20 px tall, Ink. Scores 42 to 44 px |
| The reader's row | Ink panel, neutral 100 text and bar |
| Button | Ink with a volt label, 96 px tall, 34 px type (80 and 30 in the square) |
| Logo | 220 px, right. Bottom margin 128 px in the story |

Score bands are never shown in colour on the volt or the Blue. Bars there are Ink or White.

## 4. Deck

1920 by 1080. Margin 96 px left, right and top. Export to PDF, or rebuild in the presentation tool at the same numbers.

| Style | Size and weight | Use |
|---|---|---|
| Display | 120 px, 800, line height 1.02 to 1.05, tracking -0.025em | Close, section statement (up to 144 px when it is alone) |
| Headline | 72 to 80 px, 800, line height 1.05, tracking -0.02em | Slide title at 144 px from the top |
| Heading | 44 px, 700 | A point, a column |
| Label | 28 px, 600, neutral 600 | Above the title, 96 px from the top |
| Text | Azm X 28 px, line height 1.4 to 1.45 | Running text |
| Small text | Azm X 22 px | Notes and sources. Nothing smaller on a slide |
| Score as the picture | Up to 240 px, 800 | One number slide |

**Footer**, on every slide except the title, the statement and the close: the whole logo, 160 px wide, left; the page number right, 600, 24 px, tabular, neutral 600 (White on the Blue). Its foot sits 56 px from the edge. No date, no "confidential" line and no section name unless the owner asks.

**Slide types**

| Slide | Ground | What it needs |
|---|---|---|
| Title | White | The main lockup, at least 640 px wide, one card of clear space. Sector and market, month and year at the foot, 28 px. Gap pattern, open, Ink on White, in the right 760 px. Nothing else |
| Statement | The Blue | One approved sentence, the logo, one pattern along the foot |
| Three points | White | A title that states the idea, three points. Anatomi icons at 72 px, one for each point |
| Verdict | White | Two whole screens, two scores, the five dimensions, one outlined tag. The volt once, under the reader's product name |
| Ranking | Paper or White | Every product in the set in score order, name, bar, score, band word. The volt under the reader's product name |
| What to fix first | White | Finding first, scores behind it. Widest gap at the top. Only that row carries the tag |
| Close | Flat Blue | See below |

**Verdict numbers.** Screens 300 by 440, 48 px apart. Names 24 px, scores 56 to 64 px. Dimension rows: name, 14 px bar on a neutral 50 track coloured by its band, four-bar glyph 22 to 26 px, the score at 30 to 32 px. Colour is never the only sign: the figure and the glyph always stand beside it.

**Close.** The flat Blue, White headline at 120 px ("Know where your product stands."), a volt button with an Ink label (80 px tall, 36 px sides, 30 px type), the web address in White at 30 px, the Rank pattern along the foot. Do not use the Turn gradient here: it allows one White headline and nothing else, and the close needs a button and an address.

**Order.** Promise, positioning, pillars, proof. Never open on proof alone. State the finding in the title, not the topic: "Your app trails the leader most on accessibility", not "Results".

## 5. Email

600 px wide, White, with a 1 px neutral 200 border on a neutral 50 page.

| Part | Value |
|---|---|
| Header | White. Ink logo alone, 132 px, padding 32 / 40 / 28. A 1 px neutral 200 line under it. No Blue band: the Blue is kept for the button |
| Body | Padding 40. Heading 700, 28 px, line height 1.25. Text Azm X 17 px, line height 1.6 |
| Button | One. The Blue, White label 600 at 16 px, 48 px tall, 16 px sides, 2 px corner |
| Signature | Line above. Name 700, 17 px. Role Azm X 16 px, neutral 600. Then the beside lockup, logo 150 px wide. Never below 140 px |
| Footer | Azm X 14 px, line height 1.5, neutral 600 |

- Put no descriptor beside the lockup: its line already explains Anatomi.
- Email clients drop CSS variables and SVG. Keep the inline values and the PNG logos from the starter. Host the PNGs before sending.
- Most readers do not have the brand typefaces, so check the email in the fallback typeface too. Do not embed or link font files.
- No volt in an email by default. It returns only if the email shows a verdict, under the reader's product name.
- Sending an email is outward-facing. Ask the owner first.

## 6. Report on screen

1280 px wide, side padding 64 px.

| Part | Value |
|---|---|
| Top band | Score pattern, 64 px |
| Header | Logo 166 px left. Report name and date right, 600, 15 px, neutral 600. Padding 40 by 64, hairline under it |
| Title | Label 600 at 16 px, then 800 at 56 px, line height 1.05, at most 960 px wide |
| Lead | Azm X 500, 20 px, line height 1.55, at most 760 px wide |
| Verdict | Three cards: your score, the leader's, the gap. 1 px neutral 200 edge, 2 px corner, 24 px padding and gap. Scores 64 px, band word with its four-bar glyph |
| Dimensions | Rows: name with icon 240 px, 12 px bar, band 180 px, score 64 px |
| Ranking | Rows: position 32 px, name 280 px, bar in its band colour, score 64 px |
| What to fix first | A Paper section, 96 px top and bottom. Three White cards, widest gap first |
| Sections | 96 px apart, headings 700 at 28 px |
| Footer | 15 px, padding 32 by 64, page number |

The volt is used once in a view. When the verdict already carries it, mark the reader's product in the ranking with an outlined "Your product" chip.

Order: verdict first, then dimensions, ranking, what to fix. The finding comes before the method.

## 7. Documents and print

Working: only the cover and the type scale are set. No full document layout has been approved.

- Cover: White. The main lockup at least 55 mm wide, one card of clear space on every side. Title in Plus Jakarta Sans 800 at 40 pt, line height 1.05. The title names sector, market and date.
- Text: 10 pt Azm X. Each heading step is 1.414 times the one below.
- Use the same order and the same volt rule as the report.
- Ask the owner for the page size, margins and binding before laying out a printed document.

## 8. Not decided

- Business card, letterhead, invoice and onboarding documents. Ask, and show a sample first.
- Templates as Figma components. They exist as code only.
- The printed document layout (section 7).
- Arabic versions of any template. Arabic is approved for the landing page and the guideline only: see `arabic.md`.
- The band words Poor, Below average and Strong are working words.

## 9. Check before you hand it over

1. Every figure is real, dated and sourced, or labelled as an example.
2. Every screen is real, whole and upright.
3. The volt marks one thing in the view, and it is not a score or a leader.
4. `python3 scripts/brand-check.py --scan <your files>` passes.
5. Contrast passes on the rendered artwork, not only on the tokens.
6. No pattern row is cut through the middle, and no text touches a pattern.
7. You have looked at each exported image at full size in the real typefaces. Then read `delivery.md`.
