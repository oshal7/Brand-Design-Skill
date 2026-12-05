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
| `boards/06-type-play-concepts.png` | Nine relationships between name and mark (round 1 of the type deep-dive) |
| `boards/07-type-play-round2.png` | Five directions refined, with one-line lockups at 56 / 32 / 20 px |
| `boards/09-colour-on-chosen-faces.png` | Six palettes on the three chosen faces, with a product card |
| `boards/10-colour-gaming-centric.png` | Six dark-first gaming palettes with an energy gradient in the mark's depth |
| `boards/11-mark-tuned-to-type.png` | The mark tuned to Host Grotesk / Hubot Sans: 30 single-property iterations, 8 families |
| `boards/12-stroke-endings.png` | Buttons kept; 40 iterations on how the h and g strokes end, 6 families |
| `boards/08-hg-world-short-name.png` | “HG World” beside the level mark: faces, caps, weight contrast, two voices, stacked, size, small sizes, on dark |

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

## 1b. Mark tuned to the type (status: 8 families, choose one)

`src/mark5.py` is the v4 construction with switchable font properties (defaults reproduce v4 exactly):
square / squircle / diamond buttons, flat horizontal or vertical terminals, superellipse corners and arcs,
D-pad variants, smile and outline weights tied to the type's stems. Families are in `src/font_mark.py`,
SVGs in `mark-v5/`. Leading candidates: **1 · Shared core** (works with both faces) and **7 · Hybrid**
(Host's round blocks, Hubot's square buttons in a rounded-square ring).

Stroke endings (`src/endings.py`, `mark-v5/endings/`), buttons unchanged: hook and smile ends as radial (v4), flat
horizontal / vertical, round cap, soft square, flick (straight tail), shear; stroke-corner radius; hook and smile weight.
Families: Round & soft · Flat & honest · Flick · Engineer + friend · Sharp.

## 2. Typeface (status: shortlist of three, founder's pick)

Chosen by the founder after rounds 1–3: **Host Grotesk 560**, **Hubot Sans 560 (normal width)**,
**Familjen Grotesk 600**, all Title case, level beside the mark (“Happy / Gaming World” and “HG World”).
Dropped: Bitter, Martian Mono caps, grip corners, any tilted or rising type.

Round 1 (HGW Sans 560 with **grip corners** on H and d) is **withdrawn**: the corners read as an add-on
hanging off the name, not part of it. HG Block / HGW Display are no longer the base either.
The `lockups/` files still show that round-1 setting and will be rebuilt once a direction is picked.

The deep-dive asks *how the name relates to the mark*, not just which font (`src/explore.py`,
`src/concepts.py`, `src/refine.py`). Directions after round 2:

| | Direction | Faces | Read |
|---|---|---|---|
| A | Built to size | Hubot Sans 560 at width 76 (alt. Barlow Semi Condensed, Instrument Sans w80) | Bowls in the block's 0.65 proportion; calm, compact, engineered |
| **B** | **Two voices** (recommended) | “Happy” Hubot 600 w76 (or Bitter 600) + “GAMING WORLD” Martian Mono 500, scaled to the same width | Advisor + specialist in one lockup; most ownable |
| C | Sturdy slab | Bitter 560–600 | Built-to-last, warm, unlike any gaming retailer |
| D | Spec plate | Martian Mono 500, three lines, caps | Signage / badge use; cold on its own |
| E | Face & depth | Hubot w76, light/heavy pair | The mark's hairline-vs-depth contrast in weight |

Rejected in round 1: tilting the name onto the mark's plane (reads sporty and unstable), extruding the name
like the mark (illegible below display sizes), wide/extended (fights the compact mark), synthetic tricks on single letters.

**HG World (short name, `src/hgworld.py`)**: always level, upright, beside the mark. Front-runners: Hubot 600 w76 “HG World”; Hubot w76 **HG** 760 + World 300 closed up (“HGWorld”); Bitter 600 for the slab route. Cap height = H/2.

All faces are SIL OFL. Body and UI: Inter 400/500/600 (or the chosen grotesk).

## 3. Casing (status: recommended)

Title case. Primary lockup **two lines: Happy / Gaming World**; the short line over the long one steps down
to the right, like the g block's drop. Three-line for square formats; one-line and **HG World** for headers and
small spaces. ALL CAPS only for signage if needed; lowercase rejected (reads casual).

Lockup rules: two-line text block = H tall (cap + 1.42 cap); gap mark → type = W/2; text centred on the mark's
area centroid (the tilt makes the bounding box misleading); tracking −1.2%.

Files: `lockups/` (outlined, no font needed), black and on-dark.

## 4. Colour (status: six directions on the chosen faces, choose one)

`boards/09-colour-on-chosen-faces.png`, data in `src/palettes2.py`: Ember & Ink (recommended) · Petrol & Apricot ·
Racing Green & Brass · Oxblood & Peach · Plum & Coral · Graphite & Sun. The mark takes its colours by part:
depth, outline + controls, face. No blue.

Gaming-centric round (`boards/10-colour-gaming-centric.png`, `src/palettes3.py`): Inferno (Ember levelled up, recommended) ·
Volt & Carbon · Arcade Sunset · Ultraviolet & Acid · Magenta & Amber · Toxic Mint & Aubergine. Dark-first; the energy gradient
lives only in the mark's depth, buttons and hero moments.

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
