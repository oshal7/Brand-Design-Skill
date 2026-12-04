import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from mark import path_d, build, bounds
from shapely.ops import unary_union
from shapely import affinity
def geom_svg(layers, pad=0, h=None, w=None, bg=None, vb=None):
    """layers: [(geom, fill)]"""
    if vb is None:
        b = unary_union([g for g, _ in layers]).bounds; vb = (b[0]-pad, b[1]-pad, b[2]-b[0]+2*pad, b[3]-b[1]+2*pad)
    size = f' height="{h}"' if h else (f' width="{w}"' if w else "")
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.1f} {vb[1]:.1f} {vb[2]:.1f} {vb[3]:.1f}"{size}>'
    s += "<title>HG Gaming World</title>"
    if bg: s += f'<rect x="{vb[0]:.1f}" y="{vb[1]:.1f}" width="{vb[2]:.1f}" height="{vb[3]:.1f}" fill="{bg}"/>'
    for g, f in layers: s += f'<path fill="{f}" fill-rule="evenodd" d="{path_d(g.simplify(0.05))}"/>'
    return s + "</svg>"
