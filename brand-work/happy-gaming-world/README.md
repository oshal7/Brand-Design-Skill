# Happy Gaming World: brand system

The existing logo is kept as is. The system is built on top of it.

- `logo/`: logo files in SVG: horizontal, stacked and symbol, each as primary, on-lime, reversed, on-night and mono (violet/black/white). PNG previews are in `logo/png/`.
  - `logo/source/hgw-logo-original.png`: the supplied logo (303 px).
  - `logo/source/hgw-symbol-traced.svg`: a smoothed vector trace of that PNG. **Interim:** replace it with the master vector (SVG/AI/Figma) and re-run `src/system.py`; every variant regenerates.
  - Wordmark: reset in Host Grotesk 700, sentence case, tracking −3.9%, matched to the original by overlay.
- `guidelines/colour.html`, `guidelines/gradients.html` (+ PNG): colour and gradient guidelines.
- `tokens/`: design tokens (CSS variables + JSON).
- `system/brand-system.html` / `.png`: colours, gradients, graphic devices, campaign posters, product UI, type scale and rules.
- `src/system.py`: regenerates everything (needs fontTools and static Host Grotesk instances `HG-700.ttf`).
- `explorations/round1-new-mark/`: earlier new-logo concepts, set aside (the existing logo is retained).

## Colour v2 (see `guidelines/colour.html`)
The palette is drawn between the logo's two colours: **Violet 100 = #F1ECFF** (logo fill) and **Violet 700 = #3E00DF** (logo line).
Every other step is interpolated in OKLCH, so nothing drifts pinker or bluer than the mark.

| Core | Token | HEX |
|---|---|---|
| Happy Violet | violet-700 | #3E00DF |
| Lavender | violet-100 | #F1ECFF |
| Volt (accent, retuned from #C6F432) | volt-300 | #DBF72E |
| Deep Violet | violet-900 | #210878 |
| Night | ink-950 | #0C091F |
| Paper | ink-50 | #F9FAFE |

Full scales (violet, volt, ink, 50–950), functional colours and gradients are in `tokens/tokens.css` and `tokens/tokens.json`.

## Gradients v1 (see `guidelines/gradients.html`)
There are six named gradients: Hyperspace, Violet Glide, Volt Glow, Lavender Mist, Night Arcade and Charge. Each is built from
neighbouring steps of one scale, lit from the top-left, and checked for text contrast at its worst stop. Violet and Volt never blend into each other.

## Brand book v1 (see `book/`)

Built on the existing logo. Its traits (keyline, 45° extrusion, lean, squircles, hooks, controls) are measured and reused across the whole system.

- `book/00-cover.html`: cover and contents.
- `book/01-identity.html`: logo DNA, how each trait carries over, lockups, clear space, minimum sizes, colour versions, misuse.
- `book/02-typography.html`: Host Grotesk, the three voices (sticker, flat display, text), how sticker type is built, the type scale tokens, headline rules, numbers, and a proposed campaign signature.
- `book/03-graphic-language.html`: buttons, badges, game tiles, 12 icons, pad frames and radius, pattern, motion.
- `book/04-applications.html`: app-store screens, billboard, website hero, social, app icon and merch.
- `book/*.png`: 2× renders of each page.
- `src/kit.py`: shared toolkit (sticker type, sticker art, icons, page shell). Fonts are read from `$HGW_FONTS`.
- `src/book.py`: builds the book pages.

Placeholder art stands in for real game screenshots. The campaign signature is a proposal and does not replace the logo.

Regenerate: `cd src && python3 palette.py && python3 system.py <fonts-dir> && python3 guidelines.py && HGW_FONTS=<fonts-dir> python3 book.py`
