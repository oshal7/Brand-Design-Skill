"""Type-play exploration engine: any font/axes, multi-line, three relations to the mark."""
import sys, os, math, hashlib; sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../src"))
from typo import glyph_shapes
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from shapely.ops import unary_union
from shapely import affinity
from mark import build, P, sweep, RES
FD = "/tmp/claude-0/s/796714144857/scratchpad/fonts"; CACHE = FD + "/inst"; os.makedirs(CACHE, exist_ok=True)

def inst(fam, **axes):
    src = f"{FD}/{fam}.ttf"
    if not axes: return src
    key = fam + "-" + "-".join(f"{k}{v}" for k, v in sorted(axes.items())); out = f"{CACHE}/{key}.ttf"
    if not os.path.exists(out):
        t = TTFont(src); ok = {a.axisTag for a in t["fvar"].axes}
        instantiateVariableFont(t, {k: v for k, v in axes.items() if k in ok}).save(out)
    return out

def tline(path, text, cap, tracking=0.0):
    gl, _ = glyph_shapes(path, text, cap, tracking=tracking)
    return unary_union([g for _, g, _ in gl if g is not None and not g.is_empty])

def mixed(segs, cap, space=0.28):
    """One line from segments [(text, path, tracking, scale)], baseline-aligned, `space` x cap between them."""
    out = []; x = 0
    for i, (t, p, tr, sc) in enumerate(segs):
        g = tline(p, t, cap * sc, tr); b = g.bounds
        out.append(affinity.translate(g, x - b[0], 0)); x += b[2] - b[0] + space * cap
    return unary_union(out)

def block(lines, cap, leading=1.42):
    """lines: [(text, path, tracking[, cap_scale])]. Baseline 1 at y=0. Returns (geom, top, bottom)."""
    parts = []; y = 0; caps = []
    for i, ln in enumerate(lines):
        text, path, tr = ln[:3]; c = cap * (ln[3] if len(ln) > 3 else 1)
        if i: y += (ln[4] * cap) if len(ln) > 4 else (leading * c if len(ln) > 3 else leading * cap)
        parts.append(affinity.translate(mixed(text, c, tr) if isinstance(text, list) else tline(path, text, c, tr), 0, y)); caps.append(c)
    return unary_union(parts), -caps[0], y

def lock(lines, cap, leading=1.42, mode="level", gap=None, depth_scale=1.0, below=False):
    gap = P["W"] / 2 if gap is None else gap
    tilt = 0 if mode == "plane" else None
    L = dict(build(tilt=tilt)); ink, face = L["ink"], L["face"]
    m = unary_union([ink, face]); mb = m.bounds; cy = m.centroid.y
    txt, top, bot = block(lines, cap, leading); tb = txt.bounds
    if below:
        txt = affinity.translate(txt, (mb[0] + mb[2]) / 2 - (tb[0] + tb[2]) / 2, mb[3] + gap - top)
    else:
        txt = affinity.translate(txt, mb[2] + gap - tb[0], cy - (top + bot) / 2)
    out = {"ink": ink, "face": face, "text": txt, "tdepth": None}
    if mode == "plane":
        rot = lambda g: affinity.rotate(g, -P["tilt"], origin=(0, 0))
        out = {k: (rot(v) if v is not None else None) for k, v in out.items()}
    if mode == "depth":
        o = P["o"] * depth_scale
        dx, dy = P["ext"]; a = math.radians(-P["tilt"])
        vx, vy = (dx * math.cos(a) - dy * math.sin(a)) * depth_scale, (dx * math.sin(a) + dy * math.cos(a)) * depth_scale
        polys = [txt] if txt.geom_type == "Polygon" else list(txt.geoms)
        mit = dict(quad_segs=RES, join_style="mitre", mitre_limit=4)
        out["tdepth"] = unary_union([sweep(p.buffer(o / 2, **mit), vx, vy) for p in polys])
        out["text"] = txt.buffer(-o / 2, **mit)
    return out

def layers(L, ink="#0B0B0F", face="#FFFFFF", text="#0B0B0F"):
    lay = [(L["ink"], ink), (L["face"], face)]
    if L.get("tdepth") is not None: lay += [(L["tdepth"], ink), (L["text"], face)]
    else: lay.append((L["text"], text))
    return lay

def fit_tracking(text, path, cap, width):
    """Tracking that makes `text` at `cap` exactly `width` wide (for a justified second line)."""
    w = lambda t: (lambda b: b[2] - b[0])(tline(path, text, cap, t).bounds)
    a, b = w(0.0), w(0.1)
    return 0.1 * (width - a) / (b - a)

def width_of(text, path, cap, tr): b = tline(path, text, cap, tr).bounds; return b[2] - b[0]
