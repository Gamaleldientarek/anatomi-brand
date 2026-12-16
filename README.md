# anatomi-brand

The Anatomi brand system as an Agent Skill for Claude Code, Cursor, Codex and Copilot.

**Anatomi** ([goanatomi.ai](https://goanatomi.ai)) is the expert-scored UX benchmark for digital products, built in Saudi Arabia and read against the world's best.

## Install

```bash
npx skills@latest add Gamaleldientarek/anatomi-brand -g -a claude-code -y
```

Needs [Node.js](https://nodejs.org). Restart Claude Code, then ask for anything Anatomi, or call `/anatomi-brand`. For Cursor, Codex or Copilot use `-a cursor`, `-a codex` or `-a github-copilot`. Step-by-step guide: [INSTALL.md](https://github.com/Gamaleldientarek/azmx/blob/main/INSTALL.md).

## What's in it

```
SKILL.md                       entry point: the essentials, the guardrails, where to look
references/
  strategy.md                  positioning, audience, pillars, what may be claimed
  voice-and-messaging.md       voice, approved lines, vocabulary, examples
  arabic.md                    Arabic lines, type, right-to-left layout
  colour.md                    palette, modes, roles, the volt, scores, gradients, contrast
  typography.md                three families, scales, how a score is written
  logo.md                      logo, lockups, clear space, sizes, favicon
  layout-and-components.md     spacing, grids, corners, buttons, fields, cards, rankings
  patterns.md                  the lit grid: six families, sizes, colourways
  charts-and-glyphs.md         36 glyphs and the chart rules
  icons.md                     Tabler for the interface, 18 icons of Anatomi's own
  imagery.md                   the five ingredients of an image
  motion.md                    durations, curves, the score count-up, reduced motion
  templates.md                 deck, social, email, report
  web.md                       what is fixed for the website, and what is open
  figma.md                     the file map, variables and component IDs
  delivery.md                  the checks before anything leaves
assets/
  tokens/  logo/  favicon/  components/  patterns/
  chart-glyphs/  icons/  motion/  templates/
scripts/
  brand-check.py               WCAG 2.2 and APCA, and an off-brand scanner
  build-tokens.py              rebuilds the CSS from the token JSON
```

## Check your work

```bash
python3 scripts/brand-check.py --matrix
python3 scripts/brand-check.py --pair "#565F5A" "#F6F3EA" --size 15
python3 scripts/brand-check.py --scan page.html styles.css
```

## Fonts

No font file ships here. Plus Jakarta Sans is open source, on [Google Fonts](https://fonts.google.com/specimen/Plus+Jakarta+Sans). Azm X and thmanyah sans are licensed: install your own licensed copy, and never commit or host the files.

## Related skills

[`azmx-brand`](https://github.com/Gamaleldientarek/azmx-brand) · [`colab-design`](https://github.com/Gamaleldientarek/colab-design) · [`majarah-design`](https://github.com/Gamaleldientarek/majarah-design) · all in the [`azmx`](https://github.com/Gamaleldientarek/azmx) hub. Each is a separate brand: never mix them.

## License

The Anatomi name, logo, brand system and assets belong to their owner and are for authorised Anatomi work only. This repository gives no right to use them elsewhere. Tabler Icons, where used, are under the MIT licence.
