import sys,re; sys.path.insert(0,'.')
from kitlib import *
from css_block import css
V,L,CH,MW,WH=C['violet'],C['lime'],C['char'],C['white'],'#FFFFFF'
S='../svg/'; I='../icons/'
def img(f,h=None,w=None,extra=''):
    st=(f'height:{h}px;' if h else '')+(f'width:{w}px;' if w else '')
    return f'<img src="{S}{f}" style="{st}{extra}">'
def lock(v,kind='horizontal'): return f'hgw-{kind}-{v}.svg'
def fg(bg): return MW if bg in (V,CH) else CH
def sub(bg): return 'rgba(242,242,242,.72)' if bg in (V,CH) else 'rgba(38,37,39,.6)'
GN={V:'Electric Violet',L:'Lime',CH:'Charcoal',MW:'Misty White',WH:'White'}
# the six primary ways (ground, variant)
SIX=[(MW,'violet','Violet on Misty White'),(L,'violet','Violet on Lime'),(V,'violet-reverse','Electric Violet, keyline'),
     (CH,'charcoal-reverse','Charcoal, keyline'),(MW,'charcoal','Charcoal on Misty White'),(WH,'charcoal','Charcoal on White')]
slides=[]
def add(bg,title,body,lead=None):
    t=f'<h1 style="color:{V if bg in (WH,MW,L) else MW}">{title}</h1>' if title else ''
    ld=f'<p class="lead" style="color:{fg(bg)}">{lead}</p>' if lead else ''
    slides.append(f'<section class="slide" style="background:{bg};color:{fg(bg)}">{t}{ld}{body}<div class="foot" style="color:{sub(bg)}">FOOT</div></section>')
def tile(bg,content,w,h,label=None,pad=0,cls=''):
    lab=f'<span class="lab" style="color:{sub(bg)}">{label}</span>' if label else ''
    wb=' wb' if bg==WH else ''
    return f'<div class="tile{wb} {cls}" style="background:{bg};width:{w}px;height:{h}px;padding:{pad}px">{content}{lab}</div>'
def cap(t,bg=WH): return f'<p class="cap" style="color:{sub(bg)}">{t}</p>'

# 1 cover
slides.append(f'''<section class="slide" style="background:{V}"><div class="center">{img(lock('violet-reverse'),h=330)}</div>
<div class="covert">Primary Logo System<br><span>Version 2.0 · Symbol, colourways, lockups, colour, sizes, usage</span></div></section>''')
# 2 primary logo + anatomy
add(MW,'The primary logo',f'''<div style="display:flex;gap:80px;align-items:center;margin-top:80px">
<div style="flex:1;display:flex;justify-content:center">{img(lock('violet'),h=300)}</div>
<div style="width:620px;flex:none" class="anat">
<div><i style="background:{MW};border:2px solid #212121"></i><b>Face: always Misty White</b>The white inside the controllers is the character of the mark. It never changes.</div>
<div><i style="background:linear-gradient(135deg,{V} 50%,#212121 50%)"></i><b>Ink: Violet or Charcoal</b>Line, controls and 3D depth share one colour. Two colourways: <b style="display:inline;font-size:inherit">Violet</b> (brand) and <b style="display:inline;font-size:inherit">Charcoal</b> (classic).</div>
<div><i style="background:{V};outline:4px solid {MW};outline-offset:-10px"></i><b>Keyline: Misty White</b>Only when the ink matches the ground: Violet ink on Electric Violet, Charcoal ink on Charcoal.</div>
<div><i style="background:none;border:2px dashed #999"></i><b>Name: follows the ink</b>Violet name with the violet symbol, Charcoal name with the charcoal symbol, Misty White on Electric Violet and Charcoal.</div>
</div></div>''')
# 3 two colourways (symbol row)
sym4=[(V,'violet-reverse','Violet · keyline'),(L,'violet','Violet'),(CH,'charcoal-reverse','Charcoal · keyline'),(MW,'charcoal','Charcoal')]
add(WH,'Two colourways, one symbol',f'''<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:40px">
{''.join(tile(bg,img(lock(v,'symbol'),h=250),420,420,GN[bg]+' — '+n) for bg,v,n in sym4)}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:26px;font-size:20px;line-height:1.5">
<div><b style="color:{V}">Violet colourway (brand).</b> Purple is in the mark itself. This is the default on Misty White and Lime, and with a keyline on Electric Violet.</div>
<div><b>Charcoal colourway (classic).</b> The original black-and-white character. Used on Charcoal (with keyline), on white grounds, and in the Play moments.</div></div>''')
# 4 six ways
add(WH,'The primary logo, six ways',f'''<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:30px">
{''.join(tile(bg,img(lock(v),h=150),572,270,n) for bg,v,n in SIX)}</div>''',
lead='These six are the approved full-colour combinations. Default to the first one on light grounds and the third on Electric Violet.')
# 5 lockup family
fam=[('horizontal','Horizontal — primary','Default for headers, decks, packaging, anything wider than tall.',190),
     ('hgw','HGW','Short form for tight or informal spaces: handles, merch, overlays, community.',140),
     ('oneline','One-line','Thin horizontal bands: nav bars, stream overlays, footers, event strips.',90),
     ('symbol','Symbol','When the name is already nearby, or the space is tiny: app icon, avatar, favicon.',190),
     ('WORD','Wordmark &amp; HGW letters','Rare: legal lines, co-branding, text-only uses.',100)]
