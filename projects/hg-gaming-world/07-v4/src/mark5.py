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
def cut_end(shape, origin, ang_deg, mode, radial_cut, reach, k=1.0):
    """End a curved stroke. `shape` is the uncut stroke, `radial_cut` the v4 result (cut along the radius).
    Modes: horizontal / vertical (font-style flat cut through the stroke's midpoint), round (round cap),
    flick (straight tangent tail, square end, like a j or y tail), shear (end sliced from the outer edge back to
    the inner edge, a calligraphic point), blunt (cut square, then the outer corner rounded), k scales flick/shear."""
    a = math.radians(ang_deg); d = (math.cos(a), math.sin(a))
    ray = LineString([origin, (origin[0] + d[0] * 5e3, origin[1] + d[1] * 5e3)]).intersection(shape)
    if ray.is_empty: return radial_cut
    if ray.geom_type != "LineString": ray = max(ray.geoms, key=lambda g: g.length)
    (ax, ay), (bx, by) = ray.coords[0], ray.coords[-1]      # a inner (near origin), b outer
    t = ray.length; m = ((ax + bx) / 2, (ay + by) / 2)
    tan = None
    for tv in ((-d[1], d[0]), (d[1], -d[0])):
        if not radial_cut.buffer(1).contains(Point(m[0] + tv[0] * t * 0.3, m[1] + tv[1] * t * 0.3)): tan = tv
    if mode in ("horizontal", "vertical"):
        local = Point(m).buffer(reach, quad_segs=RES)
        near = radial_cut.intersection(local).centroid
        dirv = {"horizontal": (1, 0), "vertical": (0, 1)}[mode]
        for side in (1, -1):
            hp = halfplane(m, dirv, side=side)
            if hp.contains(near): return unary_union([radial_cut.difference(local), shape.intersection(local).intersection(hp)])
        return radial_cut
    if mode == "round": return unary_union([radial_cut, Point(m).buffer(t / 2, quad_segs=RES)])
    if mode == "flick":
        L = t * 1.6 * k
        return unary_union([radial_cut, Polygon([(ax, ay), (bx, by), (bx + tan[0] * L, by + tan[1] * L), (ax + tan[0] * L, ay + tan[1] * L)])])
    if mode in ("shear", "shear_in"):
        # slice from the end point on one edge back along the stroke on the other edge
        L = t * 1.4 * k
        p_end = (bx, by) if mode == "shear" else (ax, ay)
        q_back = ((ax, ay) if mode == "shear" else (bx, by)); q_back = (q_back[0] - tan[0] * L, q_back[1] - tan[1] * L)
        dv = (p_end[0] - q_back[0], p_end[1] - q_back[1])
        for side in (1, -1):
            hp = halfplane(q_back, dv, side=side)
            if hp.contains(Point(m[0] - tan[0] * t * 2, m[1] - tan[1] * t * 2)):
                local = Point(m).buffer(L + t, quad_segs=RES)
                return unary_union([radial_cut.difference(local), radial_cut.intersection(local).intersection(hp)])
        return radial_cut
    if mode == "soft":      # square end, both corners rounded (r = 0.3 t)
        r = t * 0.3 * k; local = Point(m).buffer(t * 0.75, quad_segs=RES)
        end = radial_cut.intersection(Point(m).buffer(t * 1.6, quad_segs=RES)).buffer(-r, join_style="round", quad_segs=RES).buffer(r, join_style="round", quad_segs=RES)
        return unary_union([radial_cut.difference(local), end.intersection(local)])
    return radial_cut

D = dict(corner_n=2.0, arc_n=2.0, hook_term="radial", smile_term="radial", dot_shape="round", dot_n=4.0,
         ring_n=2.0, dpad="x", dpad_arm=None, dpad_r=0.0, smile_t=None, notch=0.0, o=None, ring_w=None, smile_n=None, hook_k=1.0, smile_k=1.0, soft_stroke=0.0, soft_block=0.0, hook_t=None)

def soften(face, o):
    """soft_stroke rounds the black strokes' corners (concave in the face); soft_block rounds the face's own sharp corners."""
    if o["soft_stroke"]: face = face.buffer(o["soft_stroke"], join_style="round", quad_segs=RES).buffer(-o["soft_stroke"], join_style="round", quad_segs=RES)
    if o["soft_block"]: face = face.buffer(-o["soft_block"], join_style="round", quad_segs=RES).buffer(o["soft_block"], join_style="round", quad_segs=RES)
    return face

def h_parts(p, o):
    H, W, R = p["H"], p["W"], p["R"]
    blk = srrect(0, 0, W, H, tl=R, n=o["corner_n"])
    rb = p["shoulder"]; cB = (W - rb, p["sh_cy"]); cA = (p["hook_cx"], (o["hook_t"] or p["hook_top"]) + R)
    th = math.atan(1 / PHI)
    hook = sdisc(cA, R, o["arc_n"]).difference(sdisc(cB, rb, o["arc_n"]))
    hook = hook.intersection(box(-1e4, -1e4, 1e4, cB[1]))
    ref = hook.intersection(halfplane(cB, (-math.cos(th), -math.sin(th)), side=1))
    hook = cut_end(hook, cB, 180 + math.degrees(th), o["hook_term"], ref, rb * 0.8, o["hook_k"]) if o["hook_term"] != "radial" else ref
    face = soften(blk.difference(hook), o)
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
    smile = cut_end(smile, cU, ang, o["smile_term"], rad, rb * 0.8, o["smile_k"]) if o["smile_term"] != "radial" else rad
    smile = smile.union(box(-1e4, cU[1], 0, cL[1] + rL).intersection(sdisc(cL, rL, sn)))
    face = soften(blk.difference(smile), o)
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
    # fill any gap the sweep leaves inside a slit (a heavier smile would otherwise show the ground)
    depth = unary_union([Polygon(q.exterior) for q in (getattr(depth, "geoms", None) or [depth])])
    ctrl = unary_union([hc, gc])
    R = lambda g: affinity.rotate(g, -tilt, origin=(0, 0)) if tilt else g
    return dict(depth=R(depth), line=R(outer.difference(inner)), face=R(inner.difference(ctrl)), ctrl=R(ctrl.intersection(inner)))
