import sys; sys.path.insert(0,'.')
from kitlib import *
V,L,CH,MW,WH=C['violet'],C['lime'],C['char'],C['white'],'#FFFFFF'
S='../svg/'
def img(f,h=None,w=None,extra=''):
    st=(f'height:{h}px;' if h else '')+(f'width:{w}px;' if w else '')
    return f'<img src="{S}{f}" style="{st}{extra}">'
def lock(v,kind='horizontal'): return f'hgw-{kind}-{v}.svg'
def var_for(bg): return {V:'on-violet',CH:'on-charcoal'}.get(bg,'fullcolour')
def fg(bg): return MW if bg in (V,CH) else CH
def sub(bg): return 'rgba(242,242,242,.7)' if bg in (V,CH) else 'rgba(38,37,39,.6)'
GN={V:'Electric Violet',L:'Lime',CH:'Charcoal',MW:'Misty White',WH:'White'}
slides=[]
def slide(title,body,bg=WH,n=None,kicker=None):
    t=f'<h1 style="color:{V if bg in (WH,MW) else fg(bg)}">{title}</h1>' if title else ''
    k=f'<div class="kick" style="color:{sub(bg)}">{kicker}</div>' if kicker else ''
    slides.append(f'<section class="slide" style="background:{bg};color:{fg(bg)}">{k}{t}{body}<div class="foot" style="color:{sub(bg)}">Happy Gaming World · Primary Logo System · {len(slides)+1:02d}</div></section>')
def tile(bg,content,w,h,label=None,pad=0):
    lab=f'<span class="lab" style="color:{sub(bg)}">{label}</span>' if label else ''
    return f'<div class="tile" style="background:{bg};width:{w}px;height:{h}px;padding:{pad}px">{content}{lab}</div>'
def cap(t,bg=WH): return f'<p class="cap" style="color:{sub(bg)}">{t}</p>'

# 1 cover
slides.append(f'''<section class="slide" style="background:{V}"><div class="center">{img(lock('on-violet'),h=330)}</div>
<div class="covert">Primary Logo System<br><span>Version 1.0 · Logo, colour, lockups, sizes, usage</span></div></section>''')
# 2 primary logo + anatomy
slides.append(f'''<section class="slide" style="background:{MW}"><h1>The primary logo</h1>
<div style="display:flex;gap:80px;align-items:center;margin-top:90px">
<div style="flex:1;display:flex;justify-content:center">{img(lock('fullcolour'),h=300)}</div>
<div style="width:600px;flex:none" class="anat">
<div><i style="background:{MW};border:2px solid #212121"></i><b>Face — Misty White</b>The white inside the controllers is the character of the mark. It never changes colour.</div>
<div><i style="background:#212121"></i><b>Line &amp; depth — Charcoal</b>Outline, controls and the 3D extrusion stay Charcoal on every ground.</div>
<div><i style="background:{V};outline:4px solid {MW};outline-offset:-10px"></i><b>Sticker keyline — Misty White</b>Added only on Charcoal and dark imagery, so the Charcoal edge never sinks into the background. On Electric Violet, Lime and light grounds there is no keyline.</div>
<div><i style="background:none;border:2px dashed #999"></i><b>Wordmark</b>Electric Violet on light grounds and Lime; Misty White on Electric Violet and Charcoal. Purple is always present, either in the name or in the ground.</div>
</div></div><div class="foot">Happy Gaming World · Primary Logo System · 02</div></section>''')
# 3 every ground
t=lambda bg,w,h,hh: tile(bg,img(lock(var_for(bg)),h=hh),w,h,GN[bg])
slides.append(f'''<section class="slide" style="background:{WH}"><h1>One logo, every brand ground</h1>
<p class="lead">The symbol never changes colour. The name is Electric Violet on light grounds and Misty White on Electric Violet and Charcoal, so purple is always in the logo or behind it. A white keyline appears only on Charcoal.</p>
<div style="display:grid;grid-template-columns:900px 420px 420px;grid-template-rows:330px 330px;gap:24px;margin-top:36px">
<div style="grid-row:span 2">{t(V,900,684,230)}</div>{t(L,420,330,110)}{t(CH,420,330,110)}{t(MW,420,330,110)}{t(WH,420,330,110).replace('class="tile"','class="tile" style="outline:1px solid #ddd;outline-offset:-1px" ').replace('" style="background','; background',1) if False else tile(WH,img(lock('fullcolour'),h=110),420,330,'White').replace('class="tile"','class="tile wb"')}</div>
<div class="foot">Happy Gaming World · Primary Logo System · 03</div></section>''')
# 4 lockup family
fam=[('horizontal','Horizontal — primary','Default for headers, decks, packaging, anything wider than tall.',200),
     ('hgw','HGW','Short form for tight or informal spaces: social handles, merch, stream overlays, community.',150),
     ('oneline','One-line','Narrow horizontal bands: nav bars, stream overlays, footers, event strips.',100),
     ('symbol','Symbol','When the name is already present or space is tiny: app icon, avatar, favicon.',200),
     ('wordmark-mono-charcoal','Wordmark','Rare: legal lines, co-branding where the symbol already appears.',120)]
