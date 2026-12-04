import sys, math; sys.path.insert(0,'.')
from mark import *
from board_lib import page
p = P; H, W, R, o, g = p["H"], p["W"], p["R"], p["o"], p["gap"]; dx, dy = p["ext"]; GX, GY = W + g, p["stagger"]
L = dict(build(tilt=0))
ink, face = L["ink"], L["face"]
vb = (-260, -200, 2150, 1820)
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="1080" style="font-family:Inter">'
s += f'<path fill="#D9D9E2" d="{path_d(ink)}"/><path fill="#fff" d="{path_d(face)}"/>'
C1, C2, C3 = "#FF4D1F", "#2D6BFF", "#0B0B0F"
def line(x0,y0,x1,y1,c=C2,w=3,dash=""): return f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{c}" stroke-width="{w}" {"stroke-dasharray=%s" % dash if dash else ""}/>'
def circ(cx,cy,r,c=C1,w=3,dash="10 8"): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>'
def txt(x,y,t,c=C3,sz=30,anchor="start",wt=500): return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{anchor}" font-weight="{wt}">{t}</text>'
# module grid (thirds of H)
for k in range(5):
    y = k * H / 3; s += line(-120, y, GX + W + 260, y, "#9A9AB0", 1.5, "6 6")
s += txt(-130, H/6+10, "H/3", "#6A6A7E", 26, "end") + txt(-130, H/2+10, "H/3", "#6A6A7E", 26, "end") + txt(-130, 5*H/6+10, "H/3", "#6A6A7E", 26, "end")
# block boxes
s += f'<rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="{C2}" stroke-width="2.5"/><rect x="{GX}" y="{GY}" width="{W}" height="{H}" fill="none" stroke="{C2}" stroke-width="2.5"/>'
# grip circles
s += circ(R, R, R) + circ(GX + W - R, GY + H - R, R)
s += txt(R*0.25, R*0.25 - 8, "R = H/φ²", C1, 34, wt=600)
s += txt(GX + W - R + 40, GY + H - 40, "R = H/φ²", C1, 34, wt=600)
# W x W squares holding the controls
s += f'<rect x="0" y="{H-W}" width="{W}" height="{W}" fill="none" stroke="{C2}" stroke-width="2" stroke-dasharray="4 6"/>'
s += f'<rect x="{GX}" y="{GY}" width="{W}" height="{W}" fill="none" stroke="{C2}" stroke-width="2" stroke-dasharray="4 6"/>'
s += line(0, H-W, W, H, C2, 1.5, "4 6") + line(W, H-W, 0, H, C2, 1.5, "4 6") + line(GX, GY, GX+W, GY+W, C2, 1.5, "4 6") + line(GX+W, GY, GX, GY+W, C2, 1.5, "4 6")
# shoulder / smile circles
_, _, _, hd = h_parts(); _, _, _, gd = g_parts()
s += circ(*hd["cB"], p["shoulder"], C2, 2.5, "3 5") + circ(*hd["cA"], R, C1, 2, "3 6")
s += circ(gd["cU"][0] + GX, gd["cU"][1] + GY, p["shoulder"], C2, 2.5, "3 5")
# point symmetry
cx, cy = (W + GX + W) / 2 / 1, (GY + H) / 2
s += f'<circle cx="{(0 + GX + W)/2}" cy="{(0 + GY + H)/2}" r="14" fill="{C1}"/>' + txt((GX + W)/2 + 22, (GY + H)/2 - 18, "180° centre", C1, 26, wt=600)
# extrusion vector
ex, ey = W, 0
s += f'<line x1="{ex}" y1="{ey}" x2="{ex+dx}" y2="{ey+dy}" stroke="{C1}" stroke-width="5"/>' + txt(ex + dx + 14, ey + dy/2, "depth: dx = R/φ², dy = dx/φ  →  31.7°", C1, 28, wt=600)
# dimensions
s += line(0, -90, W, -90, C3, 2) + txt(W/2, -105, "W = 0.65 H", C3, 30, "middle", 600)
s += line(-200, 0, -200, H, C3, 2) + txt(-215, H/2, "H", C3, 34, "end", 700)
s += line(GX + W + 150, 0, GX + W + 150, GY, C3, 2) + txt(GX + W + 165, GY/2 + 10, "drop = H/3", C3, 30, wt=600)
s += txt(W + g/2, H + 210, "gap = H/20", C3, 28, "middle", 600) + line(W, H + 150, W + g, H + 150, C3, 3)
s += "</svg>"
rows = [("Block height", "H (1046 px)", "H = 1000", "the unit"), ("Block width", "0.651 H", "0.65 H (13/20)", "kept, 2:3 made the halves squat"),
        ("g drop", "0.335 H", "H / 3", "−0.2%"), ("Grip radius", "0.380 H", "H / φ² = 0.382 H", "+0.5%"),
        ("Depth vector", "(0.14, 0.09) H, 31.5°", "dx = R/φ², dy = dx/φ, 31.7°", "≤ 3%"), ("Tilt", "11.8°", "12°", "+0.2°"),
        ("Outline", "0.019 H", "H / 50", "+5%"), ("Gap", "0.049 H", "H / 20", "+2%"),
        ("Hook / smile shoulder", "0.176 H", "0.175 H = ring radius ≈ D-pad half-span", "one radius for all three"),
        ("Hook terminal", "≈ 32°", "31.7° (the depth axis)", ""), ("Smile terminal", "≈ 48°", "45° (the D-pad's X)", ""),
        ("Controls", "D-pad low-left, ring high-right", "centred in each block's W×W square", "g = h turned 180°"),
        ("g tail", "sticks out 2% past the stem", "flush", "the only part with no 180° partner")]
tab = "<table style='border-collapse:collapse;font:14px/1.4 Inter;width:100%'><tr style='text-align:left;color:#6A6A7E'><th style='padding:7px 10px 7px 0'>Element</th><th>Your artwork</th><th>v4 construction</th><th>Change</th></tr>" + "".join(
    f"<tr style='border-top:1px solid #E4E4EC'><td style='padding:7px 10px 7px 0;font-weight:600'>{a}</td><td>{b}</td><td>{c}</td><td style='color:#6A6A7E'>{d}</td></tr>" for a, b, c, d in rows) + "</table>"
tilt = dict(build())
tsvg = svg(list(tilt.items()), bounds(list(tilt.values()), 30), {"ink": "#0B0B0F", "face": "#fff"}).replace("<svg ", '<svg width="420" ', 1)
body = f"""<h1>HG mark v4: construction</h1><p class=lede>Rebuilt from your artwork as exact geometry. Everything comes from the block height H.
The golden ratio appears where it was already in the drawing (the grip radius and the depth); the rest is a simple modular system (thirds and twentieths).
The g block is the h block turned 180°: two halves of one controller.</p>
<div style='display:flex;gap:20px'><div class=card style='margin:0;flex:none'>{s}</div>
<div style='flex:1;display:flex;flex-direction:column;gap:14px'><div class=card style='margin:0;text-align:center'>{tsvg}<div class=note>Final: tilted 12°, one colour</div></div>
<div class=card style='margin:0'>{tab}</div></div></div>"""
open(sys.argv[1], "w").write(page(body, width=1900))
