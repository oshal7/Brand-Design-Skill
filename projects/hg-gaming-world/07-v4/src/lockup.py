"""Lockup system for the v4 mark + HGW wordmark. Units: mark block height H = 1000.
Rules: gap mark->type = W/2; text block centred on the mark's area centroid (optical centre, not the
tilted bounding box); sizes fixed per layout so every lockup is reproducible."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from mark import build, P
from wordmark import word
from shapely.ops import unary_union
from shapely import affinity

GRIP = 0.382
LAYOUTS = {   # name: (lines, cap height in H units, leading, tracking, arrangement)
    "two-line":   (["Happy", "Gaming World"], 1000 / 2.42, 1.42, -0.012, "h"),   # block = cap + 1.42 cap = H
    "one-line":   (["Happy Gaming World"], 400, 1.42, -0.012, "h"),
    "three-line": (["Happy", "Gaming", "World"], 1250 / 3.84, 1.42, -0.012, "h"),
    "caps-one":   (["HAPPY GAMING WORLD"], 360, 1.42, 0.04, "h"),
    "caps-two":   (["HAPPY", "GAMING WORLD"], 1000 / 2.42, 1.42, 0.03, "h"),
    "lower-two":  (["happy", "gaming world"], 1000 / 2.42, 1.42, -0.015, "h"),
    "short":      (["HG World"], 440, 1.42, -0.012, "h"),
    "vertical":   (["Happy Gaming World"], 300, 1.42, -0.012, "v"),
    "wordmark":   (["Happy", "Gaming World"], 1000 / 2.42, 1.42, -0.012, "w"),
}

def mark_layers(tilt=None):
    L = dict(build(tilt=tilt)); return L["ink"], L["face"]

def lockup(name, tilt=None, grip=GRIP):
    lines, cap, lead, tr, arr = LAYOUTS[name]
    ink, face = mark_layers(tilt)
    m = unary_union([ink, face]); mb = m.bounds; cy = m.centroid.y
    txt = word(lines, cap, leading=lead, tracking=tr, grip_r=grip, align="center" if arr == "v" else "left")
    tb = txt.bounds
    if arr == "w":
        return {"ink": None, "face": None, "text": txt}
    if arr == "h":
        top = -cap; bottom = (len(lines) - 1) * lead * cap          # cap top .. last baseline
        dy = cy - (top + bottom) / 2
        txt = affinity.translate(txt, mb[2] + P["W"] / 2 - tb[0], dy)
    else:   # vertical: mark centred above, gap W/2
        dx = (mb[0] + mb[2]) / 2 - (tb[0] + tb[2]) / 2
        txt = affinity.translate(txt, dx, mb[3] + P["W"] / 2 + cap)
    return {"ink": ink, "face": face, "text": txt}