cells=''
for k,n,d,h in fam:
    f=lock('fullcolour',k) if k!='wordmark-mono-charcoal' else 'hgw-wordmark-mono-charcoal.svg'
    cells+=f'<div class="fam"><div class="famimg">{img(f,h=h,extra="max-width:100%")}</div><b>{n}</b><span>{d}</span></div>'
cells+='<div class="fam" style="background:#683AFC;color:#F2F2F2;justify-content:center"><b style="font-size:30px">Which one?</b><span style="opacity:.85;font-size:19px;line-height:1.5;margin-top:12px">Start with Horizontal. Use One-line in thin horizontal bands, HGW where the full name is already known or space is tight, and the Symbol when the name is nearby or the space is under 48 px.</span></div>'
slides.append(f'<section class="slide" style="background:{MW}"><h1>Lockup family</h1><div class="famgrid">{cells}</div><div class="foot">Happy Gaming World · Primary Logo System · 04</div></section>')
# HGW
hg=[(V,'on-violet'),(L,'fullcolour'),(CH,'on-charcoal'),(MW,'fullcolour')]
slides.append(f'''<section class="slide" style="background:{WH}"><h1>HGW — the short form</h1><p class="lead">The H, G and W are lifted from the wordmark itself (Host Grotesk Bold, custom-spaced), so the short form feels like the same voice. Use it once people already know the full name. Lead with the horizontal logo.</p>
<div style="display:grid;grid-template-columns:1.3fr 1fr;gap:24px;margin-top:36px">
<div class="tile" style="background:{V};height:420px">{img(lock('on-violet','hgw'),h=200)}</div>
<div style="display:grid;grid-template-rows:1fr 1fr;gap:24px"><div class="tile wb" style="background:{WH};height:198px">{img('hgw-hgw-letters-mono-charcoal.svg',h=100)}<span class="lab" style="color:rgba(38,37,39,.6)">Letters only — for text-only uses like stickers or handles</span></div><div class="tile" style="background:{L};height:198px">{img('hgw-hgw-letters-mono-violet.svg',h=100)}<span class="lab" style="color:rgba(38,37,39,.6)">Letters in Electric Violet</span></div></div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:24px">{''.join(tile(bg,img(lock(v,'hgw'),h=90),420,240,GN[bg]) for bg,v in hg)}</div>
<div class="foot">x</div></section>''')
# 5 colour matrix
grounds=[V,L,CH,MW,WH]
rows=[('Horizontal','horizontal',78),('One-line','oneline',46),('HGW','hgw',70),('Symbol','symbol',120)]
m='<div class="matrix"><div></div>'+''.join(f'<div class="mh">{GN[g]}</div>' for g in grounds)
for n,k,h in rows:
    m+=f'<div class="mr">{n}</div>'+''.join(f'<div class="mc{" wb" if g==WH else ""}" style="background:{g}">{img(lock(var_for(g),k),h=h,extra="max-width:88%")}</div>' for g in grounds)
