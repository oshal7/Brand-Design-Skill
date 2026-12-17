import sys; sys.path.insert(0,'.')
from kitlib import *
V,LM,CH,MW,WH=C['violet'],C['lime'],C['char'],C['white'],'#FFFFFF'
DEEP='#3E1DB0'
def m(ink,depth,halo=None,face=MW):
    s=f'<path fill="{halo}" d="{P["halo"]}"/>' if halo else ''
    return s+f'<path fill="{depth}" d="{P["sil"]}"/><path fill="{ink}" d="{P["body"]}"/><path fill="{face}" d="{P["face"]}"/>'
def lk(inner,text):
    H=320; g,w=place_sym(inner,0,0,H); x=w+55
    a,w1=line(1,text,x,41); b,w2=line(2,text,x,41+LEAD)
    return f'<svg viewBox="-12 -12 {x+max(w1,w2)+24} {H+24}" style="width:100%">{g}{a}{b}</svg>'
def sm(inner):
    return f'<svg viewBox="{SYM_BB[0]-10} {SYM_BB[1]-10} {SYM_BB[2]-SYM_BB[0]+20} {SYM_BB[3]-SYM_BB[1]+20}" style="height:28px">{inner}</svg>'
G=[V,LM,CH,MW,WH]; GN=['Electric Violet','Lime','Charcoal','Misty White','White']
def name(bg): return MW if bg in (V,CH) else V
rows=[
 ('Current','Charcoal symbol',
   lambda bg:(m(INK,INK,MW if bg==CH else None), MW if bg in (V,CH) else V)),
 ('1 · All purple','Violet line &amp; depth. On violet a white keyline holds the shape.',
   lambda bg:(m(V,V,MW if bg in (V,CH) else None), name(bg))),
 ('2 · All purple, tonal','Violet line, deep-violet depth (#3E1DB0) for 3D.',
   lambda bg:(m(V,DEEP,MW if bg in (V,CH) else None), name(bg))),
 ('3 · Purple + black + green','Charcoal line, violet depth. On violet the depth turns lime.',
   lambda bg:(m(INK,LM if bg==V else V,MW if bg==CH else None), name(bg))),
 ('4 · Violet line, charcoal depth','Purple outline, charcoal 3D. On violet the line goes white-keyed.',
   lambda bg:(m(V,INK,MW if bg in (V,CH) else None), name(bg))),
]
h=f'''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:HG;font-weight:700;src:url(../kit/guidelines/fonts/HostGrotesk-700.ttf)}}@font-face{{font-family:HG;font-weight:400;src:url(../kit/guidelines/fonts/HostGrotesk-400.ttf)}}
body{{margin:0;padding:46px 56px;width:1808px;font-family:HG;color:#262527;background:#fff}} h1{{color:{V};font-size:44px;margin:0 0 6px}} p{{margin:0;font-size:18px;opacity:.75}}
.m{{display:grid;grid-template-columns:230px repeat(5,1fr);gap:10px;margin-top:26px}} .gh{{font-size:16px;font-weight:700;align-self:end}}
.rl b{{display:block;font-size:19px}} .rl span{{font-size:14px;opacity:.7;line-height:1.35;display:block;margin-top:4px}} .rl{{align-self:center;padding-right:10px}}
.c{{height:190px;position:relative;display:flex;align-items:center;justify-content:center}} .c .lk{{width:82%}} .c .s{{position:absolute;right:10px;bottom:8px}} .wb{{box-shadow:inset 0 0 0 1px #e3e3e3}}</style></head><body>
<h1>Putting purple into the symbol</h1><p>The white face stays in every version. Only the line, the depth and the keyline change. Bottom-right of each tile: the symbol at 28 px.</p>
<div class="m"><div></div>{''.join(f'<div class="gh">{n}</div>' for n in GN)}'''
for t,d,fn in rows:
    h+=f'<div class="rl"><b>{t}</b><span>{d}</span></div>'
    for bg in G:
        inner,tc=fn(bg)
        h+=f'<div class="c{" wb" if bg==WH else ""}" style="background:{bg}"><div class="lk">{lk(inner,tc)}</div><div class="s">{sm(inner)}</div></div>'
h+='</div><h1 style="margin-top:50px;font-size:34px">Up close: the three strongest, on light and on violet</h1><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:18px">'
for t,d,fn in [rows[1],rows[2],rows[3]]:
    h+=f'<div><div style="font-weight:700;font-size:19px;margin-bottom:8px">{t}</div>'
    for bg in (MW,V):
        inner,tc=fn(bg); h+=f'<div class="c" style="background:{bg};height:300px;margin-bottom:10px"><div class="lk">{lk(inner,tc)}</div></div>'
    h+='</div>'
h+='</div></body></html>'
open('purple2.html','w').write(h)
