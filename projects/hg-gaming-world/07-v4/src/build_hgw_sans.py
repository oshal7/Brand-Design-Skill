"""HGW Sans: Hubot Sans (OFL, Reserved Font Name "Hubot") instanced at the brand weights, with a plain zero
(the stock zero carries a dot). Renamed as the OFL requires for a modified version."""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
SRC, OUT = sys.argv[1], sys.argv[2]
WEIGHTS = {400: "Regular", 500: "Medium", 560: "Wordmark", 600: "SemiBold", 700: "Bold"}
def plain_zero(tt, name):
    g = tt["glyf"][name]
    if g.numberOfContours != 3: return False
    coords, ends, flags = g.coordinates, g.endPtsOfContours, g.flags
    starts = [0] + [e + 1 for e in ends[:-1]]
    def area(i):
        pts = coords[starts[i]:ends[i] + 1]; n = len(pts)
        return abs(sum(pts[k][0] * pts[(k + 1) % n][1] - pts[(k + 1) % n][0] * pts[k][1] for k in range(n))) / 2
    drop = min(range(3), key=area)                         # the dot/slash is the smallest contour
    keep = [i for i in range(3) if i != drop]
    from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
    nc, nf, ne = [], bytearray(), []
    for i in keep:
        seg = list(range(starts[i], ends[i] + 1))
        nc += [coords[k] for k in seg]; nf += bytes(flags[k] for k in seg); ne.append(len(nc) - 1)
    g.coordinates = GlyphCoordinates(nc); g.flags = nf; g.endPtsOfContours = ne; g.numberOfContours = 2
    g.program = None if not hasattr(g, "program") else g.program
    g.recalcBounds(tt["glyf"]); return True
for w, sty in WEIGHTS.items():
    tt = instantiateVariableFont(TTFont(SRC), {"wght": w, "wdth": 100}, updateFontNames=False)
    done = [n for n in ("zero", "zero.tf") if plain_zero(tt, n)]
    tt["OS/2"].usWeightClass = w
    n = tt["name"]; fam = "HGW Sans"; ps = f"HGWSans-{sty}"
    for rid in (1, 2, 3, 4, 6, 16, 17, 21, 22, 25):
        n.removeNames(nameID=rid)
    for pid, eid, lid in ((3, 1, 0x409), (1, 0, 0)):
        n.setName(fam if sty in ("Regular", "Bold") else f"{fam} {sty}", 1, pid, eid, lid)
        n.setName("Bold" if sty == "Bold" else "Regular", 2, pid, eid, lid)
        n.setName(f"{ps};1.000", 3, pid, eid, lid); n.setName(f"{fam} {sty}", 4, pid, eid, lid); n.setName(ps, 6, pid, eid, lid)
        n.setName(fam, 16, pid, eid, lid); n.setName(sty, 17, pid, eid, lid)
    n.setName("Copyright 2021 The Hubot Sans Project Authors (https://github.com/github/hubot-sans), with Reserved Font Name \"Hubot\". "
              "Modified for HG Gaming World (static brand weights, plain zero) and renamed HGW Sans.", 0, 3, 1, 0x409)
    for t in ("STAT", "fvar", "gvar", "avar", "HVAR", "MVAR", "cvar"):
        if t in tt: del tt[t]
    tt.save(f"{OUT}/HGWSans-{sty}.ttf"); tt.flavor = "woff2"; tt.save(f"{OUT}/HGWSans-{sty}.woff2")
    print(sty, "plain zero:", done)
