# Happy Gaming World — Pattern System v1

One atom, the **chamfer pixel**: a square pixel of side `u` with its bottom-right corner cut at 45° by `u/4`. This is the same cut the homepage uses on its cards and buttons. Every pattern sits on one grid (gap `u/8`), so any two patterns can share a layout.

- `hgw-pattern-system.pdf` / `.html` / `slides/` — the presentation (14 slides)
- `svg/` — the pattern library:
  - `hgw-pattern-[name]-[ground]-[format].svg`
  - `-transparent` masters
  - Drift anchor fillers
  - the atom
- `ref/` — the UI references we started from (the Lollipop homepage wireframe)
- Generator: `../../work/patlib.py` (pattern functions) and `../../work/patterns.py` (builds the library and the deck)

| Pattern | Role | Sub-brand |
|---|---|---|
| Drift | **Core**: dissolve from a corner along a 45° front | HG World Signature / everything |
| Grid | Outline grid with lit pixels | HG Renew Certified, UI |
| Pad | D-pad and face buttons | Console Doctor |
| Level | Rising columns with lit tops | Game Refuel |
| Scan | Chamfered scanlines | PicXL TVs |
| Mega | Drift at 3× scale | HG Retro & PlayBro |
| Swap | Opposing chevrons | Buyback & Exchange |
| Rush | Play-direction chevrons | Drops & Launches |
| Stair | 45° stepped bands | Dividers, headers |