cells=''
for k,n,d,h in fam:
    im=f'{img("hgw-wordmark-violet.svg",h=h)}' if k=='WORD' else img(lock('violet',k),h=h,extra='max-width:100%')
    cells+=f'<div class="fam"><div class="famimg">{im}</div><b>{n}</b><span>{d}</span></div>'
cells+=f'<div class="fam" style="background:{V};color:{MW};justify-content:center"><b style="font-size:30px">Which one?</b><span style="opacity:.88;font-size:19px;line-height:1.5;margin-top:12px">Start with Horizontal. Use One-line in thin bands, HGW once people know the full name or space is tight, and the Symbol when the name is nearby or space is under 48 px.</span></div>'
add(MW,'Lockup family',f'<div class="famgrid">{cells}</div>')
# 6 HGW
add(WH,'HGW — the short form',f'''<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:30px">
{''.join(tile(bg,img(lock(v,'hgw'),h=120),572,250,n) for bg,v,n in SIX)}</div>
<div style="display:flex;gap:20px;margin-top:20px">{tile(WH,img('hgw-hgw-letters-violet.svg',h=64),572,170,'Letters only — violet')}{tile(L,img('hgw-hgw-letters-charcoal.svg',h=64),572,170,'Letters only — charcoal')}{tile(CH,img('hgw-hgw-letters-white.svg',h=64),572,170,'Letters only — white')}</div>''',
lead='Built from the wordmark’s own H, G and W (Host Grotesk Bold, custom-spaced). Same six colour combinations as the primary logo.')
# 7 matrix
rows=[('Horizontal','horizontal',74),('One-line','oneline',40),('HGW','hgw',66),('Symbol','symbol',115)]
m='<div class="matrix" style="grid-template-columns:150px repeat(6,1fr)"><div></div>'+''.join(f'<div class="mh">{n}</div>' for _,_,n in SIX)
for n,k,h in rows:
    m+=f'<div class="mr">{n}</div>'+''.join(f'<div class="mc{" wb" if bg==WH else ""}" style="background:{bg}">{img(lock(v,k),h=h,extra="max-width:86%")}</div>' for bg,v,_ in SIX)
