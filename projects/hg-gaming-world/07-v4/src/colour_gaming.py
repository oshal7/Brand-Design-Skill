"""Board: gaming-centric palettes on the three chosen faces, dark-first, gradient depth."""
import sys; sys.path.insert(0, '.')
from colour_type import MP, FACES, two, hgw, C2, fit
from explore import lock
from svgutil import geom_svg
from board_lib import page, FONTS
from palettes import contrast, rgb
from palettes3 import PALETTES
N = [0]
def svg_grad(lines, cap, col, grad, w):
    """col values may be 'GRAD' -> linear gradient grad=(a,b) across the shape."""
    N[0] += 1; gid = f"g{N[0]}"
    text = lock(lines=lines, cap=cap)["text"]
    f = lambda c: f"url(#{gid})" if c == "GRAD" else c
    lay = [(MP["depth"], f(col["depth"])), (MP["line"], f(col["line"])), (MP["face"], f(col["face"])), (MP["ctrl"], f(col["ctrl"])), (text, f(col["text"]))]
    s = geom_svg(lay, pad=0, w=w)
    d = f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{grad[0]}"/><stop offset="1" stop-color="{grad[1]}"/></linearGradient></defs>'
    return s.replace("<title>", d + "<title>", 1)
def dark(p): return dict(depth="GRAD", line=p["paper"], face=p["deep"], ctrl=p["paper"], text=p["paper"])
def light(p):
    if contrast(p["signature"], p["paper"]) >= 2.2: return dict(depth="GRAD", line=p["ink"], face="#FFFFFF", ctrl=p["ink"], text=p["ink"])
    return dict(depth=p["ink"], line=p["ink"], face="GRAD", ctrl=p["ink"], text=p["ink"])
def onsig(p):
    t = p["ink"] if contrast(p["ink"], p["signature"]) > contrast("#FFFFFF", p["signature"]) else "#FFFFFF"
    return dict(depth=p["ink"], line=p["ink"], face=p["paper"], ctrl=p["ink"], text=t)
def app(p):
    g = f"linear-gradient(135deg,{p['signature']},{p['grad2']})"
    bt = p["ink"] if contrast(p["ink"], p["signature"]) > 4 else "#FFFFFF"
    return f"""<div class=tile style='background:{p["ink"]};flex-direction:column;align-items:stretch;gap:10px;font-family:"Host Grotesk";border:1px solid {p["deep"]};box-shadow:inset 0 0 60px {p["signature"]}22'>
      <div style='display:flex;justify-content:space-between;align-items:center'><span style='font:500 13px "Host Grotesk";color:{p["mid"]}'>Built & tested in-store</span>
      <span style='font:600 12px "Host Grotesk";background:{p["deep"]};color:{p["support"]};border:1px solid {p["support"]}55;border-radius:99px;padding:4px 10px'>1440p · 165 fps</span></div>
      <div style='font:600 26px/1.1 "Host Grotesk";color:{p["paper"]};letter-spacing:-.01em'>HG Ranked RTX 4070</div>
      <div style='font:600 22px "Host Grotesk";background:{g};-webkit-background-clip:text;color:transparent'>₹1,24,990</div>
      <div style='display:flex;gap:8px'><div style='font:600 14px "Host Grotesk";background:{g};color:{bt};border-radius:10px;padding:11px 16px'>Build yours</div>
      <div style='font:600 14px "Host Grotesk";border:1.5px solid {p["paper"]}55;color:{p["paper"]};border-radius:10px;padding:10px 16px'>Book a repair</div></div></div>"""
def poster(p):
    g = f"linear-gradient(160deg,{p['signature']},{p['grad2']})"
    return f"""<div class=tile style='background:{p["deep"]};flex-direction:column;align-items:flex-start;justify-content:space-between;padding:22px'>
      <div style='font:600 12px "Host Grotesk";letter-spacing:.12em;color:{p["support"]}'>SAT · 7 PM · IN-STORE</div>
      <div style='font:600 40px/0.95 "Familjen Grotesk";background:{g};-webkit-background-clip:text;color:transparent;letter-spacing:-.02em'>Friday<br>Night Frags</div>
      <div style='font:500 13px "Host Grotesk";color:{p["paper"]}cc'>Free entry · prizes · at your HG World store</div></div>"""
