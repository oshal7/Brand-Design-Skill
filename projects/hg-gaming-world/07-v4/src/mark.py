"""HG mark v4 — parametric construction of the tilted outline + extrusion mark.

Everything derives from the block height H. Proportions measured from the founder's artwork,
then rationalised:  H : W = 3 : 2, stagger = H/3, grip radius R = H/phi^2,
extrusion dx = R/phi^2, dy = dx/phi (31.7 deg in the block frame), tilt 12 deg.
The g block is the h block turned 180 degrees (two halves of one controller).
Coordinates: y down, block frame before tilt."""
import math, sys
from shapely.geometry import Polygon, Point, box, LineString
from shapely.ops import unary_union
from shapely import affinity

PHI = (1 + 5 ** 0.5) / 2
RES = 96

P = dict(
    H=1000.0,
    W=650.0,                 # 13 units of H/20 (measured 0.651 H)
    stagger=1000.0 / 3,      # g drops one module
    gap=50.0,                # 1 unit = 2.5 outlines (measured 49)
    R=1000.0 / PHI**2,       # 381.97 grip radius (h top-left, g bottom-right)
    r_small=56.0,            # g top-left soft corner  (= R / phi^4)
    o=20.0,                  # outline weight (H/50)
    shoulder=175.0,          # hook shoulder radius = button ring radius = D-pad half span
    hook_top=136.0,          # bar above the hook (fitted)
    hook_cx=550.0,           # hook arc centre x (fitted; arc radius = R)
    sh_cy=360.0,             # shoulder centre height
    smile_drop=40.0,         # smile crescent: lower arc dropped by 2 outlines
    smile_grow=22.0,         # lower arc slightly larger so the smile opens through the left edge
    smile_end=45.0,          # smile terminal: radial cut at 45 deg
    dpad_span=350.0, dpad_arm=140.0, dpad_x=50.0,
    ring_r=180.0, dot_r=52.0, dot_off=100.0, dpad_drop=10.0,
    tilt=12.0,
)
P["ext"] = (P["R"] / PHI**2, P["R"] / PHI**3)   # (145.9, 90.2)

def disc(c, r): return Point(c).buffer(r, quad_segs=RES)

def rrect(x0, y0, x1, y1, tl=0, tr=0, br=0, bl=0):
    pts = []
    def arc(cx, cy, r, a0, a1):
        if r <= 0: pts.append((cx, cy)); return
        for i in range(RES + 1):
            a = math.radians(a0 + (a1 - a0) * i / RES); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    arc(x0 + tl, y0 + tl, tl, 180, 270); arc(x1 - tr, y0 + tr, tr, 270, 360)
    arc(x1 - br, y1 - br, br, 0, 90); arc(x0 + bl, y1 - bl, bl, 90, 180)
    return Polygon(pts)

def halfplane(p0, d, side=1, L=1e4):
    """Half-plane left (side=1) of the directed line p0 + t d (y down => 'left' is visually right-hand rotated)."""
    dx, dy = d; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
    nx, ny = -dy * side, dx * side
    a = (p0[0] - dx * L, p0[1] - dy * L); b = (p0[0] + dx * L, p0[1] + dy * L)
    return Polygon([a, b, (b[0] + nx * L, b[1] + ny * L), (a[0] + nx * L, a[1] + ny * L)])

def h_parts(p=P):
    H, W, R = p["H"], p["W"], p["R"]
    blk = rrect(0, 0, W, H, tl=R)
    # hook: crescent between arc A (radius R, the grip radius) and the shoulder B (tangent to the right edge),
    # ended by a radial cut along the extrusion axis (atan 1/phi = 31.7 deg)
    rb = p["shoulder"]; cB = (W - rb, p["sh_cy"])
    cA = (p["hook_cx"], p["hook_top"] + R)
    th = math.atan(1 / PHI)
    hook = disc(cA, R).difference(disc(cB, rb))
    hook = hook.intersection(box(-1e4, -1e4, 1e4, cB[1]))
    hook = hook.intersection(halfplane(cB, (-math.cos(th), -math.sin(th)), side=1))
    face = blk.difference(hook)
    # D-pad centred in the bottom W x W square: plus minus an X
    cx, cy, s, a, g = W / 2, H - W / 2 + p["dpad_drop"], p["dpad_span"] / 2, p["dpad_arm"] / 2, p["dpad_x"]
    plus = unary_union([box(cx - a, cy - s, cx + a, cy + s), box(cx - s, cy - a, cx + s, cy + a)])
    xb = unary_union([LineString([(cx - 2*s, cy - 2*s), (cx + 2*s, cy + 2*s)]).buffer(g / 2, cap_style=2),
                      LineString([(cx - 2*s, cy + 2*s), (cx + 2*s, cy - 2*s)]).buffer(g / 2, cap_style=2)])
    ctrl = plus.difference(xb)
    return blk, face, ctrl, dict(cA=cA, cB=cB)