m+='</div>'
slides.append(f'<section class="slide" style="background:{WH}"><h1>Colour system — every lockup, every ground</h1>{m}<div class="foot">Happy Gaming World · Primary Logo System · 05</div></section>')
# 6 sizes
def ladder(bg,k,widths,unit='w'):
    v=var_for(bg); items=''
    for w in widths:
        f=lock(v,k)
        if k=='symbol' and w<=32: f=f'hgw-symbol-small-{"fullcolour" if v=="on-violet" else v}.svg'
        st=f'width:{w}px' if unit=='w' else f'height:{w}px'
        items+=f'<div class="lad"><img src="{S}{f}" style="{st}"><span style="color:{sub(bg)}">{w}px{" · small cut" if k=="symbol" and w<=32 else ""}</span></div>'
    return f'<div class="ladder" style="background:{bg}">{items}</div>'
slides.append(f'''<section class="slide" style="background:{WH}"><h1>Sizes — horizontal &amp; one-line</h1><p class="lead">Shown at actual screen pixels (width). Below the minimum, switch to the symbol.</p>
{ladder(V,'horizontal',[560,360,240,160,140])}{ladder(MW,'horizontal',[560,360,240,160,140])}
{ladder(CH,'oneline',[600,400,260,200])}
<div class="foot">Happy Gaming World · Primary Logo System · 06</div></section>''')
slides.append(f'''<section class="slide" style="background:{WH}"><h1>Sizes — HGW &amp; symbol</h1><p class="lead">HGW shown by width; symbol by height. At 32 px and below use the small-size cut.</p>
{ladder(L,'hgw',[420,280,180,120,90])}
{ladder(V,'symbol',[120,80,64,48,32,24,16],'h')}{ladder(MW,'symbol',[120,80,64,48,32,24,16],'h')}
<div class="foot">Happy Gaming World · Primary Logo System · 07</div></section>''')
# 8 clear space + min size
# horizontal lockup viewBox: compute from file
import re
def vb(f): return list(map(float,re.search(r'viewBox="([^"]+)"',open('/home/user/Brand-Design-Skill/hgw-logo/kit/svg/'+f).read()).group(1).split()))
x,y,w,h=vb('hgw-horizontal-on-violet.svg'); H=300; s=H/h; X=82*s
cs=f'''<div style="position:relative;width:{w*s+2*X}px;height:{H+2*X}px;background:{V}">
<div style="position:absolute;inset:0;border:2px dashed rgba(242,242,242,.6)"></div>
<div style="position:absolute;left:{X}px;top:{X}px;width:{w*s}px;height:{H}px;outline:1px solid rgba(202,255,97,.9)">{img('hgw-horizontal-on-violet.svg',h=H)}</div>
{''.join(f'<div class="xbox" style="{p}">X</div>' for p in [f'left:0;top:{X+H/2-X/2}px;width:{X}px;height:{X}px',f'right:0;top:{X+H/2-X/2}px;width:{X}px;height:{X}px',f'left:{X+w*s/2-X/2}px;top:0;width:{X}px;height:{X}px',f'left:{X+w*s/2-X/2}px;bottom:0;width:{X}px;height:{X}px'])}
</div>'''
slides.append(f'''<section class="slide" style="background:{WH}"><h1>Clear space &amp; minimum size</h1>
<div style="display:flex;gap:70px;margin-top:50px;align-items:flex-start">
<div>{cs}{cap('X = cap height of the “H” in Happy. Keep at least 1X clear on every side, measured from the keyline when it is present.')}</div>
<table class="spec"><tr><th>Lockup</th><th>Digital min.</th><th>Print min.</th></tr>
<tr><td>Horizontal</td><td>140 px wide</td><td>30 mm wide</td></tr>
<tr><td>One-line</td><td>200 px wide</td><td>40 mm wide</td></tr>
<tr><td>HGW</td><td>90 px wide</td><td>18 mm wide</td></tr>
<tr><td>Symbol (master)</td><td>48 px high</td><td>10 mm high</td></tr>
<tr><td>Symbol (small cut)</td><td>16–32 px high</td><td>5–10 mm high</td></tr>
<tr><td>Wordmark only</td><td>100 px wide</td><td>20 mm wide</td></tr></table></div>
<div class="foot">Happy Gaming World · Primary Logo System · 08</div></section>''')
# 9 small cut
def px(f,bg,s): return f'<div class="pxw" style="background:{bg}"><img class="pix" src="../png/{f}" style="height:{s}px"></div>'
slides.append(f'''<section class="slide" style="background:{MW}"><h1>Small-size cut</h1><p class="lead">Below 32 px the master’s button dots and thin lines close up. The small cut thickens the outline, merges the four buttons into one solid button and keeps the 6 / 9 hooks that carry the idea.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:40px">
<div><b class="sh">Master</b><div class="row">{img('hgw-symbol-fullcolour.svg',h=200)}{img('hgw-symbol-fullcolour.svg',h=32)}{img('hgw-symbol-fullcolour.svg',h=24)}{img('hgw-symbol-fullcolour.svg',h=16)}</div>
<div class="row" style="background:{V}">{img('hgw-symbol-on-violet.svg',h=200)}{img('hgw-symbol-on-violet.svg',h=32)}{img('hgw-symbol-on-violet.svg',h=24)}{img('hgw-symbol-on-violet.svg',h=16)}</div></div>
<div><b class="sh">Small cut — use at 32 px and below</b><div class="row">{img('hgw-symbol-small-fullcolour.svg',h=200)}{img('hgw-symbol-small-fullcolour.svg',h=32)}{img('hgw-symbol-small-fullcolour.svg',h=24)}{img('hgw-symbol-small-fullcolour.svg',h=16)}</div>
<div class="row" style="background:{V}">{img('hgw-symbol-small-fullcolour.svg',h=200)}{img('hgw-symbol-small-fullcolour.svg',h=32)}{img('hgw-symbol-small-fullcolour.svg',h=24)}{img('hgw-symbol-small-fullcolour.svg',h=16)}</div></div></div>
<div class="foot">Happy Gaming World · Primary Logo System · 09</div></section>''')
# 10 one-colour
oc=[(MW,'mono-charcoal','Charcoal on light'),(L,'mono-charcoal','Charcoal on Lime'),(WH,'mono-violet','Violet on white'),(V,'mono-white','Misty White on Violet'),(CH,'mono-white','Misty White on Charcoal')]
slides.append(f'''<section class="slide" style="background:{WH}"><h1>One-colour versions</h1><p class="lead">Only for production limits: single-ink printing, embroidery, engraving, watermarks, partner lists. On screen, always use the full-colour logo.</p>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px;margin-top:40px">{''.join(tile(bg,img(lock(v,'hgw'),h=120),336,330,n).replace('class="tile"','class="tile wb"' if bg==WH else 'class="tile"') for bg,v,n in oc)}</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px;margin-top:20px">{''.join(tile(bg,img(lock(v,'horizontal'),h=70),336,180).replace('class="tile"','class="tile wb"' if bg==WH else 'class="tile"') for bg,v,n in oc)}</div>
<div class="foot">Happy Gaming World · Primary Logo System · 10</div></section>''')
# 12 palette
pal=[(V,'Electric Violet','#683AFC','104 58 252','72 75 0 0','2725 C (nearest; use 2726 C for richer print)','60%','Main ground (white name), and the colour of the name on light grounds.'),
     (L,'Lime','#CAFF61','202 255 97','22 0 75 0','2292 C / 374 C (nearest)','20%','Accent ground, highlights, calls to action.'),
     (CH,'Charcoal','#262527','38 37 39','0 0 0 90 (rich black: 70 60 55 85)','Neutral Black C','10%','Logo line &amp; depth (#212121), dark ground.'),
     (MW,'Misty White','#F2F2F2','242 242 242','0 0 0 5','Paper white / Cool Gray 1 C at 40%','10%','Logo face, keyline, light ground.')]
