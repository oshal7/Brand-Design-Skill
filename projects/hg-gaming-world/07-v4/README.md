# HG Gaming World — v4: mark geometry, typeface, casing, colour

A fresh start from the founder's tilted outline + extrusion mark (`reference/founder-artwork-v4.png`).
Order of work: finalise the mark's geometry → choose the typeface → decide how the name is set → colour.

| Board | What it decides |
|---|---|
| `boards/01-mark-construction.png` | The mark rebuilt as exact geometry, with measured vs final values |
| `boards/02-type-screening.png` | 28 open-licence faces beside the mark, all at Medium |
| `boards/02b-weight-calibration.png` | 400–700 for the four shortlisted faces, in a real lockup |
| `boards/03-typeface-decision.png` | Why earlier type failed, HGW Display at lower weights, the shortlist, HGW Sans |
| `boards/04-casing-and-lockups.png` | Title case / caps / lowercase, 1–3 lines, short and vertical lockups |
| `boards/05-colour-directions.png` | Four palettes from the positioning, with contrast ratios |

## 1. Mark (status: ready for review)

Everything derives from the block height **H**:

| Element | Founder's artwork | v4 |
|---|---|---|
| Block | 0.651 H wide | W = 0.65 H |
| g block drop | 0.335 H | H/3 |
| Grip radius (h top-left, g bottom-right) | 0.380 H | **R = H/φ²** |
| Depth vector | (0.14, 0.09) H, 31.5° | **dx = R/φ², dy = dx/φ** (31.7°) |
| Tilt | 11.8° | 12° |
| Outline / gap | 0.019 H / 0.049 H | H/50 / H/20 |
| Hook + smile shoulder | 0.176 H | 0.175 H = button-ring radius ≈ D-pad half-span |
| Cut terminals | ≈ 32° / ≈ 48° | 31.7° (depth axis) / 45° (the D-pad's X) |
| Controls | — | centred in each block's W × W square; **g = h turned 180°** |

The slits are real cuts through the 3D block, so the extrusion shows through them. Each block is
extruded on its own; faces paint over all depth.

Files: `mark/` (tilted and upright; two-colour black, white, on-dark; true one-colour with the face knocked out).

## 2. Typeface (status: recommended, awaiting sign-off)

**HGW Sans** = Hubot Sans (SIL OFL 1.1) at the brand weights, with a plain zero, renamed as the licence
requires ("Hubot" is a Reserved Font Name). Files in `font/`: Regular 400, Medium 500, **Wordmark 560**,
SemiBold 600, Bold 700 (TTF + WOFF2) and `OFL.txt`.

- Why it fits: rounded-rectangle bowls with flat sides (the block shape), sharp stem corners, small notches
  at joins (the slits), a squared y. Precise and engineered: the hardware specialist.
- Weight 560: stem ≈ 3.5 outline widths at lockup size; matches the mark's face and controls, not its shadow.
- One custom detail in the logo only, **grip corners**: the first letter's top-left and the last letter's
  bottom-right are rounded at 0.382 × cap height, the mark's own R/H ratio.
- HGW Display at lower weights was tried and rejected: its diagonal-rounding rule breaks the letters below ExtraBold.
- Body and UI: Inter 400/500/600.

## 3. Casing (status: recommended)

Title case. Primary lockup **two lines: Happy / Gaming World**; the short line over the long one steps down
to the right, like the g block's drop. Three-line for square formats; one-line and **HG World** for headers and
small spaces. ALL CAPS only for signage if needed; lowercase rejected (reads casual).

Lockup rules: two-line text block = H tall (cap + 1.42 cap); gap mark → type = W/2; text centred on the mark's
area centroid (the tilt makes the bounding box misleading); tracking −1.2%.

Files: `lockups/` (outlined, no font needed), black and on-dark.

## 4. Colour (status: four directions, choose one)

Ember & Ink (recommended) · Plum & Coral · Graphite & Sun · Petrol & Apricot. Palette data and WCAG contrast in
`src/palettes.py`. Coloured files are made once a direction is chosen.

## Open items

- Curve-fit the masters to true Béziers before print (arcs are fine polylines now: ~1,300 anchors in the mark).
- Small-size cut of the mark (the H/50 outline gets thin below ~40 px).
- Devanagari partner face if Hindi is needed (HGW Sans and Inter are Latin).
- Trademark search before launch.

## Rebuild

```bash
pip install shapely fonttools brotli uharfbuzz
cd src && python3 export.py ..          # mark + lockups
```
Boards are HTML rendered with Playwright (`construction.py`, `screen.py`, `calib.py`, `type_board.py`,
`colour_board.py`); the screening fonts are the Google Fonts variable files (OFL).
