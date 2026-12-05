"""Mark v5: the v4 construction with switchable 'font DNA' properties.
Every option defaults to v4, so mark5.build(**{}) == mark.build()."""
import math
from shapely.geometry import Polygon, Point, box, LineString
from shapely.ops import unary_union
from shapely import affinity
from mark import P as P4, PHI, RES, halfplane, sweep

def sq_pts(cx, cy, rx, ry, n, a0=0, a1=360, N=RES * 4):
    out = []
    for i in range(N + 1):
        a = math.radians(a0 + (a1 - a0) * i / N); c, s = math.cos(a), math.sin(a)
        out.append((cx + rx * math.copysign(abs(c) ** (2 / n), c), cy + ry * math.copysign(abs(s) ** (2 / n), s)))
    return out
def sdisc(c, r, n=2.0):
    return Point(c).buffer(r, quad_segs=RES) if n == 2 else Polygon(sq_pts(c[0], c[1], r, r, n))
def srrect(x0, y0, x1, y1, tl=0, tr=0, br=0, bl=0, n=2.0):
    pts = []
    def arc(cx, cy, r, a0, a1):
        if r <= 0: pts.append((cx, cy)); return
        pts.extend(sq_pts(cx, cy, r, r, n, a0, a1, RES))
    arc(x0 + tl, y0 + tl, tl, 180, 270); arc(x1 - tr, y0 + tr, tr, 270, 360)
    arc(x1 - br, y1 - br, br, 0, 90); arc(x0 + bl, y1 - bl, bl, 90, 180)
    return Polygon(pts)
def dot(c, r, shape="round", n=4.0, half=40.0):
    """half: half-side of a square dot; 40 leaves an outline-wide (20) gap between neighbouring dots."""
    if shape == "round": return Point(c).buffer(r, quad_segs=RES)
    if shape == "square": return box(c[0] - half, c[1] - half, c[0] + half, c[1] + half)
    if shape == "diamond": return affinity.rotate(box(c[0] - 46, c[1] - 46, c[0] + 46, c[1] + 46), 45, origin=c)
    return sdisc(c, half * 1.06, n)
def cut_end(shape, origin, ang_deg, mode, radial_cut, reach):
    """End a curved stroke with a font-style cut. The v4 radial cut is kept everywhere except within `reach`
    of the terminal, where the uncut stroke is ended by a horizontal or vertical line through the stroke's midpoint."""
    a = math.radians(ang_deg); d = (math.cos(a), math.sin(a))
    ray = LineString([origin, (origin[0] + d[0] * 5e3, origin[1] + d[1] * 5e3)]).intersection(shape)
    if ray.is_empty: return radial_cut
    m = ray.interpolate(0.5, normalized=True); m = (m.x, m.y)
    local = Point(m).buffer(reach, quad_segs=RES)
    ref = radial_cut.difference(local).representative_point() if not radial_cut.difference(local).is_empty else radial_cut.centroid
    near = radial_cut.intersection(local).centroid       # a point of the stroke just inside the terminal
    dirv = {"horizontal": (1, 0), "vertical": (0, 1)}[mode]
    for side in (1, -1):
        hp = halfplane(m, dirv, side=side)
        if hp.contains(near): return unary_union([radial_cut.difference(local), shape.intersection(local).intersection(hp)])
    return radial_cut

D = dict(corner_n=2.0, arc_n=2.0, hook_term="radial", smile_term="radial", dot_shape="round", dot_n=4.0,
         ring_n=2.0, dpad="x", dpad_arm=None, dpad_r=0.0, smile_t=None, notch=0.0, o=None, ring_w=None, smile_n=None)