sw=''.join(f'<div class="sw"><div style="background:{c};height:300px;display:flex;align-items:flex-start;padding:24px;box-sizing:border-box;font-size:56px;font-weight:800;color:{fg(c) if c!=L else V}">{pct}</div><b>{n}</b><table><tr><td>HEX</td><td>{hx}</td></tr><tr><td>RGB</td><td>{rgb}</td></tr><tr><td>CMYK</td><td>{cmyk}</td></tr><tr><td>Pantone</td><td>{pms}</td></tr></table><span>{use}</span></div>' for c,n,hx,rgb,cmyk,pms,pct,use in pal)
slides.append(f'<section class="slide" style="background:{WH}"><h1>Colour palette</h1><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:40px">{sw}</div>{cap("CMYK and Pantone values are starting points. Electric Violet and Lime sit outside the CMYK gamut: approve a physical proof before any print run.")}<div class="foot">Happy Gaming World · Primary Logo System · 12</div></section>')
# 13 typography
slides.append(f'''<section class="slide" style="background:{MW}"><h1>Typography</h1>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:80px;margin-top:40px">
<div><div style="font-size:150px;font-weight:800;line-height:1;letter-spacing:-4px">Aa</div><div style="font-size:44px;font-weight:700;margin-top:20px">Host Grotesk</div>
<p class="lead" style="max-width:none">The wordmark is set in Host Grotesk Bold with custom spacing. Use Host Grotesk for headlines and UI so the name and the brand voice match. It’s free under the SIL Open Font License, so it’s safe for commercial use.</p>
<div style="font-size:22px;line-height:1.9;margin-top:20px"><b style="font-weight:800">ExtraBold 800</b> — headlines<br><b style="font-weight:700">Bold 700</b> — subheads, buttons<br><span style="font-weight:600">SemiBold 600</span> — labels<br><span style="font-weight:400">Regular 400</span> — body copy</div></div>
<div style="display:flex;flex-direction:column;gap:30px;justify-content:center">{img('hgw-wordmark-mono-violet.svg',h=200)}<div style="font-size:44px;font-weight:700;line-height:1.25;letter-spacing:-.5px;margin-top:30px">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 !?&amp;@#</div><p class="cap">The wordmark is artwork, not live text. Never retype “Happy Gaming World” as a logo. In running text, write “Happy Gaming World” in full on first mention. After that, “HGW” is fine.</p></div></div>
<div class="foot">Happy Gaming World · Primary Logo System · 13</div></section>''')
# 14 in use
I='../icons/'
banner=f'<div style="background:{V};width:1100px;height:250px;position:relative;overflow:hidden;display:flex;align-items:center;padding-left:70px;box-sizing:border-box">{img(lock("on-violet","oneline"),h=96)}<div style="position:absolute;right:-30px;top:-30px;display:grid;grid-template-columns:repeat(4,60px)">{"".join(f"<i style=\"width:60px;height:60px;background:{L if (i*7)%3 else 'transparent'}\"></i>" for i in range(16))}</div></div>'
tab=f'<div style="width:520px;background:#dfe1e5;border-radius:14px 14px 0 0;padding:12px 14px 0"><div style="background:#fff;border-radius:10px 10px 0 0;width:300px;padding:12px 16px;display:flex;gap:12px;align-items:center;font-size:18px"><img src="{I}favicon.svg" style="height:22px">Happy Gaming World</div></div><div style="width:520px;background:#fff;height:60px;border:1px solid #dfe1e5"></div><div style="width:520px;background:#202124;border-radius:14px 14px 0 0;padding:12px 14px 0;margin-top:20px"><div style="background:#35363a;color:#eee;border-radius:10px 10px 0 0;width:300px;padding:12px 16px;display:flex;gap:12px;align-items:center;font-size:18px"><img src="{I}favicon.svg" style="height:22px">Happy Gaming World</div></div>'
icons=''.join(f'<div style="text-align:center"><img src="{I}{f}" style="width:190px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))"><div class="cap" style="margin-top:12px">{n}</div></div>' for f,n in [('app-icon-violet.svg','App icon — primary'),('app-icon-charcoal.svg','Dark variant'),('app-icon-lime.svg','Accent variant')])
avatar=f'<div style="text-align:center"><img src="{I}social-avatar-violet.svg" style="width:190px;border-radius:50%"><div class="cap" style="margin-top:12px">Social avatar</div></div>'
def pix(n,s,cols,mod):
    return ''.join('<i style="width:%dpx;height:%dpx;background:%s"></i>'%(s,s,(C['lime'] if (k*mod)%3==0 else 'transparent')) for k in range(n))
