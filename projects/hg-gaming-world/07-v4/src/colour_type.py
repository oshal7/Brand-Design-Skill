"""Board: the three chosen faces, then six palettes applied to real lockups and a small application."""
import sys; sys.path.insert(0, '.')
from shapely.ops import unary_union
from shapely import affinity
from mark import h_parts, g_parts, P, RES
from explore import inst, lock
from svgutil import geom_svg
from board_lib import page, FONTS
from palettes import contrast, rgb, lum
from palettes2 import PALETTES
T = -0.012; C2 = 1000 / 2.42
FACES = [  # (label, css family, css weight, font path)
 ("Host Grotesk 560", "Host Grotesk", 560, inst("HostGrotesk", wght=560)),
 ("Hubot Sans 560", "Hubot Sans", 560, inst("HubotSans", wght=560, wdth=100)),
 ("Familjen Grotesk 600", "Familjen Grotesk", 600, inst("FamiljenGrotesk", wght=600)),
]
def mark_parts(tilt=None):
    tilt = P["tilt"] if tilt is None else tilt
    _, hf, hc, _ = h_parts(P); _, gf, gc, _ = g_parts(P)
    off = (P["W"] + P["gap"], P["stagger"]); gf, gc = (affinity.translate(x, *off) for x in (gf, gc))
    o, (dx, dy) = P["o"], P["ext"]; mit = dict(quad_segs=RES, join_style="mitre", mitre_limit=4)
    from mark import sweep
    outer = unary_union([f.buffer(o / 2, **mit) for f in (hf, gf)])
    inner = unary_union([f.buffer(-o / 2, **mit) for f in (hf, gf)])
    depth = unary_union([sweep(f.buffer(o / 2, **mit), dx, dy) for f in (hf, gf)])
    ctrl = unary_union([hc, gc])
    R = lambda g: affinity.rotate(g, -tilt, origin=(0, 0))
    return dict(depth=R(depth), line=R(outer.difference(inner)), face=R(inner.difference(ctrl)), ctrl=R(ctrl.intersection(inner)))
MP = mark_parts()
def lockup_svg(lines, cap, col, h=None, w=None):
    text = lock(lines=lines, cap=cap)["text"]
    lay = [(MP["depth"], col["depth"]), (MP["line"], col["line"]), (MP["face"], col["face"]), (MP["ctrl"], col["ctrl"]), (text, col["text"])]
    return geom_svg(lay, pad=0, h=h, w=w)
def two(path): return [("Happy", path, T), ("Gaming World", path, T)]
def hgw(path): return [("HG World", path, T)]
BLACK = dict(depth="#0B0B0F", line="#0B0B0F", face="#FFFFFF", ctrl="#0B0B0F", text="#0B0B0F")
def light(p):
    if contrast(p["signature"], p["paper"]) >= 2.2:
        return dict(depth=p["signature"], line=p["ink"], face="#FFFFFF", ctrl=p["ink"], text=p["ink"])
    return dict(depth=p["ink"], line=p["ink"], face=p["signature"], ctrl=p["ink"], text=p["ink"])
def dark(p, bg=None):
    return dict(depth=p["on_dark"], line=p["paper"], face=bg or p["deep"], ctrl=p["paper"], text=p["paper"])
def onsig(p):
    if lum(p["signature"]) < 0.12:   # dark signature: treat like a dark ground
        return dict(depth=p["support"], line=p["paper"], face=p["signature"], ctrl=p["paper"], text=p["paper"])
    t = p["ink"] if contrast(p["ink"], p["signature"]) > contrast(p["paper"], p["signature"]) else p["paper"]
    return dict(depth=p["ink"], line=p["ink"], face=p["paper"], ctrl=p["ink"], text=t)
fit = lambda s, h: s.replace('<svg ', f'<svg style="max-height:{h}px;max-width:100%" ', 1)

def app(p, fam, wt):
    btn = p["signature"] if contrast(p["signature"], p["paper"]) >= 3 else p["ink"]
    btxt = p["paper"] if contrast(p["paper"], btn) > contrast(p["ink"], btn) else p["ink"]
    tag = p["support"]
    return f"""<div class=tile style='background:{p["paper"]};flex-direction:column;align-items:stretch;gap:10px;font-family:"{fam}"'>
      <div style='display:flex;justify-content:space-between;align-items:center'><span style='font:500 13px "{fam}";color:{p["mid"]}'>Certified pre-owned</span>
      <span style='font:600 12px "{fam}";background:{tag};color:{p["ink"]};border-radius:99px;padding:4px 10px'>12-month warranty</span></div>
      <div style='font:{wt} 26px/1.1 "{fam}";color:{p["ink"]};letter-spacing:-.01em'>PS5 Slim, 1 TB</div>
      <div style='font:{wt} 22px "{fam}";color:{p["ink"]}'>₹38,490 <span style='font:400 14px "{fam}";color:{p["mid"]};text-decoration:line-through'>₹44,990</span></div>
      <div style='display:flex;gap:8px'><div style='font:600 14px "{fam}";background:{btn};color:{btxt};border-radius:10px;padding:11px 16px'>Add to cart</div>
      <div style='font:600 14px "{fam}";border:1.5px solid {p["ink"]};color:{p["ink"]};border-radius:10px;padding:10px 16px'>Book a repair</div></div></div>"""

