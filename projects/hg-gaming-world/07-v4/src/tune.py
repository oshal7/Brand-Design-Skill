import sys; sys.path.insert(0,'.')
import mark
from mark import *
UP=sys.argv[1]; out=sys.argv[2]
k=1046/1020; ox,oy=428+10*k,338+10*k
html="<body style='margin:0;display:flex;flex-wrap:wrap'>"
for hr,ht in [(382,140),(440,120),(480,110),(520,100)]:
    p=dict(mark.P); p["hook_r"]=hr; p["hook_top"]=ht
    L=build(p,tilt=0); ink,face=L[0][1],L[1][1]
    vb=(-40,-40,760,560)
    s=f'<div><p>r={hr} top={ht}</p><svg viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="540"><image href="{UP}" x="{-ox/k}" y="{-oy/k}" width="{2396/k}" height="{2150/k}" opacity="0.45"/>'
    for g,c in [(ink,"#ff2a2a"),(face,"#0077ff")]: s+=f'<path fill="none" stroke="{c}" stroke-width="3" d="{path_d(g.simplify(0.2))}"/>'
    html+=s+"</svg></div>"
open(out,"w").write(html)
