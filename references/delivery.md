# Delivery

What a finished Anatomi deliverable must satisfy before anyone outside sees it, and the checks to run. Read this before you call any page, deck, image, PDF or site done.

Contents: 1 The standard · 2 Pages stand alone · 3 A clean package · 4 Honest content · 5 Files and names · 6 Fonts · 7 Images and screens · 8 Checks to run · 9 The guideline's look · 10 What needs a yes · 11 How to report

## 1. The standard

A deliverable goes out finished and clean. The reader sees the work, not how it was made. Everything about versions, approvals and open questions stays in your message to the owner, never on the artwork.

## 2. Pages stand alone

A person reading one page needs nothing else to understand it.

| Never on a page | Write instead |
|---|---|
| A decision, question or ticket code | The fact itself |
| "See page 12", "as shown above", "read the strategy" | The fact itself, in one line |
| A file path or a layer name | Nothing |
| An unexplained internal term | Plain words |

This applies to captions, alt text, speaker notes, PDF bookmarks and comments in shared files too.

## 3. A clean package

Nothing that goes to a client carries:

- a version number, or the words draft, final, proposal, pending, approved or work in progress
- an internal note, comment, to-do or placeholder
- an empty screen frame, sample text or an "Example figures" line that should have become real content
- tool logs, hidden files, unused drafts or source notes in the folder
- a leftover name from another project or brand

While work is still with the owner, examples stay labelled as examples. Before it leaves, replace them or keep the label on purpose, with the owner's agreement.

## 4. Honest content

1. Every number is real, dated and sourced, or it is labelled as an example on the same page.
2. **Do not use product metrics**: counts of apps, journeys, screens, sectors or updates. Use one only with a dated source from the brand owner.
3. Never invent a client, a quote, a review, an award or a partner.
4. A score names its dimension or journey, its scale and its comparison set.
5. "Every journey, scored." waits for confirmation. Do not use it.
6. Do not claim that AI scores. Experts score, AI organises.
7. Do not name or show a third party's product in marketing without the owner's ruling.
8. The parent company appears only in a legal line where the law requires it.
9. Arabic is published only after a Saudi native has read it.

## 5. Files and names

| Deliverable | Name |
|---|---|
| Guideline | `anatomi-brand-guideline.pdf` |
| Logo, icon | Keep the names in `assets/` |
| Pattern | `anatomi_pattern_<family>_<size>.svg` |
| Anything else | `anatomi-<what-it-is>.<ext>`, lower case, hyphens |

- No date, no version and no "final" in a client file name.
- PDF: title and author set in the file properties. Title says what it is, author is "Anatomi". Remove the name of the tool user.
- SVG: check `<title>` and `<desc>`, because browsers and screen readers show them. Remove editor data.
- Images: export at 1x and 2x, sRGB. Give each one alt text that says what it shows.
- Open the final folder or zip once yourself and list what is inside.

## 6. Fonts

- Judge and export only in the real typefaces: Plus Jakarta Sans, Azm X, thmanyah sans. A fallback changes every line break.
- Check that each family loaded. Do not trust the look alone.

```js
await document.fonts.ready;
["800 40px 'Plus Jakarta Sans'", "400 17px 'Azm X'"].every(f => document.fonts.check(f));
// true can also mean "no such family declared": compare a screenshot too.
```

- Never put a font file in a package, a repository or on a server. Send the reader to the maker of the typeface.
- An exported PDF may embed the fonts. Serving Azm X or thmanyah sans on a live website is open: ask first.
- If a font is missing on your machine, say so and stop. Do not deliver in a substitute.

## 7. Images and screens

- Real screens, upright and whole, never tilted, corner 0.024 of the short side.
- Stand-in screens are for internal work only. A client never sees them.
- Remove personal data from every screen: names, numbers, balances, faces.
- Keep permission for each screen on file before it is public.

## 8. Checks to run

In this order. Fix, then start again from the first.

| Step | Check | How |
|---|---|---|
| 1 | Words | Search the text for codes, "see page", draft, version, pending, TODO, lorem, Example, em-dashes |
| 2 | Brand rules | `python3 scripts/brand-check.py --scan <files>` |
| 3 | Contrast on tokens | `python3 scripts/brand-check.py --pair <text> <ground> --size <px> --weight <n>` |
| 4 | Contrast on the rendered page | Measure each run of text against the pixels behind it, in every section, state and width |
| 5 | Fit | No overflow, clipped text or overlap. Web: 390 to 1920 px. Slides: every page |
| 6 | Fonts | Each family loaded, no fallback in the export |
| 7 | Your own eyes | Open every page of the final export at full size |

Contrast must pass both tests:

| Text | WCAG 2.2 AA | APCA |
|---|---|---|
| Body and small text | 4.5:1 | Lc 75 |
| Buttons and bold links, 16 px at 600 and up; text from 24 px | 4.5:1, or 3:1 from 24 px | Lc 60 |
| Headlines | 3:1 | Lc 45 |
| Bars, chips, icons, marks | 3:1 | Lc 45 |
| Focus rings, field edges | 3:1 | none |

The yellow and orange score bars do not carry meaning alone, so the figure and the four-bar glyph must stand beside them.

Then look for what a script misses:

- The volt marks one thing in the view. It is not a score, a leader or a decoration.
- Nothing marks number 1.
- The logo is the shipped file, with clear space, on an allowed ground.
- No coloured stripe down one side of a card, row or alert.
- No tracked-out capital labels.
- No pattern under text, and no pattern row cut through the middle.

## 9. The guideline's look

For a new guideline page or a page that must sit beside them.

| Part | Rule |
|---|---|
| Format | A plate, 1920 by 1080, landscape |
| Margin and gutter | 96 px, 24 px |
| Header | Part, chapter and plate number, small, at the top |
| Title | One, 52 px. It states the rule, not the topic |
| Specimen | One, large, real and exact. It is the page |
| Notes | At most five, each with a measured value. A plain leader line to the point it measures |
| Footer | "Anatomi brand guideline" and the page number. Nothing else |

- **Notes carry no numbers.** No numbered circles, no keys, no legend to decode.
- Space the notes evenly: 40 px from the statement to the first, 26 px apart, 12 px from a label to its value. Stop above 930 px.
- Chapter openers sit on the Blue. Examples in use sit on Paper. Everything else is White.
- The cover is the Blue with the White logo and the Rank pattern at the foot. The last page is a thank you on White that ends in the Turn, with the web address on the Blue at its foot.
- If a page needs a sixth note, it is two pages.

## 10. What needs a yes

Ask the owner, and wait, before you:

- send or post anything to anyone outside
- publish, deploy or upload, including to a "private" link
- push to a repository or make one public
- write to the Figma file
- delete or overwrite someone else's work
- buy or license anything

An approval covers the thing that was asked, once. It is not standing permission.

## 11. How to report

Tell the owner, in a few lines: what is ready and where, what you checked and the result, what is still an example or missing, and the one decision you need. Put what you could not verify in the first line, not the last.
