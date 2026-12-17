import sys; sys.path.insert(0,'.')
from kitlib import *
V,L_,CH,MW,WH=C['violet'],C['lime'],C['char'],C['white'],'#FFFFFF'
def lk(text):
    H=320; g,w=place_sym(symbol('full'),0,0,H); x=w+55
    a,w1=line(1,text,x,41); b,w2=line(2,text,x,41+LEAD)
    return f'<svg viewBox="-8 -8 {x+max(w1,w2)+16} {H+16}" style="width:100%">{g}{a}{b}</svg>'
def card(bg,text,title,note,ratio,ok):
    col='#1a7f37' if ok else '#C8102E'
    t=f'<div class="lt">{lk(text)}</div>'
    return f'''<div class="card"><div class="h">{title}</div><div class="g" style="background:{bg}">{t}</div>
<div class="g sq" style="background:{bg}">{t}</div><div class="n"><b style="color:{col}">{ratio}</b> {note}</div></div>'''
vio=[(MW,'A · White name (current)','5.2 : 1. Readable. The name is the brightest thing on the page, so it competes with the symbol.',True,'5.2:1'),
     (INK,'B · Charcoal name (matches the symbol line)','2.8 : 1. Fails the 3 : 1 minimum for a name; muddy at small sizes.',False,'2.8:1'),
     (L_,'C · Lime name','5.0 : 1. Readable, but adds a third colour the symbol doesn’t have and makes violet and lime vibrate.',False,'5.0:1')]
light=[(MW,INK,'D · Misty White, charcoal name (current)','14.4 : 1. Clean, but purple is missing.',True,'14.4:1'),
       (MW,V,'E · Misty White, violet name','5.2 : 1. Brand colour is in the logo itself.',True,'5.2:1'),
       (WH,V,'F · White, violet name','5.8 : 1.',True,'5.8:1'),
       (L_,V,'G · Lime, violet name','5.0 : 1. Same pairing as your existing lime slides.',True,'5.0:1')]
h=f'''<!doctype html><html><head><style>@font-face{{font-family:HG;font-weight:700;src:url(../kit/guidelines/fonts/HostGrotesk-700.ttf)}}@font-face{{font-family:HG;font-weight:400;src:url(../kit/guidelines/fonts/HostGrotesk-400.ttf)}}
body{{margin:0;padding:50px 60px;width:1800px;font-family:HG;color:#262527;background:#fff}} h1{{color:{V};font-size:44px;margin:0 0 6px}} h2{{color:{V};font-size:28px;margin:40px 0 4px}} p{{margin:0;font-size:18px;opacity:.75}}
.row{{display:grid;gap:22px;margin-top:18px}} .card .h{{font-weight:700;font-size:19px;margin-bottom:8px}}
.g{{height:230px;display:flex;align-items:center;justify-content:center}} .lt{{width:78%}} .sq{{height:110px;margin-top:6px}} .sq .lt{{filter:blur(5px) grayscale(1);width:40%}}
.n{{font-size:15px;margin-top:8px;line-height:1.4;opacity:.85}}</style></head><body>
<h1>The purple problem: what colour should the name be?</h1><p>Top: the lockup. Below it: the same lockup blurred and in greyscale (a squint test), which shows what really dominates.</p>
<h2>On Electric Violet</h2><div class="row" style="grid-template-columns:repeat(3,1fr)">{''.join(card(V,t,a,b,r,o) for t,a,b,o,r in vio)}</div>
<h2>Your idea: bring purple into the light grounds</h2><div class="row" style="grid-template-columns:repeat(4,1fr)">{''.join(card(bg,t,a,b,r,o) for bg,t,a,b,o,r in light)}</div>
</body></html>'''
open('purple.html','w').write(h)
