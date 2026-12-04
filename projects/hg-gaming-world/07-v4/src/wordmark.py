"""HGW wordmark: Hubot Sans at a bespoke weight (560), outlined, with one custom detail taken from
the mark: grip corners. The first letter's top-left and the last letter's bottom-right outer corners
take a quarter-round, the same two corners the mark rounds (h top-left, g bottom-right)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../src"))
from typo import glyph_shapes
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union
from shapely import affinity
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../font/HGWSans-Wordmark.ttf")
STEM = 0.170          # Hubot 560 stem / cap height (measured)

def grip(g, corner, r):
    """Round one outer corner of glyph g with radius r. corner: 'tl' or 'br' (y down)."""
    x0, y0, x1, y1 = g.bounds
    if corner == "tl":
        sq, c = box(x0 - 1, y0 - 1, x0 + r, y0 + r), (x0 + r, y0 + r)
    else:
        sq, c = box(x1 - r, y1 - r, x1 + 1, y1 + 1), (x1 - r, y1 - r)
    cut = sq.difference(Point(c).buffer(r, quad_segs=64))
    return g.difference(cut)

def setline(text, cap, tracking=-0.012, font=FONT):
    gl, _ = glyph_shapes(font, text, cap, tracking=tracking)
    return [(ch, g) for ch, g, _ in gl if g is not None and not g.is_empty]

def word(lines, cap, leading=1.42, tracking=-0.012, grip_r=1.0, font=FONT, align="left"):
    """lines: list of strings. leading = baseline-to-baseline / cap. grip_r: radius in stems (0 = off).
    Returns geometry (y down), baseline of line 1 at y=0, cap top at y=-cap."""
    rows = []
    for i, t in enumerate(lines):
        gl = setline(t, cap, tracking, font)
        rows.append([(ch, affinity.translate(g, 0, i * leading * cap)) for ch, g in gl])
    if align == "center":
        wmax = max(unary_union([g for _, g in r]).bounds[2] for r in rows)
        rows = [[(ch, affinity.translate(g, (wmax - unary_union([q for _, q in r]).bounds[2]) / 2, 0)) for ch, g in r] for r in rows]
    if grip_r:
        r = grip_r * cap if grip_r > 0.2 else grip_r * STEM * cap   # >0.2: fraction of cap height
        ch, g = rows[0][0]; rows[0][0] = (ch, grip(g, "tl", r))
        ch, g = rows[-1][-1]; rows[-1][-1] = (ch, grip(g, "br", r))
    return unary_union([g for row in rows for _, g in row])
