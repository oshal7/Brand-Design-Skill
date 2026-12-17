import sys; sys.path.insert(0,'.')
from kitlib import *
V,CH,MW,L=C['violet'],C['char'],C['white'],C['lime']
DEEP='#3E1DB0'
def m(ink,depth,face=MW,halo=MW,small=False):
    fk='face_s' if small else 'face'; hk='halo_s' if small else 'halo'
    s=f'<path fill="{halo}" d="{P[hk]}"/>' if halo else ''
    # depth = sil, line = body region (sil minus extrusion) — reuse body path
    return s+f'<path fill="{depth}" d="{P["sil"]}"/><path fill="{ink}" d="{P["body"]}"/><path fill="{face}" d="{P[fk]}"/>'
def lockup(inner,text):
    H=320; g,w=place_sym(inner,0,0,H); x=w+55
    a,w1=line(1,text,x,41); b,w2=line(2,text,x,41+LEAD); p=12
    return f'<svg viewBox="{-p} {-p} {x+max(w1,w2)+2*p} {H+2*p}" style="width:100%">{g}{a}{b}</svg>'
def symsvg(inner,h):
    return f'<svg viewBox="{SYM_BB[0]-10} {SYM_BB[1]-10} {SYM_BB[2]-SYM_BB[0]+20} {SYM_BB[3]-SYM_BB[1]+20}" style="height:{h}px">{inner}</svg>'
opts=[('A · Current — charcoal line &amp; depth',m(INK,INK),V),
      ('B · Your idea — line &amp; depth in Electric Violet',m(V,V),V),
      ('C · Violet line, deep-violet depth',m(V,DEEP),V),
      ('D · Deep-violet line &amp; depth (tonal)',m(DEEP,DEEP),V)]
cards=''
for n,inner,bg in opts:
    sizes=''.join(symsvg(inner,h) for h in (64,32,20))
    cards+=f'<div class="c"><div class="t">{n}</div><div class="g" style="background:{bg}"><div style="width:640px">{lockup(inner,MW)}</div><div class="s">{sizes}</div></div></div>'
# system extension: ink = ground on dark grounds
sysrow=''.join(f'<div class="g2" style="background:{bg}">{symsvg(inner,150)}<span>{lab}</span></div>' for bg,inner,lab in [(V,m(V,V),'Violet ground → violet ink'),(CH,m(CH,CH),'Charcoal ground → charcoal ink'),(L,m(INK,INK,halo=None),'Lime → charcoal (no keyline)'),(MW,m(INK,INK,halo=None),'Misty White → charcoal (no keyline)')])
h=f'''<!doctype html><html><head><style>@font-face{{font-family:HG;font-weight:700;src:url(../kit/guidelines/fonts/HostGrotesk-700.ttf)}}@font-face{{font-family:HG;font-weight:400;src:url(../kit/guidelines/fonts/HostGrotesk-400.ttf)}}
body{{margin:0;padding:50px 60px;width:1800px;font-family:HG;background:#fff;color:#262527}} h1{{color:{V};font-size:48px;margin:0 0 6px;letter-spacing:-1px}} h2{{color:{V};font-size:28px;margin:46px 0 14px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:24px}} .t{{font-weight:700;font-size:20px;margin-bottom:10px}}
.g{{height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px}} .s{{display:flex;gap:30px;align-items:flex-end}}
.row{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}} .g2{{height:280px;position:relative;display:flex;align-items:center;justify-content:center}} .g2 span{{position:absolute;left:16px;bottom:12px;font-size:15px;color:#999}}
p{{font-size:19px;opacity:.75;margin:0}}</style></head><body>
<h1>Violet instead of charcoal, on the Electric Violet ground</h1><p>Same white face and white keyline. Only the line and depth change colour. Small symbols are at 64 / 32 / 20 px.</p>
<div class="grid">{cards}</div>
<h2>If we adopt B as a rule: “on a dark ground, the ink takes the ground colour”</h2><div class="row">{sysrow}</div></body></html>'''
open('violet_ink.html','w').write(h)
