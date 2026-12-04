import sys; sys.path.insert(0,'.')
from mark import *
UP = sys.argv[1]; out = sys.argv[2]
k = 1046/1020; ox, oy = 428 + 10*k, 338 + 10*k
L = build(tilt=0)
ink = L[0][1]; face = L[1][1]
vb = bounds([ink], 60)
s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="1100">'
s += f'<image href="{UP}" x="{-ox/k}" y="{-oy/k}" width="{2396/k}" height="{2150/k}" opacity="0.45"/>'
for g, c in [(ink, "#ff2a2a"), (face, "#0077ff")]:
    s += f'<path fill="none" stroke="{c}" stroke-width="3" d="{path_d(g.simplify(0.2))}"/>'
open(out, "w").write(s + "</svg>")