poster=f'<div style="background:{V};width:520px;height:800px;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(0,0,0,.18)">{img(lock("on-violet","symbol"),h=300)}<div style="margin-top:40px">{img("hgw-hgw-letters-mono-white.svg",h=90)}</div><div style="position:absolute;left:0;bottom:0;display:grid;grid-template-columns:repeat(8,65px)">{pix(16,65,8,5)}</div><div style="position:absolute;top:36px;left:40px;color:#F2F2F2;font-size:22px;font-weight:700">Season 01</div></div>'
icons2=''.join(f'<div style="text-align:center"><img src="{I}{f}" style="width:170px;{st}"><div class="cap" style="margin-top:10px">{n}</div></div>' for f,n,st in [('app-icon-violet.svg','App icon — primary','filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))'),('app-icon-charcoal.svg','Dark variant','filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))'),('app-icon-lime.svg','Accent variant','filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))'),('social-avatar-violet.svg','Social avatar','border-radius:50%')])
slides.append(f'''<section class="slide" style="background:{WH}"><h1>In use</h1>
<div style="display:flex;gap:60px;margin-top:36px"><div style="display:flex;flex-direction:column;gap:44px">
<div style="display:flex;gap:44px">{icons2}</div>{banner}<div style="display:flex;gap:30px"><div>{tab}</div><div style="background:{CH};width:540px;height:220px;display:flex;align-items:center;justify-content:center">{img(lock("on-charcoal","horizontal"),h=110)}</div></div></div>{poster}</div>
<div class="foot">Happy Gaming World · Primary Logo System · 14</div></section>''')
css=f'''@font-face{{font-family:HG;font-weight:400;src:url(fonts/HostGrotesk-400.ttf)}}@font-face{{font-family:HG;font-weight:600;src:url(fonts/HostGrotesk-600.ttf)}}
@font-face{{font-family:HG;font-weight:700;src:url(fonts/HostGrotesk-700.ttf)}}@font-face{{font-family:HG;font-weight:800;src:url(fonts/HostGrotesk-800.ttf)}}
@page{{size:1920px 1080px;margin:0}}
*{{box-sizing:border-box}} body{{margin:0;font-family:HG,Helvetica,Arial,sans-serif;color:{CH}}}
.slide{{width:1920px;height:1080px;position:relative;padding:72px 90px;overflow:hidden;page-break-after:always;break-after:page}}
h1{{font-size:64px;font-weight:800;letter-spacing:-2px;margin:0;color:{V}}}
.lead{{font-size:24px;line-height:1.45;max-width:1300px;margin:14px 0 0;opacity:.8}}
.cap{{font-size:18px;line-height:1.45;margin:14px 0 0;max-width:760px}}
.foot{{position:absolute;left:90px;bottom:36px;font-size:15px;color:rgba(38,37,39,.5);letter-spacing:.3px}}
.center{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.covert{{position:absolute;left:90px;bottom:70px;color:{MW};font-size:40px;font-weight:800;letter-spacing:-1px;line-height:1.2}} .covert span{{font-size:20px;font-weight:400;opacity:.75;letter-spacing:0}}
.tile{{position:relative;display:flex;align-items:center;justify-content:center}} .tile img{{max-width:86%}}
.lab{{position:absolute;left:20px;bottom:16px;font-size:16px;font-weight:600}}
.wb{{box-shadow:inset 0 0 0 1px #e2e2e2}}
.anat>div{{position:relative;padding-left:70px;margin-bottom:30px;font-size:19px;line-height:1.45}} .anat b{{display:block;font-size:24px;margin-bottom:4px}}
.anat i{{position:absolute;left:0;top:2px;width:46px;height:46px;border-radius:10px}}
.famgrid{{display:grid;grid-template-columns:1.25fr 1fr 1fr;grid-template-rows:410px 370px;gap:24px;margin-top:40px}}
.fam{{background:#fff;padding:30px;display:flex;flex-direction:column}} .fam:first-child{{grid-row:span 1}}
.famimg{{flex:1;display:flex;align-items:center;justify-content:center;min-height:0}} .fam b{{font-size:22px;margin-top:10px}} .fam span{{font-size:16px;opacity:.65;margin-top:4px;line-height:1.4}}
.matrix{{display:grid;grid-template-columns:170px repeat(5,1fr);grid-template-rows:40px repeat(4,1fr);gap:12px;height:820px;margin-top:30px}}
.mh{{font-size:17px;font-weight:600;align-self:end;padding-left:4px}} .mr{{font-size:20px;font-weight:700;align-self:center}}
.mc{{display:flex;align-items:center;justify-content:center}}
.ladder{{display:flex;align-items:flex-end;gap:44px;padding:24px 36px 18px;margin-top:18px}} .lad{{display:flex;flex-direction:column;gap:12px;align-items:flex-start}} .lad span{{font-size:14px;font-weight:600}}
.xbox{{position:absolute;background:rgba(202,255,97,.85);color:{CH};font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center}}
table.spec{{border-collapse:collapse;font-size:21px;min-width:560px}} .spec th{{text-align:left;color:{V};padding:12px 18px 12px 0;border-bottom:2px solid {V}}} .spec td{{padding:14px 18px 14px 0;border-bottom:1px solid #e3e3e3}}
.row{{display:flex;gap:40px;align-items:flex-end;padding:26px 30px;background:#fff;margin-top:14px}} .sh{{font-size:22px}}
.dont{{background:#fafafa}} .dimg{{height:220px;display:flex;align-items:center;justify-content:center;overflow:hidden}} .dimg svg{{height:220px;width:100%}} .dont span{{display:block;padding:14px 18px;font-size:18px;font-weight:600;color:#C8102E}}
.sw b{{display:block;font-size:24px;margin:16px 0 8px}} .sw table{{font-size:16px;border-collapse:collapse;width:100%}} .sw td{{padding:5px 0;border-bottom:1px solid #eee;vertical-align:top}} .sw td:first-child{{width:90px;opacity:.55;font-weight:600}} .sw span{{display:block;font-size:16px;margin-top:10px;opacity:.7;line-height:1.4}}
'''
import re as _r
_c=[0]
def _num(m):
    _c[0]+=1; return f'<div class="foot"'
for i in range(len(slides)):
    slides[i]=_r.sub(r'<div class="foot"[^>]*>.*?</div></section>',f'<div class="foot" style="color:{{sub_any(i)}}">Happy Gaming World · Primary Logo System · {i+1:02d}</div></section>'.replace('{sub_any(i)}','rgba(127,127,127,.8)'),slides[i])
open('/home/user/Brand-Design-Skill/hgw-logo/kit/guidelines/hgw-logo-guidelines.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Happy Gaming World — Primary Logo System</title><style>{css}</style></head><body>{"".join(slides)}</body></html>')
print(len(slides))