add(WH,'Colour system — every lockup, six ways',m+'</div>')
# 8 Play
add(CH,'Play — the classic symbol, loud',f'''<div style="display:grid;grid-template-columns:1fr 1fr 1.6fr;gap:20px;margin-top:34px">
{tile(V,img(lock('charcoal','symbol'),h=250),None,420,'Charcoal symbol on Electric Violet').replace('width:Nonepx;','')}
{tile(L,img(lock('charcoal','symbol'),h=250),None,420,'Charcoal symbol on Lime').replace('width:Nonepx;','')}
{tile(L,img(lock('charcoal'),h=150),None,420,'Charcoal lockup on Lime').replace('width:Nonepx;','')}</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:30px;margin-top:34px;font-size:19px;line-height:1.5;color:{MW}">
<div><b style="color:{L};font-size:22px">What it is</b><br>The Charcoal colourway placed straight on Electric Violet or Lime, with no keyline. Black, white and a full-bleed brand colour: the loudest, most graphic version of HGW.</div>
<div><b style="color:{L};font-size:22px">How to use it</b><br>Symbol-led. On Electric Violet use the symbol alone (no name). On Lime the full lockup or HGW is fine. One Play moment per layout, and never next to the Violet colourway.</div>
<div><b style="color:{L};font-size:22px">Why keep it</b><br>It’s the strongest at small sizes (16 : 1 contrast between the face and the ink) and the most “gamer”. It turns the symbol into a character people recognise without the name.</div></div>''')
# 9 Play in the world
def frame169(inner,bg,w=520):
    return f'<div style="width:{w}px;height:{w*9//16}px;background:{bg};position:relative;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(0,0,0,.25)">{inner}</div>'
phone=f'<div style="width:220px;height:440px;border-radius:34px;background:{L};border:10px solid #111;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px">{img(lock("charcoal","symbol"),h=110)}<div style="width:120px;height:8px;border-radius:4px;background:rgba(33,33,33,.25)"><div style="width:60%;height:100%;border-radius:4px;background:#212121"></div></div></div>'
tee=f'<div style="width:300px;height:330px;background:{V};clip-path:polygon(22% 0,38% 0,44% 6%,56% 6%,62% 0,78% 0,100% 18%,88% 34%,80% 28%,80% 100%,20% 100%,20% 28%,12% 34%,0 18%);display:flex;align-items:center;justify-content:center;padding-top:20px">{img(lock("charcoal","symbol"),h=95)}</div>'
stickers=f'<div style="position:relative;width:300px;height:300px">{"".join(f"<div style=\'position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)\'>{img(lock(v,k),h=hh)}</div>" for x,y,r,v,k,hh in [(10,10,-12,"charcoal-reverse","symbol",120),(150,40,9,"charcoal-reverse","hgw",70),(40,170,6,"violet-reverse","symbol",110)])}</div>'
terr=[('1','App icon &amp; product',f'<img src="{I}app-icon-violet.svg" style="width:150px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.35))"><img src="{I}app-icon-lime.svg" style="width:150px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.35))">','The home-screen icon is the Play version on violet. Lime is the seasonal/event icon.'),
      ('2','Commercials &amp; motion',frame169(img(lock('charcoal','symbol'),h=120),V,420),'End frames, bumpers and stream “starting soon” screens: the symbol pops onto full-bleed violet or lime as the sign-off.'),
      ('3','Loading &amp; game UI',phone,'Splash and loading screens, empty states, achievement pop-ups.'),
      ('4','Merch &amp; physical',tee,'Tees, stickers, controller skins, packaging. Prints as two inks (charcoal + white) on violet or lime stock: cheap and bold.')]
cells=''.join(f'<div class="terr"><div class="tn">{n}</div><b>{t}</b><div class="tm">{m_}</div><span>{d}</span></div>' for n,t,m_,d in terr)
add(WH,'Play — where it lives',f'<div class="terrs">{cells}</div>'+cap('Rollout tip: launch Play through the app icon and a first merch drop, then use it as the sign-off in every video. Repetition in those moments is what makes the symbol recognisable on its own. Corporate and partner material (decks, documents, press) stays on the six primary combinations.'),
    lead='Keep Play for moments of energy and for product. It is the face people tap, wear and see at the end of a video.')
