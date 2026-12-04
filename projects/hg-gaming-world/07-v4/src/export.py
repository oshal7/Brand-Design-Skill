"""Export v4 masters: mark + lockups as outlined SVG (no live text). Greyscale until a palette is chosen."""
import sys, os; sys.path.insert(0, '.')
from mark import build, bounds
from lockup import lockup, LAYOUTS
from svgutil import geom_svg
from shapely.ops import unary_union
OUT = sys.argv[1]; os.makedirs(f"{OUT}/mark", exist_ok=True); os.makedirs(f"{OUT}/lockups", exist_ok=True)
INK, WHITE, VOID = "#0B0B0F", "#FFFFFF", "#0B0B0F"
def pad_of(geoms): b = unary_union(geoms).bounds; return 0.06 * max(b[2]-b[0], b[3]-b[1])
for nm, t in [("tilted", None), ("upright", 0)]:
    L = dict(build(tilt=t)); g = [L["ink"], L["face"]]; pd = pad_of(g)
    open(f"{OUT}/mark/hg-mark-{nm}-black.svg", "w").write(geom_svg([(L["ink"], INK), (L["face"], WHITE)], pad=pd))
    open(f"{OUT}/mark/hg-mark-{nm}-on-dark.svg", "w").write(geom_svg([(L["ink"], WHITE), (L["face"], VOID)], pad=pd, bg=VOID))
    open(f"{OUT}/mark/hg-mark-{nm}-white.svg", "w").write(geom_svg([(L["ink"], WHITE), (L["face"], VOID)], pad=pd))
    solo = L["ink"].difference(L["face"])   # true one-colour: face knocked out
    open(f"{OUT}/mark/hg-mark-{nm}-one-colour-black.svg", "w").write(geom_svg([(solo, INK)], pad=pd))
    open(f"{OUT}/mark/hg-mark-{nm}-one-colour-white.svg", "w").write(geom_svg([(solo, WHITE)], pad=pd))
for n in LAYOUTS:
    if n == "lower-two": continue
    L = lockup(n); geoms = [g for g in (L["ink"], L["face"], L["text"]) if g is not None]; pd = pad_of(geoms) * 0.6
    lay = lambda ink, face, text: [(g, c) for g, c in ((L["ink"], ink), (L["face"], face), (L["text"], text)) if g is not None]
    open(f"{OUT}/lockups/hgw-{n}-black.svg", "w").write(geom_svg(lay(INK, WHITE, INK), pad=pd))
    open(f"{OUT}/lockups/hgw-{n}-on-dark.svg", "w").write(geom_svg(lay(WHITE, VOID, WHITE), pad=pd, bg=VOID))
print("ok")