css = """.tile{border-radius:14px;padding:24px;display:flex;align-items:center;justify-content:center;min-height:220px}
.sw{flex:1;border-radius:10px;padding:10px 12px;font:500 12px/1.4 Inter;min-height:86px;display:flex;flex-direction:column;justify-content:flex-end}
.cap{font:500 12px Inter;color:#6A6A7E;margin:8px 2px 0}"""
extra = [("Host Grotesk", f"{FONTS}/HostGrotesk.ttf", "300 800"), ("Familjen Grotesk", f"{FONTS}/FamiljenGrotesk.ttf", "400 700")]
b = "<h1>Colour, round 3: gaming-centric</h1><p class=lede>Same three faces, same mark. These palettes are dark-first, the way gaming is actually consumed (screens, store walls at night, reels), and each has an energy gradient. The gradient lives in the mark's depth, the extrusion that makes it 3D, so it glows like an RGB-lit object while the outline and face stay calm. No blue.</p>"
for p in PALETTES:
    tag = " <span style='background:#16141A;color:#fff;border-radius:99px;padding:3px 10px;font:600 12px Inter;vertical-align:middle'>recommended</span>" if p.get("rec") else ""
    sw = ""
    for k, lab in [("ink", "Carbon (ink)"), ("deep", "Deep"), ("signature", "Signature"), ("grad2", "Gradient end"), ("support", "Support"), ("paper", "Paper")]:
        c = p[k]; fg = "#fff" if contrast(c, "#ffffff") > contrast(c, "#000000") else "#111"
        sw += f"<div class=sw style='background:{c};color:{fg};{'outline:1px solid #ddd;' if k == 'paper' else ''}'><b>{lab}</b>{c}<br>RGB {rgb(c)}</div>"
    sw += f"<div class=sw style='flex:1.4;background:linear-gradient(135deg,{p['signature']},{p['grad2']});color:#111'><b>Energy gradient</b>135°, signature → end</div>"
    gl = f"filter:drop-shadow(0 0 22px {p['signature']}55)"
    t1 = f"<div><div class=tile style='background:{p['ink']}'><div style='{gl};width:100%'>{fit(svg_grad(two(FACES[0][3]), C2, dark(p), (p['signature'], p['grad2']), 360), 120)}</div></div><div class=cap>Host Grotesk · carbon, primary</div></div>"
    t2 = f"<div><div class=tile style='background:linear-gradient(135deg,{p['signature']},{p['grad2']})'>{fit(svg_grad(hgw(FACES[2][3]), 500, onsig(p), (p['signature'], p['grad2']), 320), 100)}</div><div class=cap>Familjen Grotesk · gradient ground</div></div>"
    t3 = f"<div><div class=tile style='background:{p['paper']}'>{fit(svg_grad(two(FACES[1][3]), C2, light(p), (p['signature'], p['grad2']), 360), 120)}</div><div class=cap>Hubot Sans · paper (daylight, print)</div></div>"
    t4 = f"<div>{app(p)}<div class=cap>Product card · dark UI</div></div>"
    t5 = f"<div>{poster(p)}<div class=cap>Event post · Familjen + Host</div></div>"
    cr = f"Signature on carbon {contrast(p['signature'], p['ink']):.1f}:1 · gradient end on carbon {contrast(p['grad2'], p['ink']):.1f}:1 · signature on paper {contrast(p['signature'], p['paper']):.1f}:1 (text needs 4.5:1, graphics 3:1)"
    b += f"""<h2>{p['name']}{tag}</h2><div class=card><div style='display:flex;gap:8px;margin-bottom:16px'>{sw}</div>
      <div style='display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.15fr 0.9fr;gap:12px'>{t1}{t2}{t3}{t4}{t5}</div>
      <p class=note style='margin:16px 0 4px'><b style='color:#0B0B0F'>Why:</b> {p['idea']}</p><p class=note style='margin:0 0 4px'><b style='color:#0B0B0F'>Risk:</b> {p['risk']}</p><p class=note style='margin:0'>{cr}</p></div>"""
open(sys.argv[1], "w").write(page(b, css=css, width=1900).replace("<style>", "<style>" + "".join(f"@font-face{{font-family:'{f}';src:url('{u}');font-weight:{w}}}" for f, u, w in extra), 1))
