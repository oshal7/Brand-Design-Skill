import sys; sys.path.insert(0,'/home/user/Brand-Design-Skill/hgw-logo/work')
from mk import *
V,L,I,Wt,CH=C['violet'],C['lime'],C['ink'],C['white'],C['char']
f=lambda n: open(f'/home/user/Brand-Design-Skill/hgw-logo/final/{n}.svg').read()
def tile(bg,svg,h=300,label='',lc='#F2F2F2',w=None,pad=60):
    return f'<div class="t" style="background:{bg};height:{h}px"><div class="m" style="padding:{pad}px">{svg}</div><div class="l" style="color:{lc}">{label}</div></div>'
def sz(svg,px): return f'<div style="width:{px*1.15:.0f}px;height:{px}px;display:inline-block;margin-right:14px">{svg}</div>'
grounds=[('Electric Violet',V,'on-violet',Wt,'lockup-on-violet'),('Lime',L,'default',I,'lockup-on-lime'),('Charcoal',CH,'on-dark',Wt,'lockup-on-dark'),('Misty White',Wt,'default',I,'lockup-default')]
cur=svg(mark(Wt,I,I))
h=f'''<!doctype html><html><head><style>
body{{margin:0;background:#fff;font-family:Helvetica,Arial,sans-serif;color:#262527;width:1920px}}
.wrap{{padding:64px 72px}} h1{{color:{V};font-size:56px;margin:0 0 8px;letter-spacing:-1.5px}} h2{{font-size:22px;margin:48px 0 16px;color:{V}}}
.sub{{font-size:20px;color:#555;margin-bottom:8px}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}} .g2{{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}}
.t{{position:relative;display:flex;align-items:center;justify-content:center}} .m{{width:100%;height:100%;box-sizing:border-box;display:flex;align-items:center;justify-content:center}}
.m svg{{max-width:100%;max-height:100%}} .l{{position:absolute;bottom:14px;left:18px;font-size:16px}}
.rules{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:28px}} .r{{background:#F2F2F2;padding:22px 24px;font-size:18px;line-height:1.45}} .r b{{display:block;font-size:20px;margin-bottom:6px}}
.n{{display:inline-block;width:30px;height:30px;border-radius:15px;background:{V};color:#fff;text-align:center;line-height:30px;font-weight:700;margin-bottom:10px}}
.small{{padding:22px 24px;display:flex;align-items:flex-end;height:110px}}
</style></head><body><div class="wrap">
<h1>Primary logo — colour system</h1>
<div class="sub">The white face and the charcoal line never change. Only the <b>depth</b> layer (the 3D extrusion) takes the brand colour — and it always contrasts with the ground.</div>
<div class="rules">
<div class="r"><div class="n">1</div><b>Face + line are fixed</b>Misty White face, Charcoal line &amp; details. No inverting, no recolouring the character of the mark.</div>
<div class="r"><div class="n">2</div><b>Depth = signature colour</b>Electric Violet by default. On an Electric Violet ground the depth switches to Lime.</div>
<div class="r"><div class="n">3</div><b>Dark ground → add the plate</b>On Charcoal or dark photos, the depth grows into a violet keyline so the charcoal line never touches a charcoal ground.</div>
</div>
<h2>Symbol on the four brand grounds</h2>
<div class="g">{''.join(tile(bg,f('hgw-symbol-'+s),360,n,lc) for n,bg,s,lc,_ in grounds)}</div>
<h2>Primary lockup</h2>
<div class="g2">{''.join(tile(bg,f('hgw-'+lk),300,n,lc,pad=70) for n,bg,s,lc,lk in grounds)}</div>
<h2>Small sizes — 96 · 48 · 32 · 16 px</h2>
<div class="g">{''.join(f'<div class="small" style="background:{bg}">'+''.join(sz(f('hgw-symbol-'+s),p) for p in (96,48,32,16))+'</div>' for n,bg,s,lc,_ in grounds)}</div>
<h2>One-colour versions (embroidery, single-ink print, watermarks)</h2>
<div class="g">{tile(Wt,f('hgw-symbol-mono-charcoal'),260,'Charcoal on light','#262527')}{tile(L,f('hgw-symbol-mono-charcoal'),260,'Charcoal on Lime','#262527')}{tile(V,f('hgw-symbol-mono-white'),260,'Misty White on Violet')}{tile(CH,f('hgw-symbol-mono-white'),260,'Misty White on Charcoal')}</div>
<h2>Why — before and after on the hard grounds</h2>
<div class="g">{tile(V,cur,300,'Before: charcoal mass sits heavy on violet')}{tile(V,f('hgw-symbol-on-violet'),300,'After: Lime depth lifts it')}{tile(CH,cur,300,'Before: outline &amp; depth disappear')}{tile(CH,f('hgw-symbol-on-dark'),300,'After: violet plate restores the edge')}</div>
</div></body></html>'''
open('/home/user/Brand-Design-Skill/hgw-logo/hgw-logo-colour-system.html','w').write(h)