def h_parts(p, o):
    H, W, R = p["H"], p["W"], p["R"]
    blk = srrect(0, 0, W, H, tl=R, n=o["corner_n"])
    rb = p["shoulder"]; cB = (W - rb, p["sh_cy"]); cA = (p["hook_cx"], p["hook_top"] + R)
    th = math.atan(1 / PHI)
    hook = sdisc(cA, R, o["arc_n"]).difference(sdisc(cB, rb, o["arc_n"]))
    hook = hook.intersection(box(-1e4, -1e4, 1e4, cB[1]))
    ref = hook.intersection(halfplane(cB, (-math.cos(th), -math.sin(th)), side=1))
    hook = cut_end(hook, cB, 180 + math.degrees(th), o["hook_term"], ref, rb * 0.8) if o["hook_term"] != "radial" else ref
    face = blk.difference(hook)
    cx, cy, s = W / 2, H - W / 2 + p["dpad_drop"], p["dpad_span"] / 2
    a = (o["dpad_arm"] or p["dpad_arm"]) / 2; g = p["dpad_x"]
    plus = unary_union([box(cx - a, cy - s, cx + a, cy + s), box(cx - s, cy - a, cx + s, cy + a)])
    if o["dpad_r"]: plus = plus.buffer(-o["dpad_r"], join_style="round").buffer(o["dpad_r"], join_style="round", quad_segs=RES)
    if o["dpad"] == "x":
        xb = unary_union([LineString([(cx - 2*s, cy - 2*s), (cx + 2*s, cy + 2*s)]).buffer(g / 2, cap_style=2),
                          LineString([(cx - 2*s, cy + 2*s), (cx + 2*s, cy - 2*s)]).buffer(g / 2, cap_style=2)])
        plus = plus.difference(xb)
    elif o["dpad"] == "notch":      # ink traps: the X only bites into the four inner corners
        k = o["notch"] or a * 0.9
        for sx, sy in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            q = (cx + sx * a, cy + sy * a)
            plus = plus.difference(LineString([q, (q[0] - sx * k, q[1] - sy * k)]).buffer(g / 2, cap_style=2))
    elif o["dpad"] == "split":      # four separate square-ended arrows (the plus cut by a + gap)
        plus = plus.difference(box(cx - a, cy - a, cx + a, cy + a).buffer(g * 0.0)).union(Point(cx, cy).buffer(0))
        plus = unary_union([box(cx - a, cy - s, cx + a, cy - a - g / 2), box(cx - a, cy + a + g / 2, cx + a, cy + s),
                            box(cx - s, cy - a, cx - a - g / 2, cy + a), box(cx + a + g / 2, cy - a, cx + s, cy + a)])
    return blk, face, plus

def g_parts(p, o):
    H, W, R = p["H"], p["W"], p["R"]
    blk = srrect(0, 0, W, H, tl=p["r_small"], br=R, n=o["corner_n"])
    rb = p["shoulder"]; cU = (rb, H - p["sh_cy"])
    drop = o["smile_t"] or p["smile_drop"]
    rL = rb + max(p["smile_grow"], drop / 2 + 2); cL = (cU[0], cU[1] + drop + rb - rL)
    sn = o["smile_n"] or o["arc_n"]
    smile = sdisc(cL, rL, sn).difference(sdisc(cU, rb, sn))
    smile = smile.intersection(box(-1e4, cU[1], 1e4, 1e4))
    ang = p["smile_end"]
    rad = smile.intersection(halfplane(cU, (math.cos(math.radians(ang)), math.sin(math.radians(ang))), side=1))
    smile = cut_end(smile, cU, ang, o["smile_term"], rad, rb * 0.8) if o["smile_term"] != "radial" else rad
    smile = smile.union(box(-1e4, cU[1], 0, cL[1] + rL).intersection(sdisc(cL, rL, sn)))
    face = blk.difference(smile)
    c = (W / 2, W / 2); rr = p["ring_r"]
    ring = sdisc(c, rr, o["ring_n"])
    if o["ring_w"]: ring = ring.difference(sdisc(c, rr - o["ring_w"], o["ring_n"]))
    ring = ring.difference(unary_union([dot((c[0] + dx, c[1] + dy), p["dot_r"], o["dot_shape"], o["dot_n"])
              for dx, dy in [(0, -p["dot_off"]), (p["dot_off"], 0), (0, p["dot_off"]), (-p["dot_off"], 0)]]))
    return blk, face, ring

def parts(tilt=None, p=None, **opt):
    """Returns dict(depth, line, face, ctrl) in the tilted frame (same frame as mark.build)."""
    p = dict(P4, **(p or {})); o = dict(D, **opt); tilt = p["tilt"] if tilt is None else tilt
    _, hf, hc = h_parts(p, o); _, gf, gc = g_parts(p, o)
    off = (p["W"] + p["gap"], p["stagger"]); gf, gc = (affinity.translate(x, *off) for x in (gf, gc))
    ow = o["o"] or p["o"]; dx, dy = p["ext"]; mit = dict(quad_segs=RES, join_style="mitre", mitre_limit=4)
    outer = unary_union([f.buffer(ow / 2, **mit) for f in (hf, gf)]); inner = unary_union([f.buffer(-ow / 2, **mit) for f in (hf, gf)])
    depth = unary_union([sweep(f.buffer(ow / 2, **mit), dx, dy) for f in (hf, gf)])
    ctrl = unary_union([hc, gc])
    R = lambda g: affinity.rotate(g, -tilt, origin=(0, 0)) if tilt else g
    return dict(depth=R(depth), line=R(outer.difference(inner)), face=R(inner.difference(ctrl)), ctrl=R(ctrl.intersection(inner)))