def g_parts(p=P):
    H, W, R = p["H"], p["W"], p["R"]
    blk = rrect(0, 0, W, H, tl=p["r_small"], br=R)
    # smile: bowl circle U = the h shoulder turned 180 deg; lower arc L dropped and grown
    rb = p["shoulder"]; cU = (rb, H - p["sh_cy"])
    rL = rb + p["smile_grow"]; cL = (cU[0] - p["smile_grow"] * 0.0, cU[1] + p["smile_drop"] - p["smile_grow"] + p["smile_grow"])
    cL = (cU[0], cU[1] + p["smile_drop"] + rb - rL)   # keep the crescent's bottom thickness = smile_drop
    smile = disc(cL, rL).difference(disc(cU, rb))
    smile = smile.intersection(box(-1e4, cU[1], 1e4, 1e4))                # lower half
    ang = math.radians(p["smile_end"])
    smile = smile.intersection(halfplane(cU, (math.cos(ang), math.sin(ang)), side=1))  # radial 45 deg terminal
    smile = smile.union(box(-1e4, cU[1], 0, cL[1] + rL).intersection(disc(cL, rL)))     # open through left edge
    face = blk.difference(smile)
    c = (W / 2, W / 2)
    ring = disc(c, p["ring_r"]).difference(unary_union([disc((c[0] + dx, c[1] + dy), p["dot_r"])
              for dx, dy in [(0, -p["dot_off"]), (p["dot_off"], 0), (0, p["dot_off"]), (-p["dot_off"], 0)]]))
    return blk, face, ring, dict(cU=cU, cL=cL)

def sweep(g, dx, dy):
    polys = [g] if g.geom_type == "Polygon" else [q for q in g.geoms if q.geom_type == "Polygon"]
    parts = [g, affinity.translate(g, dx, dy)]
    for q in polys:
        for ring in [q.exterior] + list(q.interiors):
            c = list(ring.coords)
            for u, v in zip(c, c[1:]):
                quad = Polygon([u, v, (v[0] + dx, v[1] + dy), (u[0] + dx, u[1] + dy)])
                if quad.area > 1e-6: parts.append(quad.buffer(0))
    return unary_union(parts)

def build(p=P, tilt=None, style="outline"):
    """Returns layers [(name, geom)] in paint order. style: outline (white face, black line+depth) | solid."""
    tilt = p["tilt"] if tilt is None else tilt
    hb, hf, hc, _ = h_parts(p); gb, gf, gc, _ = g_parts(p)
    off = (p["W"] + p["gap"], p["stagger"])
    gf, gc = (affinity.translate(x, *off) for x in (gf, gc))
    o, (dx, dy) = p["o"], p["ext"]
    mit = dict(quad_segs=RES, join_style="mitre", mitre_limit=4)
    faces = [hf, gf]
    # each block swept on its own; faces painted over all depth (faces share the front plane)
    depth = unary_union([sweep(f.buffer(o / 2, **mit), dx, dy) for f in faces])
    inner = unary_union([f.buffer(-o / 2, **mit) for f in faces])
    ctrl = unary_union([hc, gc])
    T = lambda g: affinity.rotate(g, -tilt, origin=(0, 0)) if tilt else g
    if style == "solid":
        return [("ink", T(depth.difference(unary_union(faces)).union(ctrl))), ]
    return [("ink", T(depth)), ("face", T(inner.difference(ctrl)))]

def bounds(geoms, pad=0):
    b = unary_union(geoms).bounds
    return (b[0] - pad, b[1] - pad, b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad)

def path_d(g, nd=2):
    polys = [g] if g.geom_type == "Polygon" else [q for q in getattr(g, "geoms", []) if q.geom_type == "Polygon"]
    out = []
    for q in polys:
        for ring in [q.exterior] + list(q.interiors):
            c = list(ring.coords)[:-1]
            if len(c) < 3: continue
            out.append("M" + "L".join(f"{x:.{nd}f} {y:.{nd}f}".replace(".00", "") for x, y in c) + "Z")
    return "".join(out)

def svg(layers, vb, colours, title="HG mark", bg=None, w=None):
    x, y, ww, hh = vb
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {ww:.1f} {hh:.1f}"' + (f' width="{w}"' if w else "") + f'><title>{title}</title>'
    if bg: s += f'<rect x="{x:.1f}" y="{y:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="{bg}"/>'
    for name, g in layers:
        s += f'<path fill="{colours.get(name, "#000")}" fill-rule="evenodd" d="{path_d(g.simplify(0.15))}"/>'
    return s + "</svg>"

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for t, nm in [(P["tilt"], "tilted"), (0, "upright")]:
        L = build(tilt=t); vb = bounds([g for _, g in L], 40)
        open(f"{out}/hg-v4-{nm}.svg", "w").write(svg(L, vb, {"ink": "#0B0B0F", "face": "#FFFFFF"}))
    print("ok", P["ext"])