# 10 one-colour
oc=[(MW,'mono-charcoal','Charcoal'),(L,'mono-charcoal','Charcoal on Lime'),(WH,'mono-violet','Violet'),(V,'mono-white','Misty White on Violet'),(CH,'mono-white','Misty White on Charcoal')]
add(WH,'One-colour versions',f'''<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px;margin-top:34px">{''.join(tile(bg,img(lock(v,'symbol'),h=150),336,260,n) for bg,v,n in oc)}</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px;margin-top:20px">{''.join(tile(bg,img(lock(v),h=70),336,150) for bg,v,n in oc)}</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px;margin-top:20px">{''.join(tile(bg,img(lock(v,'hgw'),h=60),336,120) for bg,v,n in oc)}</div>''',
lead='For single-ink print, embroidery, engraving, watermarks and partner lists. The face becomes a cut-out, so the ground shows through it. On screen, use full colour.')
# 11/12 sizes
def ladder(bg,v,k,widths,unit='w'):
    items=''
    for w in widths:
        f=lock(v,k)
        if k=='symbol' and w<=32: f=f'hgw-symbol-small-{v}.svg'
        st=f'width:{w}px' if unit=='w' else f'height:{w}px'
        items+=f'<div class="lad"><img src="{S}{f}" style="{st}"><span style="color:{sub(bg)}">{w}px{" · small cut" if k=="symbol" and w<=32 else ""}</span></div>'
    return f'<div class="ladder" style="background:{bg}">{items}</div>'
add(WH,'Sizes — horizontal &amp; one-line',ladder(MW,'violet','horizontal',[560,360,240,160,140])+ladder(V,'violet-reverse','horizontal',[560,360,240,160,140])+ladder(CH,'charcoal-reverse','oneline',[600,400,260,200]),
    lead='Shown at actual screen pixels (width). Below the minimum, switch to the symbol.')
add(WH,'Sizes — HGW &amp; symbol',ladder(L,'violet','hgw',[420,280,180,120,90])+ladder(V,'violet-reverse','symbol',[120,80,64,48,32,24,16],'h')+ladder(MW,'charcoal','symbol',[120,80,64,48,32,24,16],'h'),
    lead='HGW by width; symbol by height. At 32 px and below use the small-size cut.')
