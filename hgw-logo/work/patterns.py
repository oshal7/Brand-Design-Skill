"""Builds the HGW pattern system: SVG library + presentation deck."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from patlib import *

ROOT = '/home/user/Brand-Design-Skill/hgw-logo/kit/patterns'
SV, AS = ROOT + '/svg', ROOT + '/deck-assets'
os.makedirs(SV, exist_ok=True); os.makedirs(AS, exist_ok=True)
import base64
_F = ''.join(f"@font-face{{font-family:HG;font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f'{ROOT}/../guidelines/fonts/HostGrotesk-{w}.ttf','rb').read()).decode()})}}" for w in (700, 800))
GD = glowdefs()
FONTDEF = f'<style>{_F}</style>'


def save(path, w, h, body, bg=None):
    open(path, 'w').write(svg(w, h, body, bg=bg, defs=GD + (FONTDEF if '<text' in body else '')))
    return path


_n = [0]
def A(w, h, body, bg=None):
    """Deck asset: write an svg file and return its relative path (keeps filter ids isolated)."""
    _n[0] += 1; f = f'a{_n[0]:03d}.svg'
    save(f'{AS}/{f}', w, h, body, bg); return f'deck-assets/{f}'


# ============================================================ 1. SVG LIBRARY
GROUNDS = {  # name: (ground, pixel, lit)
    'violet': (V, V_LT, L), 'misty': (MW, V, None), 'lime': (L, CH, None),
    'charcoal': (CH, V, L), 'deep': (DEEP, V, L), 'white': ('#FFFFFF', V, None)}
LIB = {}
def lib(name, fn, desc, use):
    LIB[name] = (fn, desc, use)

lib('drift', lambda w, h, g, p, l: drift(w, h, max(12, w // 60), 'br', 1.0, p, l, 3, seed=7),
    'Core. Chamfer pixels dissolve from a corner along a 45° front, with mega-pixels and lit sparks.', 'Everything: the default space filler')
lib('rush', lambda w, h, g, p, l: rush(w, h, max(10, w // 70), 7, 3, p, fade='r', reach=1.3),
    'Pixel chevrons pointing forward like the play button.', 'Drops, launches, deals, CTAs')
lib('stair', lambda w, h, g, p, l: stair(w, h, max(10, w // 70), 6, 2, p, fade='tr', reach=1.25),
    '45° stepped bands, the UI angle built from pixels.', 'Section dividers, headers, banners')
lib('grid', lambda w, h, g, p, l: gridglow(w, h, max(12, w // 60), line='#ffffff' if g in (V, CH, DEEP) else CH,
                                            fill=p, fill_p=.05, lit_col=l or V, fade='br', reach=1.4),
    'Outline pixel grid with a few filled and lit pixels.', 'UI backgrounds, loading, empty states')
lib('pad', lambda w, h, g, p, l: pad(w, h, max(8, w // 90), p, l or (CH if g == L else V), lit_col=l if g in (V, CH, DEEP) else None, fade='br', reach=1.7),
    'D-pad and face buttons from the symbol, as a pixel repeat.', 'Console Doctor, controllers, accessories')
lib('scan', lambda w, h, g, p, l: scan(w, h, max(6, w // 110), p, l or (CH if g == L else V), fade='l', reach=1.3),
    'Pixels merge into chamfered scanlines.', 'PicXL TVs, screens, video, tech specs')
lib('level', lambda w, h, g, p, l: levelup(w, h, max(10, w // 64), p, l or (CH if g == L else V), step=.75, start=1),
    'Rising stepped columns with lit tops.', 'Game Refuel, upgrades, progress, rewards')
lib('swap', lambda w, h, g, p, l: swap(w, h, max(10, w // 70), p, l or (CH if g == L else V)),
    'Opposing chevrons: one comes in, one goes out.', 'Buyback, exchange, trade-in')
lib('mega', lambda w, h, g, p, l: drift(w, h, max(24, w // 22), 'br', 1.3, p, l, 1, seed=3, mega=True),
    'Drift at 3× scale, chunky 8-bit pixels.', 'HG Retro, PlayBro, merch, OOH')

FORMATS = {'landscape': (1920, 1080), 'square': (1080, 1080), 'portrait': (1080, 1350)}
files = []
for name, (fn, desc, use) in LIB.items():
    for gname, (g, p, l) in GROUNDS.items():
        for fname, (w, h) in FORMATS.items():
            if fname != 'landscape' and gname not in ('violet', 'charcoal', 'misty'): continue
            files.append(save(f'{SV}/hgw-pattern-{name}-{gname}-{fname}.svg', w, h, fn(w, h, g, p, l), bg=g))
    # transparent master (pattern only) in violet pixels
    files.append(save(f'{SV}/hgw-pattern-{name}-transparent.svg', 1920, 1080, fn(1920, 1080, None, V, L)))
# drift fillers by anchor
for src in ['br', 'bl', 'tr', 'tl', 'r', 'b']:
    for gname in ('violet', 'charcoal', 'misty'):
        g, p, l = GROUNDS[gname]
        files.append(save(f'{SV}/hgw-pattern-drift-anchor-{src}-{gname}.svg', 1920, 1080,
                          drift(1920, 1080, 32, src, .8, p, l, 3, seed=11), bg=g))
# the atom
atom = px(0, 0, 96)
save(f'{SV}/hgw-pattern-atom.svg', 96, 96, f'<path fill="{V}" d="{atom}"/>')
print('svg files', len(files) + 1)

# ============================================================ 2. DECK
from css_block import css
FONT = css.replace('url(fonts/', 'url(../guidelines/fonts/')
LOGO = '../svg/'
slides = []
def add(bg, title, body, lead='', dark=False, foot=True):
    col = MW if dark else CH
    t = f'<h1 style="color:{MW if dark else V}">{title}</h1>' if title else ''
    ld = f'<p class="lead" style="color:{col}">{lead}</p>' if lead else ''
    ft = f'<div class="foot" style="color:{"rgba(242,242,242,.5)" if dark else "rgba(38,37,39,.5)"}">FOOT</div>' if foot else ''
    slides.append(f'<section class="slide" style="background:{bg};color:{col}">{t}{ld}{body}{ft}</section>')

def img(src, w=None, h=None, st=''):
    sz = (f'width:{w}px;' if w else '') + (f'height:{h}px;' if h else '')
    return f'<img src="{src}" style="display:block;{sz}{st}">'

def label(t, s='', dark=False):
    c = MW if dark else CH
    return f'<div style="margin-top:14px"><b style="font-size:22px;color:{c}">{t}</b><div style="font-size:16px;opacity:.7;margin-top:4px;line-height:1.4;color:{c}">{s}</div></div>'

# --- 01 cover
cov = A(1920, 1080, drift(1920, 1080, 40, 'br', .82, V_LT, L, 3, seed=7), bg=V)
add(V, '', f'''<img src="{cov}" style="position:absolute;inset:0">
<div style="position:absolute;left:90px;top:80px">{img(LOGO+'hgw-horizontal-violet-reverse.svg', h=110)}</div>
<div style="position:absolute;left:90px;bottom:120px;color:{MW}"><div style="font-size:120px;font-weight:800;letter-spacing:-4px;line-height:.95">Pattern<br>System</div>
<div style="font-size:26px;margin-top:26px;opacity:.85">One pixel. One angle. One glow. A library for every Happy Gaming World brand.</div></div>''', dark=True, foot=False)

# --- 02 sources
src_pix = A(420, 300, ''.join(f'<path fill="{V}" d="{px(x*60+30, y*60+30, 52, cut=0)}"/>' for x, y in [(0,0),(2,0),(1,1),(3,1),(0,2),(2,2),(4,0),(5,1),(4,3),(1,3)]))
src_atom = A(420, 300, lit(px(150, 90, 120), L, 'g', .9), bg=CH)
add(MW, 'Three things we borrowed',
    f'''<div style="display:grid;grid-template-columns:380px 400px 400px 50px 380px;gap:34px;margin-top:54px;align-items:start">
<div><div style="background:#fff;height:300px;display:flex;align-items:center;justify-content:center">{img(src_pix, w=380)}</div>{label('1 · The pixel', 'From our first pattern study: square boxes on a grid. Honest, game-native, scalable.')}</div>
<div><div style="background:#0b0b0f;height:300px;display:flex;flex-direction:column;justify-content:center;gap:14px;padding:16px">{img('ref/ui-chamfer-buttons.png', w=368)}</div>{label('2 · The chamfer and the angle', 'From the Lollipop homepage: every card and button has its bottom-right corner cut at 45°.')}</div>
<div><div style="background:#0b0b0f;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;overflow:hidden">{img('ref/ui-shoulder-tab.png', w=380)}{img('ref/ui-card-underglow.png', w=380, st='height:70px;object-fit:cover;object-position:bottom')}</div>{label('3 · The glow', 'Lime underglow on the cards, violet light on the drop timer. Light means live.')}</div>
<div style="font-size:80px;font-weight:800;color:{V};text-align:center;padding-top:100px">=</div>
<div><div style="background:{CH};height:300px;overflow:hidden">{img(src_atom, w=380)}</div>{label('The chamfer pixel', 'One atom that carries all three. Every pattern in this system is built from it.')}</div></div>
<p class="lead" style="margin-top:60px;font-size:28px;max-width:1500px">The website already speaks in cut corners and light. The pattern system makes that language ownable: it turns a UI detail into a brand asset you can see on a box, a billboard or a loading screen.</p>''')

# --- 03 atom construction
u = 300; o = 60
cons = f'''<path d="{px(o, o, u)}" fill="{V}"/>
<g stroke="{CH}" stroke-width="2" fill="none" stroke-dasharray="6 6"><path d="M{o+u-75} {o+u}V{o+u+40}M{o+u} {o+u-75}H{o+u+40}"/></g>
<g font-family="HG,Helvetica" font-size="22" font-weight="700" fill="{CH}">
<path d="M{o} {o-24}H{o+u}" stroke="{CH}" stroke-width="2"/><text x="{o+u/2-10}" y="{o-34}">u</text>
<text x="{o+u+50}" y="{o+u-30}">cut = u/4</text><text x="{o+u-40}" y="{o+u+70}">45°</text></g>'''
consA = A(520, 460, cons)
row = ''.join(f'<path fill="{V}" d="{px(20+k*66, 40, 58)}"/>' for k in range(5))
gapA = A(380, 140, row + f'<path d="M{20+58} 120H{20+66}" stroke="{CH}" stroke-width="2"/>')
rots = A(380, 140, ''.join(f'<path fill="{V if r==0 else "#c9c9cf"}" d="{px(20+r*90, 30, 70, rot=r)}"/>' for r in range(4)))
merged = A(380, 140, f'<path fill="{V}" d="{bar(20, 30, 330, 40)}"/><path fill="{V}" d="{px(20, 84, 40)}"/><path fill="{V}" d="{bar(70, 84, 150, 40)}"/>')
megaA = A(380, 160, f'<path fill="{V}" d="{px(20, 20, 125)}"/>' + ''.join(f'<path fill="{V}" d="{px(165+a*66, 20+b*66, 58)}"/>' for a in range(2) for b in range(2)))
litA = A(380, 160, lit(px(60, 40, 80), L, 'g') + lit(px(220, 40, 80), V_LT, 'g'), bg=CH)
def spec(a, t, s): return f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:22px">{img(a, w=300)}<div><b style="font-size:22px">{t}</b><div style="font-size:17px;opacity:.7;line-height:1.4;margin-top:4px;max-width:420px">{s}</div></div></div>'
add('#fff', 'The atom: the chamfer pixel', f'''<div style="display:flex;gap:90px;margin-top:40px">
<div>{img(consA, w=640)}<div class="cap" style="max-width:600px">A square pixel of side <b>u</b> with the bottom-right corner cut at 45° by <b>u/4</b>. The cut always sits bottom-right, the same corner as the website's cards and buttons, so light reads as coming from the top left.</div></div>
<div>{spec(gapA, 'Grid', 'Gap = u/8. Every pattern sits on the same grid, so patterns can meet and overlap without clashing.')}
{spec(rots, 'Orientation', 'Bottom-right by default. The other corners are used only in Brackets (to frame) and Swap (to point back).')}
{spec(merged, 'Bars', 'Pixels on a row can merge into a bar. The cut is always a quarter of the bar height.')}
{spec(megaA, 'Mega-pixel', '2×2 pixels merge into one. It adds rhythm and the feeling of levelling up.')}
{spec(litA, 'Lit pixel', 'Pixel + soft glow + wide glow. Lime or violet, on dark grounds only.')}</div></div>''')

# --- 04 iterations
W4, H4 = 540, 560
itA = A(W4, H4, drift(W4, H4, 22, 'br', 1.0, V_LT, L, 2, seed=7), bg=V)
itB = A(W4, H4, stair(W4, H4, 22, 5, 2, V_LT, fade='br', reach=1.6), bg=V)
itC = A(W4, H4, gridglow(W4, H4, 22, line='#ffffff', line_op=.16, fill=V_LT, fill_p=.08, lit_col=L, lit_n=3, seed=3), bg=V)
def it(a, n, t, s, pros, rec=False):
    badge = f'<div style="position:absolute;top:18px;left:18px;background:{L};color:{CH};font-weight:800;font-size:17px;padding:8px 14px;clip-path:polygon(0 0,100% 0,100% 70%,calc(100% - 10px) 100%,0 100%)">RECOMMENDED · CORE</div>' if rec else ''
    return f'''<div><div style="position:relative">{img(a, w=W4)}{badge}</div>
<div style="margin-top:18px;font-size:16px;font-weight:700;color:{V}">ITERATION {n}</div><b style="font-size:28px">{t}</b>
<div style="font-size:18px;opacity:.75;line-height:1.45;margin-top:6px">{s}</div><div style="font-size:16px;margin-top:10px;line-height:1.5">{pros}</div></div>'''
add(MW, 'Core pattern: three iterations', f'''<div style="display:grid;grid-template-columns:repeat(3,{W4}px);gap:60px;margin-top:40px">
{it(itA, 'A', 'Drift', 'Pixels dissolve away from a corner. The dissolve front runs at 45°, so the shape of the whole pattern is itself a chamfer.', '<b>+</b> Fills space without fighting content<br><b>+</b> Works at any size and in any colour<br><b>+</b> Has a direction, so it leads the eye to the content', True)}
{it(itB, 'B', 'Stair', 'Stepped 45° bands, the website angle built from pixels.', '<b>+</b> Strong motion and energy<br><b>−</b> Too busy to be the default behind content<br>→ kept as a secondary pattern')}
{it(itC, 'C', 'Glow grid', 'An outline grid with lit pixels, like a game HUD.', '<b>+</b> Great as a UI surface<br><b>−</b> Quiet; hard to own on its own<br>→ kept as a secondary pattern')}</div>''')

# --- 05 drift anatomy
an = A(1180, 760, drift(1180, 760, 30, 'br', 1.05, V, L, 3, seed=7), bg=CH)
def note(x, y, n, t, s): return f'<div style="position:absolute;left:{x}px;top:{y}px;display:flex;gap:14px;max-width:420px"><div style="flex:none;width:38px;height:38px;background:{L};color:{CH};font-weight:800;display:flex;align-items:center;justify-content:center;font-size:18px">{n}</div><div><b style="font-size:22px">{t}</b><div style="font-size:17px;opacity:.75;line-height:1.4;margin-top:2px">{s}</div></div></div>'
add('#fff', 'Drift: the core pattern', f'''<div style="position:absolute;left:90px;top:190px">{img(an, w=1180)}
<svg style="position:absolute;inset:0" width="1180" height="760"><g stroke="{L}" stroke-width="3" fill="none" stroke-dasharray="10 8"><path d="M1180 210L630 760"/></g></svg></div>
<div style="position:absolute;left:1340px;top:200px;width:500px;height:760px">
{note(0, 0, 1, 'Source', 'Drift always grows from an edge or a corner of the layout, never from the middle of content.')}
{note(0, 150, 2, 'Solid zone', 'Near the source the pixels close up and merge into mega-pixels.')}
{note(0, 300, 3, '45° front', 'The density falls off along a diagonal, so the macro shape echoes the chamfer cut.')}
{note(0, 450, 4, 'Dissolve', 'Ordered dithering, softened with noise, scatters pixels into open space.')}
{note(0, 600, 5, 'Sparks', 'Up to three lit pixels sit in the dissolve. They are the moment of play.')}</div>''')

# --- 06 drift across palette
combos = [('Violet', V, V_LT, L, 'Tonal violet + lime sparks'), ('Charcoal', CH, V, L, 'Violet + lime sparks'),
          ('UI deep', DEEP, V, L, 'Website surfaces'), ('Misty White', MW, V, None, 'Violet, no glow'),
          ('Lime', L, CH, None, 'Charcoal, no glow'), ('White', '#fff', V, None, 'Violet, no glow')]
cells_ = ''.join(f'<div>{'<div style="outline:1px solid #ddd;width:540px;height:270px">'+img(A(540, 270, drift(540, 270, 18, "br", 1.0, p, l, 2, seed=5), bg=g), w=540)+'</div>'}<div style="margin-top:10px;font-size:20px;font-weight:700">{n}</div><div style="font-size:16px;opacity:.65">{s}</div></div>' for n, g, p, l, s in combos)
add(MW, 'Drift across the palette', f'<div style="display:grid;grid-template-columns:repeat(3,540px);gap:28px 60px;margin-top:34px">{cells_}</div>',
    'The pattern follows the logo rule: on violet it goes tonal, everywhere else it uses one brand ink. Glow only on dark grounds.')

# --- 07 glow
g1 = A(420, 300, lit(px(150, 90, 120), L, 'g'), bg=CH)
g2 = A(420, 300, lit(px(150, 90, 120), V_LT, 'g'), bg=DEEP)
cardW, cardH = 420, 300
card = (f'<path d="{chamfer_rect(30, 20, 360, 250, 22)}" fill="{CARD}"/>' + brackets(360, 250, 10, '#ffffff33', 3, 16).replace('<path', '<path transform="translate(30 20)"')
        + underglow(30, 270, 338, L, 'ug1'))
g3 = A(cardW, cardH, card, bg=DEEP)
g4 = A(420, 300, drift(420, 300, 18, 'br', 1.0, V, L, 3, seed=2), bg=CH)
def gl(a, t, s): return f'<div>{img(a, w=405)}{label(t, s, True)}</div>'
add(CH, 'Glow: light means live', f'''<div style="display:grid;grid-template-columns:repeat(4,405px);gap:30px;margin-top:50px">
{gl(g1, 'Lime glow', 'For sparks, live states and Play moments.')}{gl(g2, 'Violet glow', 'For brand moments on near-black UI.')}
{gl(g3, 'Underglow', 'The card underline from the homepage: a 3px line that fades out at both ends.')}{gl(g4, 'Sparks in Drift', 'At most three lit pixels in a layout.')}</div>
<table class="spec" style="margin-top:60px;color:{MW}"><tr><th style="color:{L};border-color:{L}">Rule</th><th style="color:{L};border-color:{L}">Value</th></tr>
<tr><td>Grounds</td><td>Charcoal, UI deep, Electric Violet only. Never on Misty White, White or Lime.</td></tr>
<tr><td>Construction</td><td>Pixel at 100% + blur u/4 at 100% + blur u at 55%</td></tr>
<tr><td>Count</td><td>Max 3 lit pixels and 1 underglow per layout</td></tr>
<tr><td>Motion</td><td>Lit pixels may pulse (opacity 60–100%, 1.2 s) or travel one cell at a time. Never blink fast.</td></tr></table>''', dark=True)

# --- 08 library
tw, th = 400, 250
tiles = ''
lib_show = [('drift', CH, V, L), ('rush', V, V_LT, None), ('stair', CH, L, None), ('grid', DEEP, V, L), ('pad', MW, V, CH),
            ('scan', DEEP, V, L), ('level', V, V_LT, L), ('swap', L, V, CH), ('mega', MW, V, None)]
for name, g, p, l in lib_show:
    fn, desc, use = LIB[name]
    tiles += f'<div style="display:flex;gap:22px;align-items:center">{img(A(tw, th, fn(tw, th, g, p, l), bg=g), w=300, st="box-shadow:inset 0 0 0 1px #ddd")}<div><b style="font-size:24px;text-transform:capitalize">{name}{" · core" if name=="drift" else ""}</b><div style="font-size:16px;line-height:1.4;opacity:.75;margin-top:4px">{desc}</div><div style="font-size:15px;font-weight:700;color:{V};margin-top:6px">{use}</div></div></div>'
add('#fff', 'The library', f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:40px 50px;margin-top:44px">{tiles}</div>',
    'Nine patterns, one atom, one grid. Drift is the master. The rest are built on the same pixel, so any two can share a layout.')

# --- 09 sub-brand map
subs = [('HG World Signature', 'Preloaded consoles', 'drift', V, V_LT, L),
        ('HG Renew Certified', 'Pre-owned & open box', 'grid', CH, V, L),
        ('Console Doctor', 'Repair & care', 'pad', MW, V, CH),
        ('Game Refuel', 'New games on your console', 'level', CH, V, L),
        ('PicXL TVs', 'Our own screens', 'scan', DEEP, V, L),
        ('HG Retro & PlayBro', 'Own-brand hardware', 'mega', L, CH, None),
        ('Buyback & Exchange', 'Sell or upgrade', 'swap', V, V_LT, L),
        ('Drops & Launches', 'New launches, pre-orders', 'rush', CH, L, None)]
sb = ''
for n, s, pat, g, p, l in subs:
    a = A(420, 220, LIB[pat][0](420, 220, g, p, l), bg=g)
    sb += f'<div><div style="outline:1px solid #ddd;height:209px">{img(a, w=400)}</div><div style="margin-top:10px;font-size:21px;font-weight:800">{n}</div><div style="font-size:16px;opacity:.65">{s} · <b style="color:{V};opacity:1;text-transform:capitalize">{pat}</b></div></div>'
add(MW, 'Sub-brand library', f'<div style="display:grid;grid-template-columns:repeat(4,400px);gap:30px 44px;margin-top:36px">{sb}</div>',
    'Each service owns one pattern. The palette, the atom and the logo stay the same, so everything still reads as Happy Gaming World.')

# --- 10 space filler rules
def lay(w, h, body, bg): return A(w, h, body, bg)
L1 = lay(520, 320, drift(520, 320, 14, 'br', .9, V_LT, L, 1, seed=4) + f'<rect x="34" y="40" width="220" height="26" fill="{MW}"/><rect x="34" y="80" width="160" height="26" fill="{MW}"/><rect x="34" y="250" width="110" height="34" fill="{L}"/>', V)
L2 = lay(520, 320, drift(520, 320, 14, 'r', .55, V, None, 0, seed=4) + f'<rect x="34" y="40" width="240" height="26" fill="{CH}"/><rect x="34" y="80" width="200" height="14" fill="#bbb"/><rect x="34" y="104" width="180" height="14" fill="#bbb"/>', MW)
L3 = lay(520, 320, f'<path d="{chamfer_rect(60, 30, 400, 260, 26)}" fill="{CARD}"/>' + drift(520, 320, 12, 'tl', .6, V, L, 1, seed=8) + underglow(60, 290, 374, L, 'ug2'), DEEP)
L4 = lay(520, 320, drift(520, 320, 14, 'b', .45, CH, None, 0, seed=4) + f'<rect x="160" y="90" width="200" height="30" fill="{CH}"/><rect x="200" y="135" width="120" height="16" fill="{CH}" opacity=".5"/>', L)
def lr(a, t, s): return f'<div>{img(a, w=480)}<b style="display:block;font-size:22px;margin-top:12px">{t}</b><div style="font-size:16px;opacity:.7;line-height:1.4;max-width:500px">{s}</div></div>'
add('#fff', 'Patterns as space fillers', f'''<div style="display:flex;gap:70px;margin-top:40px"><div style="display:grid;grid-template-columns:480px 480px;gap:26px 40px">
{lr(L1, 'Corner', 'Default. Drift anchors to one corner and dissolves towards the content.')}{lr(L2, 'Edge', 'For text-heavy layouts. Drift runs along one edge, reaching no further than 1/3 of the width.')}
{lr(L3, 'Inside a card', 'The pattern bleeds out from behind a chamfer card and picks up its underglow.')}{lr(L4, 'Floor', 'For centred layouts and product shots. Drift rises from the bottom edge.')}</div>
<div style="flex:1"><table class="spec" style="min-width:0;font-size:19px"><tr><th>Rule</th><th>Value</th></tr>
<tr><td>Coverage</td><td>Up to 1/3 of the layout area</td></tr>
<tr><td>Clear zone</td><td>2 cells from any text, logo or price</td></tr>
<tr><td>One per layout</td><td>One pattern plus at most one secondary</td></tr>
<tr><td>Behind text</td><td>Only tonal (violet on violet) or at 12% opacity</td></tr>
<tr><td>Cell size</td><td>App/UI 8–12 px · Web banner 16–24 px · Social 1/40 of width · Print 4 mm min.</td></tr>
<tr><td>Never</td><td>Rotate, skew, outline-only on light grounds, or mix two inks</td></tr></table></div></div>''')

# --- 11 containers
cnt = (f'<clipPath id="cc"><path d="{chamfer_rect(20, 20, 300, 380, 26)}"/></clipPath><path d="{chamfer_rect(20, 20, 300, 380, 26)}" fill="{CARD}"/>'
       f'<g clip-path="url(#cc)"><g transform="translate(20 20)">{drift(300, 380, 12, "tr", .75, V, L, 1, seed=1)}</g></g>{underglow(20, 400, 280, L, "ug3")}'
       f'<text x="44" y="330" font-family="HG" font-weight="700" font-size="15" fill="{L}" letter-spacing="1">HG RENEW CERTIFIED</text>'
       f'<text x="44" y="362" font-family="HG" font-weight="700" font-size="24" fill="{MW}">PS5 Slim Disc</text>'
       f'<path d="{chamfer_rect(380, 300, 220, 64, 16)}" fill="{L}"/><text x="420" y="341" font-family="HG" font-weight="700" font-size="22" fill="{CH}">Add to cart</text>'
       f'<path d="{chamfer_rect(616, 300, 64, 64, 16)}" fill="{L}"/>'
       f'<path d="M380 160 L440 60 H780 L840 160Z" fill="{V}"/><g transform="translate(470 74)">{brackets(280, 72, 9, L, 3, 0)}</g>'
       f'<text x="610" y="124" text-anchor="middle" font-family="HG" font-weight="800" font-size="38" fill="{MW}">02 : 14 : 22</text>')
cntA = A(860, 440, cnt, bg=DEEP)
add(CH, 'Containers carry the same cut', f'''<div style="display:flex;gap:70px;margin-top:50px;align-items:flex-start">{img(cntA, w=1060)}
<div style="color:{MW};font-size:20px;line-height:1.5;max-width:560px"><p style="margin-top:0"><b style="color:{L}">Cards, buttons and tabs</b> are cut at the bottom-right by the same 45°. On cards the cut is 1/12 of the card width, on buttons 1/4 of the height. That is the chamfer pixel at a bigger scale.</p>
<p><b style="color:{L}">Patterns live inside containers</b>, clipped by the cut. They never sit on top of product photos.</p>
<p><b style="color:{L}">Brackets</b> frame live or timed content, such as the drop timer and certified badges.</p></div></div>''', dark=True)

# --- 12 in use: web
hero = A(1100, 520, drift(1100, 520, 22, 'br', .9, V_LT, L, 2, seed=7), bg=V)
deal = A(520, 520, rush(520, 520, 14, 7, 3, V, fade='r', reach=1.2), bg=CH)
pc = A(380, 520, f'<path d="{chamfer_rect(0, 0, 380, 520, 30)}" fill="{CARD}"/>' + gridglow(380, 300, 14, line='#ffffff', line_op=.07, fill=None, lit_col=L, lit_n=2, seed=9, fade='tr', reach=1.3) + underglow(0, 520, 350, L, 'ug4'), bg=DEEP)
add('#fff', 'In use · web', f'''<div style="display:flex;gap:30px;margin-top:40px">
<div style="position:relative;width:1100px;height:520px">{img(hero, w=1100)}
<div style="position:absolute;left:60px;top:56px;color:{MW}"><div style="font-size:18px;letter-spacing:1px;opacity:.85">HG WORLD SIGNATURE · PRELOADED</div><div style="font-size:66px;font-weight:800;line-height:1;margin-top:18px;letter-spacing:-2px">Skip the downloads.<br>Unbox. Plug in. Play.</div>
<div style="margin-top:40px;display:inline-block;background:{L};color:{CH};font-weight:800;font-size:22px;padding:18px 30px;clip-path:polygon(0 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%)">Shop preloaded</div></div>
<div style="position:absolute;left:60px;bottom:44px">{img(LOGO+'hgw-horizontal-violet-reverse.svg', h=56)}</div></div>
<div style="position:relative;width:380px;height:520px">{img(pc, w=380)}<div style="position:absolute;left:30px;top:320px;color:{MW}"><div style="font-size:15px;color:{L};letter-spacing:1px">HG RENEW CERTIFIED</div><div style="font-size:28px;font-weight:700;margin-top:6px">PS5 Slim Disc</div><div style="font-size:26px;font-weight:800;margin-top:14px">₹39,990</div></div></div></div>
<div style="display:flex;gap:30px;margin-top:30px;align-items:stretch"><div style="position:relative;width:1510px;height:250px;background:{CH};overflow:hidden">{img(A(1510, 250, rush(1510, 250, 14, 7, 3, V, fade='r', reach=.5), bg=CH), w=1510)}
<div style="position:absolute;left:50px;top:50px;color:{MW}"><div style="font-size:18px;color:{L};letter-spacing:1px">DROPS & LAUNCHES</div><div style="font-size:52px;font-weight:800;letter-spacing:-1.5px;margin-top:10px">GTA VI pre-orders are open</div></div></div></div>''')

# --- 13 in use: social, app, packaging
def post(body, g, tag, head, logo, cap=''):
    a = A(400, 500, body, bg=g)
    tc = CH if g in (L, MW) else MW
    return f'''<div style="flex:none;position:relative;width:320px;height:400px;outline:1px solid #ddd">{img(a, w=320)}<div style="position:absolute;left:28px;top:28px;right:28px;color:{tc}">
<div style="font-size:14px;letter-spacing:1px;font-weight:700;{'color:'+L if g in (CH, DEEP) else ''}">{tag}</div><div style="font-size:29px;font-weight:800;line-height:1.08;margin-top:8px;letter-spacing:-1px">{head}</div></div>
<div style="position:absolute;left:24px;bottom:22px">{img(LOGO+logo, h=34)}</div><div style="position:absolute;top:416px;font-size:16px;opacity:.7;width:320px">{cap}</div></div>'''
app = A(300, 600, gridglow(300, 600, 14, line='#ffffff', line_op=.06, fill=None, lit_col=L, lit_n=0, seed=1, fade='b', reach=1.1)
        + ''.join(lit(px(68 + k * 36, 470, 24), L, 'g') if k < 3 else f'<path fill="#ffffff22" d="{px(68+k*36,470,24)}"/>' for k in range(5)), bg=CH)
box = A(560, 500, f'<path d="M80 150L300 60L520 150V420L300 500L80 420Z" fill="{V}"/><path d="M80 150L300 240L520 150L300 60Z" fill="{V_LT}"/><path d="M300 240V500L520 420V150Z" fill="{V_DK}"/>'
      + f'<g transform="matrix(1 .409 0 1 80 150)">{drift(220, 270, 12, "br", 1.0, V_LT, None, 0, seed=4)}</g>'
      + f'<g transform="matrix(1 -.364 0 1 300 240)">{drift(220, 260, 12, "bl", 1.0, "#3a14b8", None, 0, seed=6)}</g>')
add(MW, 'In use · social, app, packaging', f'''<div style="display:flex;gap:28px;margin-top:120px;align-items:flex-start">
{post(pad(400, 500, 9, V, CH, fade='br', reach=.8), MW, 'CONSOLE DOCTOR', 'Point at the problem. We’ll do the rest.', 'hgw-horizontal-violet.svg', 'Social · Console Doctor · Pad')}
{post(levelup(400, 500, 16, V, L, step=.75, start=0, lo=.42), CH, 'GAME REFUEL', 'New games on the console you already own.', 'hgw-horizontal-charcoal-reverse.svg', 'Social · Game Refuel · Level')}
{post(scan(400, 500, 7, V, L, fade='br', reach=.75), DEEP, 'PICXL TVs', 'Big screens tuned for low-lag gaming.', 'hgw-horizontal-charcoal-reverse.svg', 'Social · PicXL TVs · Scan')}
<div style="flex:none;position:relative;width:270px;height:540px;border-radius:36px;overflow:hidden;box-shadow:0 0 0 10px #111">{img(app, w=270)}<div style="position:absolute;left:0;right:0;top:190px;display:flex;justify-content:center">{img('../icons/app-icon-violet.svg', w=100)}</div><div style="position:absolute;left:0;right:0;top:466px;text-align:center;color:{MW};font-size:13px;opacity:.7">Loading your games</div></div>
<div style="width:380px;flex:none">{img(box, w=380)}<div class="cap" style="font-size:16px">Shipping box: Drift wraps the corner of the box, so the 45° front meets the box edge.</div></div></div>''')

# --- 14 specs
add('#fff', 'Specs and files', f'''<div style="display:flex;gap:80px;margin-top:40px"><table class="spec"><tr><th>Token</th><th>Value</th></tr>
<tr><td>pixel.u</td><td>Base unit (cell size)</td></tr><tr><td>pixel.cut</td><td>u / 4, at 45°, bottom-right</td></tr>
<tr><td>pixel.gap</td><td>u / 8</td></tr><tr><td>mega</td><td>2 × 2 cells, cut (2u + gap) / 4</td></tr>
<tr><td>bar.cut</td><td>bar height / 4</td></tr><tr><td>glow</td><td>blur u/4 @100% + blur u @55%</td></tr>
<tr><td>underglow</td><td>3 px, Lime, 0 → 100% → 0 across</td></tr><tr><td>card.cut</td><td>≈ width / 12 · button.cut = height / 4</td></tr>
<tr><td>Tonal violet</td><td>{V_LT} (pixels on violet)</td></tr><tr><td>UI deep</td><td>{DEEP} · card {CARD}</td></tr></table>
<div style="font-size:20px;line-height:1.7"><b style="font-size:24px">kit/patterns/svg/</b><br>
hgw-pattern-[name]-[ground]-[format].svg<br><span style="opacity:.65">name: drift · rush · stair · grid · pad · scan · level · swap · mega<br>ground: violet · charcoal · misty · lime · deep · white<br>format: landscape 1920×1080 · square 1080 · portrait 1080×1350</span><br><br>
hgw-pattern-[name]-transparent.svg <span style="opacity:.65">· pattern only, for designers</span><br>
hgw-pattern-drift-anchor-[br·bl·tr·tl·r·b]-[ground].svg<br>hgw-pattern-atom.svg<br><br>
<b style="font-size:24px">work/patlib.py</b><br><span style="opacity:.65">The generator. Change u, the anchor, reach and seed to make new fillers that follow the rules.</span></div></div>''')

out = [s.replace('FOOT', f'Happy Gaming World · Pattern System · {i+1:02d}') for i, s in enumerate(slides)]
open(ROOT + '/hgw-pattern-system.html', 'w').write(
    f'<!doctype html><html><head><meta charset="utf-8"><title>Happy Gaming World — Pattern System</title><style>{FONT}</style></head><body>{"".join(out)}</body></html>')
print('slides', len(slides))
