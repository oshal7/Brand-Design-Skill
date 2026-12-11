# Happy Gaming World: brand system

The existing logo is kept as is. The system is built on top of it.

- `logo/`: logo files in SVG: horizontal, stacked and symbol, each as primary, on-lime, reversed, on-night and mono (violet/black/white). PNG previews are in `logo/png/`.
  - `logo/source/hgw-logo-original.png`: the supplied logo (303 px).
  - `logo/source/hgw-symbol-traced.svg`: a smoothed vector trace of that PNG. **Interim:** replace it with the master vector (SVG/AI/Figma) and re-run `src/system.py`; every variant regenerates.
  - Wordmark: reset in Host Grotesk 700, sentence case, tracking −3.9%, matched to the original by overlay.
- `system/brand-system.html` / `.png`: colours, gradients, graphic devices, campaign posters, product UI, type scale and rules.
- `src/system.py`: regenerates everything (needs fontTools and static Host Grotesk instances `HG-700.ttf`).
- `explorations/round1-new-mark/`: earlier new-logo concepts, set aside (the existing logo is retained).

## Core
| Role | Name | HEX |
|---|---|---|
| Existing: logo line, primary | Happy Violet | #3E00DF |
| Existing: logo fill | Lavender | #F1ECFF |
| New accent | Volt Lime | #C6F432 |
| Depth / Extrusion shadow | Deep Violet | #22007F |
| Support | Lilac / Mint / Night | #B7A3FF / #BDF4E6 / #0E0A24 |

Gradients: Hyperspace, Volt Glow, Level Up (accent only) and Night Arcade.
Devices: the Extrusion (hard offset shadow), supersized pad crops, and the d-pad and button icons.