# 13 clear space
def vb(f): return list(map(float,re.search(r'viewBox="([^"]+)"',open('/home/user/Brand-Design-Skill/hgw-logo/kit/svg/'+f).read()).group(1).split()))
x,y,w,h=vb('hgw-horizontal-violet.svg'); H=300; s=H/h; X=82*s
cs=f'''<div style="position:relative;width:{w*s+2*X}px;height:{H+2*X}px;background:{MW}">
<div style="position:absolute;inset:0;border:2px dashed rgba(104,58,252,.5)"></div>
<div style="position:absolute;left:{X}px;top:{X}px;width:{w*s}px;height:{H}px;outline:1px solid rgba(104,58,252,.6)">{img('hgw-horizontal-violet.svg',h=H)}</div>
{''.join(f'<div class="xbox" style="{p}">X</div>' for p in [f'left:0;top:{X+H/2-X/2}px;width:{X}px;height:{X}px',f'right:0;top:{X+H/2-X/2}px;width:{X}px;height:{X}px',f'left:{X+w*s/2-X/2}px;top:0;width:{X}px;height:{X}px',f'left:{X+w*s/2-X/2}px;bottom:0;width:{X}px;height:{X}px'])}</div>'''
add(WH,'Clear space &amp; minimum size',f'''<div style="display:flex;gap:60px;margin-top:44px;align-items:flex-start">
<div>{cs}{cap('X = cap height of the “H” in Happy. Keep at least 1X clear on every side, measured from the keyline when there is one.')}</div>
<table class="spec"><tr><th>Lockup</th><th>Digital min.</th><th>Print min.</th></tr>
<tr><td>Horizontal</td><td>140 px wide</td><td>30 mm wide</td></tr><tr><td>One-line</td><td>200 px wide</td><td>40 mm wide</td></tr>
<tr><td>HGW</td><td>90 px wide</td><td>18 mm wide</td></tr><tr><td>Symbol (master)</td><td>48 px high</td><td>10 mm high</td></tr>
<tr><td>Symbol (small cut)</td><td>16–32 px high</td><td>5–10 mm high</td></tr><tr><td>Wordmark only</td><td>100 px wide</td><td>20 mm wide</td></tr></table></div>''')
# 14 small cut
def rowc(f,bg): return f'<div class="row" style="background:{bg}">{img(f,h=180)}{img(f,h=32)}{img(f,h=24)}{img(f,h=16)}</div>'
add(MW,'Small-size cut',f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:34px">
<div><b class="sh">Master</b>{rowc('hgw-symbol-violet.svg',WH)}{rowc('hgw-symbol-charcoal-reverse.svg',CH)}</div>
<div><b class="sh">Small cut: use at 32 px and below</b>{rowc('hgw-symbol-small-violet.svg',WH)}{rowc('hgw-symbol-small-charcoal-reverse.svg',CH)}</div></div>''',
lead='Below 32 px the button dots and thin lines close up. The small cut thickens the outline, merges the four buttons into one solid button, and keeps the 6 / 9 hooks that carry the idea. Available in every colourway.')
# 15 palette
pal=[(V,'Electric Violet','#683AFC','104 58 252','72 75 0 0','2725 C (nearest; 2726 C for richer print)','60%','Main ground; violet ink and name.'),
     (L,'Lime','#CAFF61','202 255 97','22 0 75 0','2292 C / 374 C (nearest)','20%','Accent ground, Play moments, calls to action.'),
     (CH,'Charcoal','#262527','38 37 39','0 0 0 90 (rich black: 70 60 55 85)','Neutral Black C','10%','Charcoal ink (#212121), dark ground.'),
     (MW,'Misty White','#F2F2F2','242 242 242','0 0 0 5','Paper white / Cool Gray 1 C at 40%','10%','Symbol face, keyline, light ground.')]
sw=''.join(f'<div class="sw"><div style="background:{c};height:280px;padding:24px;box-sizing:border-box;font-size:56px;font-weight:800;color:{fg(c) if c!=L else V}">{pct}</div><b>{n}</b><table><tr><td>HEX</td><td>{hx}</td></tr><tr><td>RGB</td><td>{rgb}</td></tr><tr><td>CMYK</td><td>{cmyk}</td></tr><tr><td>Pantone</td><td>{pms}</td></tr></table><span>{use}</span></div>' for c,n,hx,rgb,cmyk,pms,pct,use in pal)
add(WH,'Colour palette',f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:36px">{sw}</div>'+cap('CMYK and Pantone values are starting points. Electric Violet and Lime sit outside the CMYK gamut, so approve a physical proof before any print run.'))
# 16 typography
add(MW,'Typography',f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:80px;margin-top:36px">
<div><div style="font-size:150px;font-weight:800;line-height:1;letter-spacing:-4px">Aa</div><div style="font-size:44px;font-weight:700;margin-top:20px">Host Grotesk</div>
<p class="lead" style="max-width:none">The wordmark is set in Host Grotesk Bold with custom spacing. Use Host Grotesk for headlines and UI so the name and the brand voice match. It’s free under the SIL Open Font License, so it’s safe for commercial use.</p>
<div style="font-size:22px;line-height:1.9;margin-top:20px"><b style="font-weight:800">ExtraBold 800</b>: headlines<br><b style="font-weight:700">Bold 700</b>: subheads, buttons<br><span style="font-weight:600">SemiBold 600</span>: labels<br><span style="font-weight:400">Regular 400</span>: body copy</div></div>
<div style="display:flex;flex-direction:column;gap:24px;justify-content:center">{img('hgw-wordmark-violet.svg',h=190)}<div style="font-size:44px;font-weight:700;line-height:1.25;letter-spacing:-.5px">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 !?&amp;@#</div>
<p class="cap">The wordmark is artwork, not live text: never retype it as a logo. In running text, write “Happy Gaming World” in full on first mention; “HGW” is fine after that.</p></div></div>''')
# 17 in use
def pix(n,s,mod): return ''.join('<i style="width:%dpx;height:%dpx;background:%s"></i>'%(s,s,(L if (k*mod)%3==0 else 'transparent')) for k in range(n))
banner=f'<div style="background:{V};width:1100px;height:250px;position:relative;overflow:hidden;display:flex;align-items:center;padding-left:70px;box-sizing:border-box">{img(lock("violet-reverse","oneline"),h=96)}<div style="position:absolute;right:0;top:0;display:grid;grid-template-columns:repeat(4,60px)">{pix(16,60,7)}</div></div>'
tab=f'<div style="width:520px;background:#dfe1e5;border-radius:14px 14px 0 0;padding:12px 14px 0"><div style="background:#fff;border-radius:10px 10px 0 0;width:300px;padding:12px 16px;display:flex;gap:12px;align-items:center;font-size:18px"><img src="{I}favicon.svg" style="height:22px">Happy Gaming World</div></div><div style="width:520px;background:#fff;height:60px;border:1px solid #dfe1e5"></div><div style="width:520px;background:#202124;border-radius:14px 14px 0 0;padding:12px 14px 0;margin-top:20px"><div style="background:#35363a;color:#eee;border-radius:10px 10px 0 0;width:300px;padding:12px 16px;display:flex;gap:12px;align-items:center;font-size:18px"><img src="{I}favicon.svg" style="height:22px">Happy Gaming World</div></div>'
poster=f'<div style="background:{L};width:520px;height:800px;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(0,0,0,.18)">{img(lock("violet","symbol"),h=280)}<div style="margin-top:40px">{img("hgw-hgw-letters-violet.svg",h=90)}</div><div style="position:absolute;left:0;bottom:0;display:grid;grid-template-columns:repeat(8,65px)">{"".join("<i style=\'width:65px;height:65px;background:%s\'></i>"%(V if (k*5)%3==0 else "transparent") for k in range(16))}</div><div style="position:absolute;top:36px;left:40px;color:{V};font-size:22px;font-weight:700">Season 01</div></div>'
card=f'<div style="background:{MW};width:540px;height:220px;display:flex;align-items:center;justify-content:center">{img(lock("charcoal"),h=110)}</div>'
icons2=''.join(f'<div style="text-align:center"><img src="{I}{f}" style="width:160px;{st}"><div class="cap" style="margin-top:10px">{n}</div></div>' for f,n,st in [('app-icon-violet.svg','App icon (Play)','filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))'),('app-icon-violet-brand.svg','Brand icon','filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))'),('app-icon-charcoal.svg','Dark','filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))'),('app-icon-lime.svg','Event','filter:drop-shadow(0 10px 20px rgba(0,0,0,.18))'),('social-avatar-violet.svg','Avatar','border-radius:50%')])
add(WH,'In use',f'''<div style="display:flex;gap:60px;margin-top:34px"><div style="display:flex;flex-direction:column;gap:40px">
<div style="display:flex;gap:36px">{icons2}</div>{banner}<div style="display:flex;gap:30px"><div>{tab}</div>{card}</div></div>{poster}</div>''')

css2=css+'''.terrs{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:30px}
.terr{background:#F2F2F2;padding:24px;display:flex;flex-direction:column;gap:12px;height:600px}
.tn{width:36px;height:36px;border-radius:18px;background:#683AFC;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.terr b{font-size:24px}.tm{flex:1;display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:center;overflow:hidden}.terr span{font-size:17px;line-height:1.45;opacity:.75}'''
order=[0,1,2,3,4,5,6,9,10,11,12,13,14,15,7,8,16]
slides=[slides[i] for i in order]
out=[]
for i,sl in enumerate(slides):
    out.append(sl.replace('FOOT',f'Happy Gaming World · Primary Logo System · {i+1:02d}'))
open('/home/user/Brand-Design-Skill/hgw-logo/kit/guidelines/hgw-logo-guidelines.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Happy Gaming World — Primary Logo System</title><style>{css2}</style></head><body>{"".join(out)}</body></html>')
print(len(slides))