css = """.tile{border-radius:14px;padding:26px;display:flex;align-items:center;justify-content:center;min-height:210px}
.sw{flex:1;border-radius:10px;padding:10px 12px;font:500 12px/1.4 Inter;min-height:86px;display:flex;flex-direction:column;justify-content:flex-end}
.cap{font:500 12px Inter;color:#6A6A7E;margin:8px 2px 0}"""
extra = [("Host Grotesk", f"{FONTS}/HostGrotesk.ttf", "300 800"), ("Familjen Grotesk", f"{FONTS}/FamiljenGrotesk.ttf", "400 700")]

b = "<h1>Colour, applied to the three chosen faces</h1><p class=lede>Faces carried forward: Host Grotesk 560, Hubot Sans 560 (normal width) and Familjen Grotesk 600. Each palette is shown with all three: Host Grotesk on paper, Hubot Sans on ink, Familjen Grotesk HG World on the signature colour, and a small product card. The mark is never recoloured beyond its own parts: depth, outline + controls, face.</p>"
b += "<h2>The three faces</h2><div style='display:grid;grid-template-columns:repeat(3,1fr);gap:12px'>"
for lab, fam, wt, path in FACES:
    b += f"<div class=card style='margin:0'><div class=lab style='margin-bottom:16px'>{lab}</div><div style='height:150px;display:flex;align-items:center'>{fit(lockup_svg(two(path), C2, BLACK, w=460), 150)}</div><div style='height:90px;display:flex;align-items:center;margin-top:10px'>{fit(lockup_svg(hgw(path), 500, BLACK, w=330), 80)}</div></div>"
b += "</div>"
for p in PALETTES:
    tag = " <span style='background:#16141A;color:#fff;border-radius:99px;padding:3px 10px;font:600 12px Inter;vertical-align:middle'>recommended</span>" if p.get("rec") else ""
    sw = ""
    for k, labk in [("ink", "Ink"), ("paper", "Paper"), ("signature", "Signature"), ("support", "Support"), ("deep", "Deep"), ("mid", "Mid")]:
        c = p[k]; fg = "#fff" if contrast(c, "#ffffff") > contrast(c, "#000000") else "#111"
        sw += f"<div class=sw style='background:{c};color:{fg};{'outline:1px solid #ddd;' if k=='paper' else ''}'><b>{labk}</b>{c}<br>RGB {rgb(c)}</div>"
    t1 = f"<div><div class=tile style='background:{p['paper']}'>{fit(lockup_svg(two(FACES[0][3]), C2, light(p), w=360), 120)}</div><div class=cap>Host Grotesk · paper</div></div>"
    t2 = f"<div><div class=tile style='background:{p['ink']}'>{fit(lockup_svg(two(FACES[1][3]), C2, dark(p), w=360), 120)}</div><div class=cap>Hubot Sans · ink</div></div>"
    t3 = f"<div><div class=tile style='background:{p['signature']}'>{fit(lockup_svg(hgw(FACES[2][3]), 500, onsig(p), w=330), 100)}</div><div class=cap>Familjen Grotesk · signature</div></div>"
    t4 = f"<div>{app(p, 'Host Grotesk', 560)}<div class=cap>Product card · Host Grotesk</div></div>"
    cr = f"Signature on paper {contrast(p['signature'], p['paper']):.1f}:1 · brand colour on ink {contrast(p['on_dark'], p['ink']):.1f}:1 · ink on paper {contrast(p['ink'], p['paper']):.1f}:1 (text needs 4.5:1)"
    b += f"""<h2>{p['name']}{tag}</h2><div class=card><div style='display:flex;gap:8px;margin-bottom:16px'>{sw}</div>
      <div style='display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px'>{t1}{t2}{t3}{t4}</div>
      <p class=note style='margin:16px 0 4px'><b style='color:#0B0B0F'>Why:</b> {p['idea']}</p><p class=note style='margin:0 0 4px'><b style='color:#0B0B0F'>Risk:</b> {p['risk']}</p><p class=note style='margin:0'>{cr}</p></div>"""
open(sys.argv[1], "w").write(page(b, css=css, width=1800).replace("<style>", "<style>" + "".join(f"@font-face{{font-family:'{f}';src:url('{u}');font-weight:{w}}}" for f, u, w in extra), 1))
