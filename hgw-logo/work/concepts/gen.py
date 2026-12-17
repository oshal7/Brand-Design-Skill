"""Builds the HGW pattern-concepts canvas: assets + .dc.html artboards + canvas.json.
Assets are referenced as @@name@@ tokens; finalize.py swaps in uploaded /_blob urls."""
import os, sys, json, shutil, datetime, random
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from newpat import *
import patlib as PL

S = '/tmp/claude-0/s/658874784539/scratchpad/cv'
AS, PR = f'{S}/assets', f'{S}/build/project'
for d in (AS, PR):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
KIT = '/home/user/Brand-Design-Skill/hgw-logo/kit'
assets = []


import base64
_FD = '<style>' + ''.join(f"@font-face{{font-family:HG;font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f'/home/user/Brand-Design-Skill/hgw-logo/kit/guidelines/fonts/HostGrotesk-{w}.ttf','rb').read()).decode()})}}" for w in (700,)) + '</style>'


def A(name, w, h, body, bg=None, defs=''):
    if '<text' in body: defs += _FD
    open(f'{AS}/{name}.svg', 'w').write(doc(w, h, body, bg, defs)); assets.append(f'{name}.svg'); return f'@@{name}.svg@@'


def F(name, src):
    shutil.copy(src, f'{AS}/{name}'); assets.append(name); return f'@@{name}@@'


for wt in (400, 700, 800): F(f'hg{wt}.ttf', f'{KIT}/guidelines/fonts/HostGrotesk-{wt}.ttf')
for n in ['ticker', 'footer', 'deals', 'scoop', 'leader', 'category', 'rank', 'timer', 'hero']:
    F(f'src_{n}.png', f'{S}/src/{n}.png')
F('src_buttons.png', f'{KIT}/patterns/ref/ui-chamfer-buttons.png'); F('src_underglow.png', f'{KIT}/patterns/ref/ui-card-underglow.png')
F('logo_symbol.png', f'{KIT}/png/hgw-symbol-charcoal.png')
LOGO = {k: F(f'logo_{k}.svg', f'{KIT}/svg/hgw-{k}.svg') for k in
        ['horizontal-violet-reverse', 'horizontal-charcoal-reverse', 'horizontal-violet', 'horizontal-charcoal', 'symbol-violet-reverse', 'symbol-charcoal-reverse']}
STAR = {n: A(f'star_{n}', 40, 40, f'<path d="M20 2L24 14L37 13L27 21L32 34L20 27L8 34L13 21L3 13L16 14Z" fill="{c}"/>') for n, c in [('lime', L), ('violet', V), ('white', MW), ('char', CH)]}

# ------------------------------------------------------------------ board template
FONTCSS = ''.join(f'@font-face{{font-family:HG;font-weight:{w};src:url(@@hg{w}.ttf@@)}}' for w in (400, 700, 800))
BW, BH = 1600, 900
boards = {}; order = []; notes = {}


def board(fname, title, bg, body, dark=False, x=0, y=0):
    col = MW if dark else CH
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
{FONTCSS}
body{{margin:0}}
</style>
</helmet>
<div style="width: {BW}px; height: {BH}px; box-sizing: border-box; position: relative; overflow: hidden; background: {bg}; color: {col}; font-family: HG, Helvetica, Arial, sans-serif">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{BW},"height":{BH}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>'''
    open(f'{PR}/{fname}', 'w').write(html)
    boards[fname] = {'x': x, 'y': y, 'w': BW, 'h': BH, 'title': title}; order.append(fname)


def img(src, w=None, h=None, st=''):
    sz = (f'width: {w}px; ' if w else '') + (f'height: {h}px; ' if h else '')
    return f'<img src="{src}" alt="" style="display: block; {sz}{st}">'


def head(kicker, title, lead='', dark=False, kc=None):
    kc = kc or (L if dark else V); tc = MW if dark else V
    ld = f'<p style="margin: 14px 0 0; font-size: 20px; line-height: 1.45; max-width: 1100px; opacity: .8">{lead}</p>' if lead else ''
    return (f'<div style="position: absolute; left: 72px; top: 56px; right: 72px">'
            f'<div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {kc}">{kicker}</div>'
            f'<h1 style="margin: 10px 0 0; font-size: 52px; line-height: 1.05; font-weight: 800; letter-spacing: -1.5px; color: {tc}">{title}</h1>{ld}</div>')


def foot(t, dark=False):
    return f'<div style="position: absolute; left: 72px; bottom: 30px; font-size: 13px; opacity: .5">{t}</div>'


def lab(t, s, dark=False):
    return (f'<div style="margin-top: 10px; font-size: 19px; font-weight: 700">{t}</div>'
            f'<div style="margin-top: 3px; font-size: 14px; line-height: 1.4; opacity: .7">{s}</div>')


def tile(src, w, h, t, s, border=True):
    b = 'outline: 1px solid rgba(0,0,0,.12); ' if border else ''
    return f'<div style="width: {w}px">{img(src, w, h, b)}{lab(t, s)}</div>'


def grid(items, cols, top, gap=28, left=72):
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; display: grid; '
            f'grid-template-columns: repeat({cols}, minmax(0, max-content)); gap: {gap}px">{"".join(items)}</div>')


GROUNDS6 = [('Violet', V, V_LT, L), ('Charcoal', CH, V, L), ('UI deep', DEEP, V, L), ('Misty White', MW, V, CH), ('Lime', L, CH, V), ('White', '#FFFFFF', V, CH)]
CATLINE = {'Consoles': 'Preloaded, new and pre-owned consoles', 'Games': 'Discs, digital codes and Game Refuel',
           'Handhelds': 'Handhelds and PC handhelds', 'Controllers': 'Pads and multi-device controllers',
           'VR & Sim': 'Headsets, wheels and rigs', 'PicXL TVs': 'Our own gaming TVs and displays',
           'Retro': 'HG Retro and PlayBro', 'Accessories': 'Headsets, audio and add-ons'}

# ------------------------------------------------------------------ concept definitions
C = []


def concept(**k): C.append(k)


# ============ 01 Chamfer Pixel (retained)
LIBP = {'drift': lambda w, h, g, p, l: PL.drift(w, h, max(12, w // 40), 'br', 1.0, p, l, 3, seed=7),
        'rush': lambda w, h, g, p, l: PL.rush(w, h, max(10, w // 50), 7, 3, p, fade='r', reach=1.3),
        'stair': lambda w, h, g, p, l: PL.stair(w, h, max(10, w // 50), 5, 2, p, fade='tr', reach=1.6),
        'grid': lambda w, h, g, p, l: PL.gridglow(w, h, max(12, w // 40), line='#ffffff' if g in DARK else CH, fill=p, fill_p=.05, lit_col=l or V, fade='br', reach=1.4),
        'pad': lambda w, h, g, p, l: PL.pad(w, h, max(8, w // 60), p, l or CH, lit_col=l if g in DARK else None, fade='br', reach=1.7),
        'scan': lambda w, h, g, p, l: PL.scan(w, h, max(6, w // 80), p, l or V, fade='l', reach=1.3),
        'level': lambda w, h, g, p, l: PL.levelup(w, h, max(10, w // 44), p, l or V, step=.75, start=1),
        'swap': lambda w, h, g, p, l: PL.swap(w, h, max(10, w // 50), p, l or CH),
        'mega': lambda w, h, g, p, l: PL.drift(w, h, max(24, w // 16), 'br', 1.3, p, l, 1, seed=3)}
LIBD = {'drift': ('Drift · core', 'Pixels dissolve from a corner along a 45° front.'), 'rush': ('Rush', 'Pixel chevrons pointing like the play button.'),
        'stair': ('Stair', '45° stepped bands.'), 'grid': ('Grid', 'Outline grid with lit pixels.'), 'pad': ('Pad', 'D-pad and face buttons as pixels.'),
        'scan': ('Scan', 'Pixels merge into scanlines.'), 'level': ('Level', 'Rising columns, lit tops.'), 'swap': ('Swap', 'Opposing chevrons.'),
        'mega': ('Mega', 'Drift at 3×, chunky 8-bit.')}


def c1():
    n = 'c1'; out = {}
    out['cover'] = A(f'{n}_cover', BW, BH, PL.drift(BW, BH, 34, 'br', .85, V_LT, L, 3, seed=7), V)
    out['atom'] = A(f'{n}_atom', 700, 520, f'<path d="{px(80, 60, 340)}" fill="{V}"/>' +
                    f'<path d="M{80+255} {60+340}V{60+390}M{80+340} {60+255}H{80+390}" stroke="{CH}" stroke-width="2" stroke-dasharray="6 6"/>'
                    + ''.join(f'<path d="{px(470 + (k%2)*96, 70 + (k//2)*96, 84)}" fill="{V}"/>' for k in range(4))
                    + lit(px(470, 300, 84), L) + lit(px(566, 300, 84), V_LT), CH if False else None)
    out['pix'] = A(f'{n}_pix', 380, 260, ''.join(f'<rect x="{x*56+30}" y="{y*56+20}" width="48" height="48" fill="{V}"/>' for x, y in [(0,0),(2,0),(1,1),(3,1),(0,2),(2,2),(4,0),(5,1),(4,3),(1,3)]), '#FFFFFF')
    lib = []
    for k, (g, p, l) in zip(LIBP, [(CH, V, L), (V, V_LT, None), (CH, L, None), (DEEP, V, L), (MW, V, CH), (DEEP, V, L), (V, V_LT, L), (L, V, CH), (MW, V, None)]):
        lib.append((A(f'{n}_lib_{k}', 460, 150, LIBP[k](460, 150, g, p, l), g), *LIBD[k]))
    out['lib'] = lib
    svc = [('HG World Signature', 'Preloaded consoles', 'drift', V, V_LT, L), ('HG Renew Certified', 'Pre-owned & open box', 'grid', CH, V, L),
           ('Console Doctor', 'Repair & care', 'pad', MW, V, CH), ('Game Refuel', 'New games on your console', 'level', CH, V, L),
           ('PicXL TVs', 'Our own screens', 'scan', DEEP, V, L), ('HG Retro & PlayBro', 'Own-brand hardware', 'mega', L, CH, None),
           ('Buyback & Exchange', 'Sell or upgrade', 'swap', V, V_LT, L), ('Drops & Launches', 'New launches, pre-orders', 'rush', CH, L, None)]
    out['svc'] = [(A(f'{n}_svc{i}', 340, 190, LIBP[k](340, 190, g, p, l), g), t, f'{s} · {k.title()}') for i, (t, s, k, g, p, l) in enumerate(svc)]
    pm = {'Consoles': ('drift', V, V_LT, L), 'Games': ('stair', CH, V, None), 'Handhelds': ('rush', DEEP, V, None), 'Controllers': ('pad', MW, V, CH),
          'VR & Sim': ('grid', DEEP, V, L), 'PicXL TVs': ('scan', DEEP, V, L), 'Retro': ('mega', L, CH, None), 'Accessories': ('level', CH, V, L)}
    out['prod'] = [(A(f'{n}_p{i}', 340, 190, LIBP[k](340, 190, g, p, l) + place(cat, 300, 150, 52, 0, mode='line', ink=MW if g in DARK else CH, sw=6), g), cat, f'{CATLINE[cat]} · {k.title()}') for i, (cat, (k, g, p, l)) in enumerate(pm.items())]
    out['hero'] = A(f'{n}_hero', 1000, 440, PL.drift(1000, 440, 22, 'br', .9, V_LT, L, 2, seed=7), V)
    out['card'] = A(f'{n}_card', 400, 440, f'<path d="M0 0H400V404L364 440H0Z" fill="{CARD}"/>' + PL.gridglow(400, 260, 14, line='#ffffff', line_op=.07, lit_col=L, lit_n=2, seed=9, fade='tr', reach=1.3) + PL.underglow(0, 440, 370, L, 'ug4'), DEEP)
    out['strip'] = A(f'{n}_strip', 1456, 200, PL.rush(1456, 200, 14, 7, 3, V, fade='r', reach=.5), CH)
    return out


concept(num='01', key='c1', name='Chamfer Pixel', src='Homepage UI + first pixel study', status='Explored · retained',
        line='One pixel, one angle, one glow. Drift is the core.', build=c1)


# ============ 02 Shoulder line
def c2():
    n = 'c2'; o = {}
    o['cover'] = A(f'{n}_cover', BW, BH, sh_stack(BW, 440, CH, V, L, seed=4, gap=34), CH)
    o['rule'] = A(f'{n}_rule', 900, 520,
                  f'<path d="{shoulder(900, 380, [(300, 600, 160)])}" fill="none" stroke="{V}" stroke-width="6"/>'
                  f'<g stroke="{CH}" stroke-width="2" stroke-dasharray="6 6" fill="none"><path d="M76 380H824"/><path d="M76 220H824"/><path d="M76 380V220"/><path d="M300 470V200M600 470V200M76 470V380"/></g>'
                  f'<g font-family="HG" font-size="22" font-weight="700" fill="{CH}"><text x="96" y="300" text-anchor="start">rise</text><text x="96" y="326">= n × u</text><text x="120" y="500">shoulder = 1.4 × rise</text><text x="380" y="190">plateau ≥ 2 × rise</text></g>')
    lib = [('Tab', 'The line lifts to hold one thing: a timer, a price, a title.', sh_tab, DEEP),
           ('Skyline', 'Filled plateaus, like a level map or an equaliser.', sh_skyline, CH),
           ('Terrain', 'Stacked contour lines. The default space filler.', sh_stack, CH),
           ('Pulse', 'A live signal for drops, streams and countdowns.', sh_pulse, DEEP),
           ('Scoop', 'A section edge that dips to offer a button.', sh_scoop, MW),
           ('Level steps', 'Lines that climb: progress, upgrades, rewards.', sh_steps, V)]
    o['lib'] = [(A(f'{n}_lib{i}', 480, 250, fn(480, 250), g), t, s) for i, (t, s, fn, g) in enumerate(lib)]
    o['cw'] = [(A(f'{n}_cw{i}', 480, 250, sh_stack(480, 250, g, p, l, seed=4), g), t, s) for i, (t, g, p, l, s) in enumerate(
        [('Violet', V, V_LT, L, 'Tonal lines, one lime line'), ('Charcoal', CH, V, L, 'Violet lines, lime live line'), ('UI deep', DEEP, V, L, 'Website surfaces'),
         ('Misty White', MW, V, CH, 'Violet lines, charcoal accent'), ('Lime', L, CH, V, 'Charcoal lines'), ('White', '#FFFFFF', V, CH, 'Violet lines')])]
    o['prod'] = [(A(f'{n}_p{i}', 340, 190, sh_product(340, 190, cat) + place(cat, 300, 34, 40, 0, mode='line', ink=MW, sw=7), CH), cat, CATLINE[cat]) for i, cat in enumerate(CATS)]
    o['hero'] = A(f'{n}_hero', 1000, 440, sh_stack(1000, 440, CH, V, L, seed=8, gap=440 / 14).replace('<path', '<path opacity=".9"', 0), CH)
    o['card'] = A(f'{n}_card', 400, 440, sh_tab(400, 440, DEEP, L), DEEP)
    o['strip'] = A(f'{n}_strip', 1456, 200, sh_pulse(1456, 200), DEEP)
    return o


concept(num='02', key='c2', name='Shoulder Line', src='Homepage: drop-timer tab, sell-back section edge', status='New',
        line='One line that rises to hold what matters, and dips to offer it.', build=c2)


# ============ 03 Signal halo
def c3():
    n = 'c3'; o = {}
    o['cover'] = A(f'{n}_cover', BW, BH, ha_rings(BW, BH, BW * .7, BH * .55, BH * .1, 10, V_LT, L), DEEP)
    o['rule'] = A(f'{n}_rule', 900, 520, ha_rings(900, 520, 450, 260, 70, 4, V, L, glow=False) +
                  f'<path d="M{450-70} {260-70}H{450-70+70*.58}" stroke="{CH}" stroke-width="3"/>'
                  f'<g font-family="HG" font-size="22" font-weight="700" fill="{CH}"><text x="560" y="120">rings grow × 1.55</text><text x="90" y="160">chamfer = 0.58 r</text><text x="340" y="480">ring 2 = lime, the live ring</text></g>'
                  + place('Consoles', 450, 260, 70, 0, mode='line', ink=CH, sw=6))
    lib = [('Burst', 'Octagon rings from a glowing core.', lambda w, h: ha_rings(w, h), DEEP),
           ('Radar', 'Dashed rings: searching, loading, pairing.', lambda w, h: ha_rings(w, h, dash='10 8', uid='rd'), DEEP),
           ('Sweep', 'A lime beam crosses the rings, like the deals card light.', ha_sweep, DEEP),
           ('Stage', 'A floor halo and spotlight for product shots.', ha_spot, DEEP),
           ('Echo', 'Rings that trail down-right, like the logo’s depth.', ha_echo, V),
           ('Field', 'Small rings as texture, a few switched on.', ha_field, CH)]
    o['lib'] = [(A(f'{n}_lib{i}', 480, 250, fn(480, 250), g), t, s) for i, (t, s, fn, g) in enumerate(lib)]
    o['cw'] = [(A(f'{n}_cw{i}', 480, 250, ha_rings(480, 250, col=p, hi=l, glow=g in DARK, uid=f'cw{i}'), g), t, s) for i, (t, g, p, l, s) in enumerate(
        [('Violet', V, V_LT, L, 'Tonal rings, lime live ring'), ('Charcoal', CH, V_LT, L, 'Glow core on'), ('UI deep', DEEP, V_LT, L, 'Website surfaces'),
         ('Misty White', MW, V, CH, 'No glow, line only'), ('Lime', L, CH, V, 'Charcoal rings'), ('White', '#FFFFFF', V, CH, 'No glow, line only')])]
    o['prod'] = [(A(f'{n}_p{i}', 340, 190, ha_product(340, 190, cat) + place(cat, 170, 95, 58, 0, mode='line', ink=MW, sw=6), DEEP), cat, CATLINE[cat]) for i, cat in enumerate(CATS)]
    o['hero'] = A(f'{n}_hero', 1000, 440, ha_rings(1000, 440, 760, 230, 50, 9, V_LT, L, uid='hh') + place('Consoles', 760, 230, 120, 0, mode='sticker', sw=6, depth=7), DEEP)
    o['card'] = A(f'{n}_card', 400, 440, ha_spot(400, 440) + place('Handhelds', 200, 150, 150, 0, sw=6, depth=7), DEEP)
    o['strip'] = A(f'{n}_strip', 1456, 200, ha_rings(1456, 200, 1180, 100, 26, 12, V_LT, L, 1.8, 1, uid='hs') + place('PicXL TVs', 1180, 100, 90, 0, mode='line', ink=MW, sw=6), DEEP)
    return o


concept(num='03', key='c3', name='Signal Halo', src='Homepage: violet ring around the screen, hero floor glow, deals-card beam', status='New',
        line='Every product gets a stage: chamfered rings of light around it.', build=c3)


# ============ 04 Rank tiles
def c4():
    n = 'c4'; o = {}
    o['cover'] = A(f'{n}_cover', BW, BH, '<g transform="translate(0 900) scale(1 -1)">' + rk_drift(BW, BH, V, V, L, BH / 9) + '</g>', CH)
    a = 120; Pp = a * 2.414
    o['rule'] = A(f'{n}_rule', 900, 520, '<g transform="translate(10 40) scale(.6)">' + rk_outline(900, 520, '#c9c9cf', a, 2).replace('<path', '<path transform="translate(150 140)"', 1) +
                  f'<path d="{oct(150+Pp, 140+Pp*0, Pp/2, Pp/2, a/1.414)}" fill="{V}" transform="translate(0 {Pp*.5})"/></g>'
                  f'<rect x="540" y="0" width="360" height="520" fill="#FFFFFF"/><path d="M540 20V500" stroke="#e2e2e6" stroke-width="2"/><g font-family="HG" font-size="22" font-weight="700" fill="{CH}"><text x="580" y="250">octagon + diamond,</text><text x="580" y="280">same side a</text><text x="580" y="330">spacing = a(1 + √2)</text><text x="580" y="380">filled = earned</text><text x="580" y="410">outline = locked · lime = lit</text></g>')
    lib = [('Board', 'The 4.8.8 tiling as a quiet game board.', lambda w, h: rk_outline(w, h), MW),
           ('Checker', 'Two tones and lime points. Loud, for events.', lambda w, h: rk_checker(w, h), V),
           ('Earned', 'Tiles fill up from a corner: the core space filler.', lambda w, h: rk_drift(w, h), CH),
           ('Unlocked', 'Locked outlines, a few lit points.', lambda w, h: rk_unlocked(w, h), DEEP),
           ('Medal', 'One badge for rank 1, best sellers, top picks.', lambda w, h: rk_medal(w, h), CH),
           ('Split', 'A 45° cut through the board.', lambda w, h: rk_shatter(w, h), MW)]
    o['lib'] = [(A(f'{n}_lib{i}', 480, 250, fn(480, 250), g), t, s) for i, (t, s, fn, g) in enumerate(lib)]
    o['cw'] = [(A(f'{n}_cw{i}', 480, 250, rk_drift(480, 250, p, p, l), g), t, s) for i, (t, g, p, l, s) in enumerate(
        [('Violet', V, V_LT, L, 'Tonal tiles, lime points'), ('Charcoal', CH, V, L, 'Violet tiles, lime points'), ('UI deep', DEEP, V, L, 'Website surfaces'),
         ('Misty White', MW, V, CH, 'Violet tiles, charcoal points'), ('Lime', L, CH, V, 'Charcoal tiles'), ('White', '#FFFFFF', V, L, 'Violet tiles')])]
    prod = []
    for i, cat in enumerate(CATS):
        b = rk_outline(340, 190, V, 190 / 6, 1.5) + f'<path d="{oct(170, 95, 70, 70)}" fill="{V}"/><path d="{oct(170, 95, 58, 58)}" fill="{CH}"/>' + place(cat, 170, 95, 70, 0, mode='line', ink=L, sw=7)
        prod.append((A(f'{n}_p{i}', 340, 190, b, CH), cat, CATLINE[cat]))
    o['prod'] = prod
    o['hero'] = A(f'{n}_hero', 1000, 440, rk_drift(1000, 440, V, V, L, 440 / 8, seed=5), CH)
    o['card'] = A(f'{n}_card', 400, 440, '<g transform="translate(60 -30) scale(.7)">' + rk_medal(400, 440) + '</g>', CH)
    o['strip'] = A(f'{n}_strip', 1456, 200, rk_unlocked(1456, 200, V, L, 200 / 4), DEEP)
    return o


concept(num='04', key='c4', name='Rank Tiles', src='Homepage: rank badges, leaderboard, unlocked promise cards', status='New',
        line='Achievement unlocked: octagons and diamonds that tile like a game board.', build=c4)


# ============ 05 Ticker type (HTML-built)
def tape(text, bg, fg, star, fs=28, rot=0, w=2000, top=0, left=-100):
    item = f'<span style="display: inline-flex; align-items: center; gap: {fs*.55:.0f}px; margin-right: {fs*.55:.0f}px">{text}{img(star, fs*.8, fs*.8, "display: inline-block")}</span>'
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {w}px; height: {fs*2.2:.0f}px; background: {bg}; color: {fg}; '
            f'transform: rotate({rot}deg); display: flex; align-items: center; white-space: nowrap; overflow: hidden; '
            f'font-size: {fs}px; font-weight: 800; letter-spacing: .5px; padding-left: 20px">{item*12}</div>')


def c5():
    n = 'c5'; o = {}
    o['wout'] = A(f'{n}_wout_v', 740, 290, word_outline(V_LT, 2.5), None)
    o['wout_c'] = A(f'{n}_wout_c', 740, 290, word_outline(V, 2.5), None)
    o['wsolid'] = A(f'{n}_wsolid', 740, 290, f'<path d="{WJ["word"]}" fill="{MW}"/>', None)
    o['hgw_l'] = F('c5_hgw_violet.svg', f'{KIT}/svg/hgw-hgw-letters-violet.svg')
    o['hgw_w'] = F('c5_hgw_white.svg', f'{KIT}/svg/hgw-hgw-letters-white.svg')
    return o


concept(num='05', key='c5', name='Ticker Type', src='Homepage: trust ticker, giant footer wordmark, light + bold headlines', status='New',
        line='Say it on repeat: real words become tape, bands and texture.', build=c5)


# ============ 06 Sticker glyphs
def c6():
    n = 'c6'; o = {}
    o['cover'] = A(f'{n}_cover', BW, BH, st_scatter(BW, BH, 11, BH * .2, region=lambda u, v, r: u + v * .6 > .95 + r.uniform(-.1, .1)), V)
    o['rule'] = A(f'{n}_rule', 900, 520, place('dpad', 170, 250, 220, 0, sw=7, depth=9) + place('buttons', 450, 250, 220, 0, sw=7, depth=9) + place('Controllers', 730, 250, 220, -10, sw=7, depth=9) +
                  f'<g font-family="HG" font-size="20" font-weight="700" fill="{CH}"><text x="70" y="430">outline 7 / 100</text><text x="350" y="430">extrude 9, down-right</text><text x="640" y="430">tilt −10° to +12°</text></g>')
    lib = [('Sticker bomb', 'Overlapping stickers, like a laptop lid.', lambda w, h: st_scatter(w, h, 7), V),
           ('Parade', 'D-pad and buttons in step. Calm and ordered.', lambda w, h: st_grid(w, h), L),
           ('Line wallpaper', 'Tonal outline icons, safe behind text.', lambda w, h: st_grid(w, h, names=CATS, s=58, mode='line', ink=V_LT, rot=0, gapf=1.6), V),
           ('Super-crop', 'One giant glyph off the edge.', lambda w, h: st_crop(w, h), V),
           ('Toy pile', 'Stickers heaped on the floor of a layout.', lambda w, h: st_pile(w, h), MW),
           ('Mono stamp', 'One ink, for print, tape and boxes.', lambda w, h: st_scatter(w, h, 4, mode='mono', ink=CH, face=L), L)]
    o['lib'] = [(A(f'{n}_lib{i}', 480, 250, fn(480, 250), g), t, s) for i, (t, s, fn, g) in enumerate(lib)]
    o['cw'] = [(A(f'{n}_cw{i}', 480, 250, st_grid(480, 250, face=f, ink=k, s=62), g), t, s) for i, (t, g, f, k, s) in enumerate(
        [('Violet', V, MW, INK, 'Classic stickers'), ('Charcoal', CH, MW, '#0d0d0f', 'Stickers on dark'), ('Violet ink', MW, MW, V, 'Violet colourway, like the logo'),
         ('Lime', L, MW, INK, 'Classic stickers'), ('Tonal', V, V_LT, V_DK, 'Violet on violet'), ('White', '#FFFFFF', MW, V, 'Violet colourway')])]
    o['prod'] = [(A(f'{n}_p{i}', 340, 190, st_grid(340, 190, names=(cat,), s=40, mode='line', ink=V_LT, rot=0, gapf=1.7) + place(cat, 170, 95, 120, -8, sw=7, depth=8), V), cat, CATLINE[cat]) for i, cat in enumerate(CATS)]
    o['hero'] = A(f'{n}_hero', 1000, 440, st_scatter(1000, 440, 5, 120, region=lambda u, v, r: u > .52 + r.uniform(-.06, .06)), V)
    o['card'] = A(f'{n}_card', 400, 440, st_grid(400, 440, names=('Controllers',), s=56, mode='line', ink=V_LT, rot=0, gapf=1.7) + place('Controllers', 200, 160, 200, -10, sw=6, depth=9), V)
    o['strip'] = A(f'{n}_strip', 1456, 200, st_scatter(1456, 200, 9, 90, region=lambda u, v, r: u > .5), L)
    return o


concept(num='06', key='c6', name='Sticker Glyphs', src='Logo: thick outline, Misty face, 3D extrude, D-pad, buttons, curls', status='New',
        line='Draw everything the way the logo is drawn: a sticker family for every product.', build=c6)


# ============ 07 69 Flip
def c7():
    n = 'c7'; o = {}
    sd = symdefs(); sdv = symdefs(V_DK, V_LT, uid='t')
    o['cover'] = A(f'{n}_cover', BW, BH, fl_echo(BW, BH, (V, MW), x=BW * .74, y=BH * .42, s=BH / 420, n=5, ring=22), V)
    o['rule'] = A(f'{n}_rule', 900, 520, use(250, 260, .9) + use(650, 260, .9, 180) +
                  f'<path d="M400 260H500" stroke="{CH}" stroke-width="3" marker-end=""/><path d="M488 250L500 260L488 270" fill="none" stroke="{CH}" stroke-width="3"/>'
                  f'<g font-family="HG" font-size="22" font-weight="700" fill="{CH}"><text x="190" y="470">0°: 6 9</text><text x="560" y="470">180°: still 6 9</text></g>', None, sd)
    lib = [('Flip wall', 'Rows alternate 0° and 180°. It still reads 69.', lambda w, h: fl_wall(w, h), V, sd),
           ('Pinwheel', 'Four turns around a point: four players.', lambda w, h: fl_pin(w, h, h / 600), MW, sd),
           ('Echo', 'Keylines ripple out from the symbol.', lambda w, h: fl_echo(w, h), V, ''),
           ('Super-crop', 'The symbol huge, cropped by the frame.', lambda w, h: fl_crop(w, h), L, sd),
           ('Smiles', 'The tails of the 6 and 9 are smiles.', lambda w, h: fl_smiles(w, h), V, ''),
           ('Tonal wall', 'Violet on violet, safe behind text.', lambda w, h: fl_wall(w, h, uid='t'), V, sdv)]
    o['lib'] = [(A(f'{n}_lib{i}', 480, 250, fn(480, 250), g, d), t, s) for i, (t, s, fn, g, d) in enumerate(lib)]
    cw = []
    for i, (t, g, ink, face, s) in enumerate([('Violet', V, INK, MW, 'Classic symbol'), ('Charcoal', CH, '#0d0d0f', MW, 'Charcoal on charcoal, Misty faces'),
                                              ('Violet colourway', MW, V, MW, 'Violet ink'), ('Lime', L, INK, MW, 'Classic symbol'),
                                              ('Tonal violet', V, V_DK, V_LT, 'Low contrast, behind text'), ('Mono white', V, MW, V, 'One colour')]):
        cw.append((A(f'{n}_cw{i}', 480, 250, fl_wall(480, 250), g, symdefs(ink, face)), t, s))
    o['cw'] = cw
    prod = []
    for i, cat in enumerate(CATS):
        b = ''; s = .16; dx, dy = SYM_W * s * 1.3, SYM_H * s * 1.3
        for j in range(5):
            for k in range(8):
                x, y = k * dx + (dx / 2 if j % 2 else 0), j * dy
                b += use(x, y, s, 180 if (j + k) % 2 else 0) if (j + k) % 3 else place(cat, x, y, 44, -8, sw=7, depth=6)
        prod.append((A(f'{n}_p{i}', 340, 190, b, V, sd), cat, CATLINE[cat]))
    o['prod'] = prod
    o['hero'] = A(f'{n}_hero', 1000, 440, fl_echo(1000, 440, (V, V_LT), x=790, y=230, s=1.05, n=6, ring=22), V)
    o['card'] = A(f'{n}_card', 400, 440, fl_smiles(400, 440, L, 60), CH)
    o['strip'] = A(f'{n}_strip', 1456, 200, fl_wall(1456, 200, .3, 't'), V, sdv)
    return o


concept(num='07', key='c7', name='69 Flip', src='Logo: the 6 and 9 pads, 180° symmetry, smiling tails', status='New',
        line='Turn it around and it is still us. The symbol becomes the pattern.', build=c7)

# ------------------------------------------------------------------ narrative copy per concept
COPY = {
 'c2': dict(saw=('src_timer.png', 'Drop-timer tab'), saw2=('src_scoop.png', 'Sell-back section edge'),
            what='The page edge is never just a straight line. It lifts in a soft 45° shoulder to hold the drop timer, and dips to hold the sell-back button.',
            mean='A shoulder line is a stage, a level map, a heartbeat. Whatever sits on the plateau is the thing that matters right now.',
            own='No other electronics retailer draws with a single rising line. It works as a frame, a divider, a texture and a motion path.',
            rules=['One continuous line, never broken', 'Rise in whole units; shoulder = 1.4 × rise, eased', 'A plateau is at least 2 × its rise', 'Lime when live, violet when calm', 'Stacked lines = terrain, the default filler'],
            hero=('DROPS & LAUNCHES', 'Global launches.<br>Landing here first.', 'View all drops'), card=('NEXT DROP', '02 : 14 : 22', 'Notify me'),
            strip=('LIVE', 'Until the next drop opens · Pre-orders for GTA VI are open')),
 'c3': dict(saw=('src_deals.png', 'Deals card: beam of light'), saw2=('src_hero.png', 'Hero: floor glow under the product'),
            what='Products never sit on a flat ground. They glow from behind, stand in a pool of light, or get crossed by a beam.',
            mean='A halo is power-on, pairing, a spotlight on stage. Drawing the rings as octagons ties the light back to the chamfer.',
            own='Rings shaped like each product make a family: tall for consoles, wide for TVs, twin rings for VR and controllers.',
            rules=['Product at the centre, always', 'Rings are octagons; chamfer = 0.58 × r', 'Each ring is 1.55 × the last, fading out', 'Ring 2 is the lime live ring', 'Glow core only on dark grounds'],
            hero=('HG WORLD SIGNATURE · PRELOADED', 'Skip the downloads.<br>Unbox. Plug in. Play.', 'Shop preloaded'), card=('ALMOST GONE', 'Handheld Gaming PC 1TB', '₹39,990'),
            strip=('PICXL TVs', 'Big screens tuned for low-lag gaming. From ₹7,999')),
 'c4': dict(saw=('src_rank.png', 'Best Sellers: rank badges'), saw2=('src_leader.png', 'The Leaderboard'),
            what='The homepage keeps score: ranked badges on best sellers, a leaderboard, “unlocked” promise cards, a price smash.',
            mean='An octagon is a square with its corners cut, our chamfer again. Octagons and small diamonds tile perfectly, like a game board.',
            own='The board fills up as you earn: a progress system, a loyalty card and a pattern in one.',
            rules=['Octagon and diamond share one side length a', 'Spacing = a(1 + √2)', 'Filled tile = earned, outline = locked', 'Lime diamonds are lit points; max 5 per layout', 'Medals only for real ranks'],
            hero=('THE LEADERBOARD', 'What other gamers<br>are buying right now.', 'See best sellers'), card=('#1 BEST SELLER', 'This week’s top pick', 'Shop now'),
            strip=('PRICE SMASH', 'Seen it cheaper somewhere? We’ll smash it.')),
 'c5': dict(saw=('src_ticker.png', 'Trust ticker with star separators'), saw2=('src_footer.png', 'Giant footer wordmark'),
            what='The site already talks in bands: a violet ticker of proof points, a huge faded wordmark, headlines that pair light and bold.',
            mean='Arena LED boards, stream tickers, tape across a box. When the copy is true, repeating it builds trust.',
            own='Our facts (18+ years, 25-point bench test, CCTV packing) become the pattern itself. No one else can say them.',
            rules=['Caps, Host Grotesk ExtraBold', 'Star separator = 0.8 × cap height', 'Band height = 2.2 × type size', 'Angles 0° or ±4–8°; max two tapes crossing', 'Only real copy: facts, names, categories'],
            hero=('DEALS', 'Deals that<br>hit different.', 'Shop console deals'), card=('UP TO', '75% off', 'The best deals on consoles'),
            strip=('', '')),
 'c6': dict(saw=('logo_symbol.png', 'The symbol'), saw2=None,
            what='The logo is drawn like a sticker: a thick charcoal outline, a Misty face, a solid 3D extrude down-right, and a slight tilt.',
            mean='Stickers are what gamers collect and slap on everything. A sticker family turns every product and service into a badge.',
            own='The D-pad kites, the four-dot buttons and the curled tails are ours. Product icons drawn the same way stay recognisable.',
            rules=['Outline 7 on a 100 grid, round joins', 'Extrude 9, always down-right, solid ink', 'Tilt between −10° and +12°', 'Misty face, Charcoal ink; Violet ink colourway', 'Max one super-crop per layout'],
            hero=('BUILD YOUR GAMING SETUP', 'Plug in tonight,<br>play tonight.', 'Build my setup'), card=('CONTROLLERS', 'Multi-device pads that just work', 'Shop controllers'),
            strip=('PICK YOUR CATEGORY', 'Consoles · Games · Controllers · VR & Sim · PicXL TVs')),
 'c7': dict(saw=('logo_symbol.png', 'The symbol'), saw2=None,
            what='The two pads read as a 6 and a 9. Turn the symbol 180° and it reads 69 again. The tails of both numbers curl up like smiles.',
            mean='Two players, one couch. Flip, rotate, play again. The happiness is literally in the shape.',
            own='The symbol itself becomes the wallpaper, so even a cropped corner of a box or a tee says Happy Gaming World.',
            rules=['Rotate only in 90° steps', 'Spacing 1.15 × the symbol, half-drop rows', 'Never redraw or distort the symbol', 'Echo rings = outline weight, alternating colours', 'Tonal only behind text'],
            hero=('NAGPUR · BUILT AROUND PLAY', 'Built in Nagpur.<br>Trusted by India.', 'Read our story'), card=('', '', ''),
            strip=('', '')),
}


# ================================================================== BOARDS
def btn(t, bg=L, fg=CH):
    return (f'<div style="display: inline-block; margin-top: 26px; background: {bg}; color: {fg}; font-weight: 800; font-size: 18px; '
            f'padding: 14px 24px; clip-path: polygon(0 0, 100% 0, 100% calc(100% - 12px), calc(100% - 12px) 100%, 0 100%)">{t}</div>')


BGS = {'c2': (DEEP, DEEP), 'c3': (DEEP, DEEP), 'c4': (CH, DEEP), 'c6': (V, L), 'c7': (CH, V)}


def scrim(col, d):
    r, g, b = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
    return f'linear-gradient({d}, rgba({r},{g},{b},.96) 0%, rgba({r},{g},{b},.9) 45%, rgba({r},{g},{b},0) 100%)'


def inuse(c, o, cp, light_text=True, extra=''):
    k, h, b = cp['hero']; ck, ch, cb = cp['card']; sk, st = cp['strip']
    tc = MW; cbg, sbg = BGS.get(c['key'], (DEEP, DEEP)); sfg = CH if sbg == L else MW; skc = V if sbg == L else L
    hero = (f'<div style="position: absolute; left: 72px; top: 200px; width: 1000px; height: 440px">{img(o["hero"], 1000, 440)}'
            f'<div style="position: absolute; left: 48px; top: 44px; color: {tc}"><div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {L}">{k}</div>'
            f'<div style="font-size: 54px; font-weight: 800; line-height: 1.02; letter-spacing: -1.5px; margin-top: 14px">{h}</div>{btn(b)}</div>'
            f'<div style="position: absolute; left: 48px; bottom: 36px">{img(LOGO["horizontal-violet-reverse"] if o.get("herobg", V) == V else LOGO["horizontal-charcoal-reverse"], None, 44)}</div></div>')
    card = (f'<div style="position: absolute; left: 1128px; top: 200px; width: 400px; height: 440px">{img(o["card"], 400, 440)}'
            + (f'<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 62%; background: {scrim(cbg, "to top")}"></div><div style="position: absolute; left: 32px; bottom: 34px; right: 32px; color: {MW}"><div style="font-size: 13px; font-weight: 700; letter-spacing: 1.5px; color: {L}">{ck}</div>'
               f'<div style="font-size: 30px; font-weight: 800; line-height: 1.1; margin-top: 8px">{ch}</div><div style="font-size: 18px; margin-top: 8px; opacity: .8">{cb}</div></div>' if ch else '') + '</div>')
    strip = (f'<div style="position: absolute; left: 72px; top: 668px; width: 1456px; height: 200px">{img(o["strip"], 1456, 200)}'
             + (f'<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 62%; background: {scrim(sbg, "to right")}"></div><div style="position: absolute; left: 48px; top: 54px; color: {sfg}"><div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {skc}">{sk}</div>'
                f'<div style="font-size: 36px; font-weight: 800; letter-spacing: -1px; margin-top: 10px; max-width: 620px">{st}</div></div>' if st else '') + '</div>')
    return head(f'CONCEPT {c["num"]} · {c["name"].upper()} · IN USE', 'Banners and cards') + hero + card + strip + extra


def source_board(c, cp, imgs):
    left = ''.join(f'<div style="margin-bottom: 26px">{img(s, 560, None, "max-height: 300px; object-fit: contain; object-position: left; background: #0b0b0f")}<div style="font-size: 14px; margin-top: 8px; opacity: .7">{t}</div></div>' for s, t in imgs)
    def blk(t, x): return f'<div style="margin-bottom: 34px"><div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {V}">{t}</div><div style="font-size: 24px; line-height: 1.4; margin-top: 8px">{x}</div></div>'
    return (head(f'CONCEPT {c["num"]} · {c["name"].upper()} · SOURCE', 'What we saw, and what it means') +
            f'<div style="position: absolute; left: 72px; top: 210px; width: 560px">{left}</div>'
            f'<div style="position: absolute; left: 720px; top: 214px; width: 800px">{blk("WHAT WE SAW", cp["what"])}{blk("WHAT IT MEANS", cp["mean"])}{blk("WHY IT IS OWNABLE", cp["own"])}</div>')


def rule_board(c, cp, rimg, bg='#FFFFFF'):
    li = ''.join(f'<div style="display: flex; gap: 16px; align-items: baseline; padding: 14px 0; border-bottom: 1px solid #ddd; font-size: 21px"><b style="color: {V}; min-width: 28px">{i+1:02d}</b>{r}</div>' for i, r in enumerate(cp['rules']))
    return (head(f'CONCEPT {c["num"]} · {c["name"].upper()} · RULE', 'How it is built') +
            f'<div style="position: absolute; left: 72px; top: 220px; background: {bg}; padding: 20px">{img(rimg, 860, 497)}</div>'
            f'<div style="position: absolute; left: 1010px; top: 230px; width: 520px">{li}</div>')


def cover_board(c, cover, dark=True):
    return (img(cover, BW, BH, 'position: absolute; inset: 0') +
            f'<div style="position: absolute; left: 80px; top: 72px; font-size: 16px; font-weight: 700; letter-spacing: 2px; color: {L}">CONCEPT {c["num"]} · {c["status"].upper()}</div>'
            f'<div style="position: absolute; left: 80px; bottom: 90px; color: {MW}; max-width: 820px">'
            f'<div style="font-size: 124px; font-weight: 800; letter-spacing: -4px; line-height: .95">{c["name"]}</div>'
            f'<div style="font-size: 28px; line-height: 1.35; margin-top: 26px">{c["line"]}</div>'
            f'<div style="display: inline-block; margin-top: 26px; border: 1px solid rgba(242,242,242,.5); padding: 8px 14px; font-size: 15px">From · {c["src"]}</div></div>')


ROWY = 1400
for ci, c in enumerate(C):
    o = c['build'](); c['o'] = o
    y = ROWY * (ci + 1); key = c['key']
    notes[f'{key}_title'] = {'x': 0, 'y': y - 250, 'text': f'{c["num"]} · {c["name"]} — {c["line"]}', 'kind': 'title1', 'maxW': 7 * BW + 6 * 80}
    pos = lambda i: dict(x=i * (BW + 80), y=y)
    if key == 'c5':
        continue
    cp = COPY.get(key)
    nm = c['name']
    # 1 cover
    board(f'{key}-1-cover.dc.html', f'{nm} · cover', CH, cover_board(c, o['cover']), True, **pos(0))
    if key == 'c1':
        srcs = (f'<div style="position: absolute; left: 72px; top: 220px; display: flex; gap: 30px">'
                + ''.join(f'<div style="width: 340px">{img(s, 340, 230, "object-fit: cover; background: " + b)}{lab(t, x)}</div>' for s, b, t, x in [
                    (o['pix'], '#fff', '1 · The pixel', 'Our first pattern study: square boxes on a grid.'),
                    ('@@src_buttons.png@@', '#0b0b0f', '2 · The chamfer', 'Every card and button has its bottom-right corner cut at 45°.'),
                    ('@@src_underglow.png@@', '#0b0b0f', '3 · The glow', 'Lime underglow on cards. Light means live.'),
                    ('@@src_timer.png@@', '#0b0b0f', '4 · The angle', 'Tabs and edges move at a 45° shoulder.')]) + '</div>'
                f'<p style="position: absolute; left: 72px; top: 610px; width: 1300px; font-size: 26px; line-height: 1.45">The website already speaks in cut corners and light. The chamfer pixel turns that UI detail into a brand asset you can see on a box, a billboard or a loading screen.</p>')
        board(f'{key}-2-source.dc.html', f'{nm} · source', MW, head('CONCEPT 01 · CHAMFER PIXEL · SOURCE', 'What we borrowed') + srcs, **pos(1))
        rules = dict(rules=['A square pixel, side u', 'Bottom-right corner cut at 45° by u/4', 'Gap = u/8, one grid for every pattern', '2×2 pixels merge into a mega-pixel', 'Lit pixel = pixel + glow, max 3 per layout'])
        board(f'{key}-3-rule.dc.html', f'{nm} · rule', MW, rule_board(c, rules, o['atom']), **pos(2))
        board(f'{key}-4-library.dc.html', f'{nm} · library', '#FFFFFF', head('CONCEPT 01 · CHAMFER PIXEL · LIBRARY', 'Nine patterns, one atom') +
              grid([tile(a, 460, 150, t, s) for a, t, s in o['lib']], 3, 196, 22), **pos(3))
        board(f'{key}-5-services.dc.html', f'{nm} · services', MW, head('CONCEPT 01 · CHAMFER PIXEL · SUB-BRANDS', 'Service sub-brands', 'Each service owns one pattern. Palette, atom and logo stay the same.') +
              grid([tile(a, 340, 190, t, s) for a, t, s in o['svc']], 4, 270, 34), **pos(4))
        board(f'{key}-6-products.dc.html', f'{nm} · products', '#FFFFFF', head('CONCEPT 01 · CHAMFER PIXEL · PRODUCT CATEGORIES', 'Product categories', 'The same library mapped to what we sell, so every category page and box has its own texture.') +
              grid([tile(a, 340, 190, t, s) for a, t, s in o['prod']], 4, 270, 34), **pos(5))
        cp1 = dict(hero=('HG WORLD SIGNATURE · PRELOADED', 'Skip the downloads.<br>Unbox. Plug in. Play.', 'Shop preloaded'), card=('HG RENEW CERTIFIED', 'PS5 Slim Disc', '₹39,990'),
                   strip=('DROPS & LAUNCHES', 'GTA VI pre-orders are open'))
        board(f'{key}-7-inuse.dc.html', f'{nm} · in use', '#FFFFFF', inuse(c, o, cp1), **pos(6))
        continue
    imgs = [cp['saw']] + ([cp['saw2']] if cp.get('saw2') else [])
    imgs = [(f'@@{s}@@', t) for s, t in imgs]
    board(f'{key}-2-source.dc.html', f'{nm} · source', MW, source_board(c, cp, imgs), **pos(1))
    board(f'{key}-3-rule.dc.html', f'{nm} · rule', MW, rule_board(c, cp, o['rule']), **pos(2))
    board(f'{key}-4-library.dc.html', f'{nm} · library', '#FFFFFF', head(f'CONCEPT {c["num"]} · {nm.upper()} · LIBRARY', 'The library', 'Six patterns built from the same rule.') +
          grid([tile(a, 460, 230, t, s) for a, t, s in o['lib']], 3, 250, 26), **pos(3))
    board(f'{key}-5-colour.dc.html', f'{nm} · colourways', MW, head(f'CONCEPT {c["num"]} · {nm.upper()} · COLOURWAYS', 'Across the palette') +
          grid([tile(a, 460, 240, t, s) for a, t, s in o['cw']], 3, 200, 30), **pos(4))
    board(f'{key}-6-products.dc.html', f'{nm} · products', '#FFFFFF', head(f'CONCEPT {c["num"]} · {nm.upper()} · PRODUCT CATEGORIES', 'Product categories',
          {'c2': 'Each category gets its own rhythm, taken from the product’s silhouette.', 'c3': 'The halo takes the shape of the product it surrounds.',
           'c4': 'Each category earns its own badge on the board.', 'c6': 'One sticker per category, and its own wallpaper.',
           'c7': 'The symbol wallpaper picks up each category’s sticker.'}[key]) +
          grid([tile(a, 340, 190, t, s) for a, t, s in o['prod']], 4, 270, 34), **pos(5))
    if key == 'c7':
        cp = dict(cp, card=('', '', ''), strip=('', ''))
    o['herobg'] = {'c2': CH, 'c3': DEEP, 'c4': CH, 'c6': V, 'c7': V}[key]
    extra = ''
    if key == 'c7':
        extra = (f'<div style="position: absolute; left: 1128px; top: 446px; width: 400px; box-sizing: border-box; padding: 26px 32px 30px; background: {CH}; color: {MW}; font-size: 28px; font-weight: 800; line-height: 1.12"><div style="font-size: 13px; letter-spacing: 1.5px; color: {L}; margin-bottom: 10px">REVIEWS</div>Unboxed, plugged in,<br>and straight back to<br>the games I love.</div>'
                 f'<div style="position: absolute; left: 120px; top: 728px; color: {MW}; font-size: 34px; font-weight: 800">Follow @hgworld</div>')
    board(f'{key}-7-inuse.dc.html', f'{nm} · in use', '#FFFFFF', inuse(c, o, cp, extra=extra), **pos(6))


# ----------------------------------------------------------------- 05 Ticker (HTML)
c = [x for x in C if x['key'] == 'c5'][0]; o = c['o']; y = ROWY * 5; pos = lambda i: dict(x=i * (BW + 80), y=y)
FACTS = ['18+ YEARS SERVING INDIAN GAMERS', '25-POINT NAGPUR BENCH TESTED', 'CCTV PACKING VIDEO', 'FLEXIBLE WARRANTY', 'EASY BUYBACK']


def tapes(items, w, h):
    return f'<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden">{"".join(items)}</div>'


def multi(texts, bg, fg, star, fs, rot, top, left=-100, w=2200):
    item = ''.join(f'<span style="display: inline-flex; align-items: center; gap: {fs*.5:.0f}px; margin-right: {fs*.5:.0f}px">{t}{img(star, fs*.8, fs*.8, "display: inline-block")}</span>' for t in texts)
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {w}px; height: {fs*2.2:.0f}px; background: {bg}; color: {fg}; transform: rotate({rot}deg); '
            f'display: flex; align-items: center; white-space: nowrap; overflow: hidden; font-size: {fs}px; font-weight: 800; letter-spacing: .5px; padding-left: 20px">{item*3}</div>')


def giant(src, w, h, top=0, left=0, rows=3, step=None, op=1):
    step = step or 300
    return ''.join(f'<div style="position: absolute; left: {left - (r%2)*120}px; top: {top + r*step}px; display: flex; gap: 40px; opacity: {op}">{img(src, 740, 290)}{img(src, 740, 290)}{img(src, 740, 290)}</div>' for r in range(rows))


def starfield(w, h, star, seed=1, s=36):
    rnd = random.Random(seed); out = ''
    for j in range(int(h / s / 1.6) + 1):
        for i in range(int(w / s / 1.6) + 1):
            z = s * rnd.choice([.4, .6, .6, 1, 1.4]); out += f'<div style="position: absolute; left: {i*s*1.6 + (s*.8 if j%2 else 0):.0f}px; top: {j*s*1.6:.0f}px">{img(star, z, z)}</div>'
    return out


def lightbold(w, h, fg, word='PLAY', fs=46):
    rows = ''
    for r in range(int(h / (fs * 1.05)) + 1):
        rows += f'<div style="white-space: nowrap; font-size: {fs}px; line-height: 1.05; letter-spacing: -1px; margin-left: {-(r%3)*40}px">' + ''.join(
            f'<span style="font-weight: {800 if (k + r) % 3 == 0 else 400}; opacity: {1 if (k + r) % 3 == 0 else .45}">{word} </span>' for k in range(12)) + '</div>'
    return f'<div style="position: absolute; left: 0; top: 0; color: {fg}">{rows}</div>'


def hgwrep(src, w, h, s=60):
    out = ''
    for j in range(int(h / s) + 1):
        out += f'<div style="position: absolute; left: {-(j%2)*70}px; top: {j*s*1.3:.0f}px; display: flex; gap: 40px">' + img(src, None, s) * 10 + '</div>'
    return out


def ttile(inner, bg, w=460, h=230):
    return f'<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {bg}; outline: 1px solid rgba(0,0,0,.12)">{inner}</div>'


lib5 = [(ttile(multi(FACTS, V, MW, STAR['lime'], 20, 0, 92), CH), 'Marquee', 'The trust ticker, straight. Facts on repeat.'),
        (ttile(multi(FACTS, L, CH, STAR['violet'], 18, -7, 70) + multi(['HAPPY GAMING WORLD'], V, MW, STAR['lime'], 18, 6, 120), CH), 'Crossing tapes', 'Two tapes at an angle. Launches and events.'),
        (ttile(giant(o['wout'], 460, 230, -30, -60, 2, 200), V), 'Giant wordmark', 'Outline wordmark as texture, like the footer.'),
        (ttile(starfield(460, 230, STAR['lime']), CH), 'Star field', 'The ticker’s star separator as a scatter.'),
        (ttile(lightbold(460, 230, MW), V), 'Light + bold', 'The headline pairing, set as a pattern.'),
        (ttile(hgwrep(o['hgw_l'], 460, 230, 44), MW), 'HGW repeat', 'The monogram in offset rows.')]
cw5 = [(ttile(multi(FACTS, bg, fg, st, 20, 0, 92), g), t, s) for g, bg, fg, st, t, s in [
    (CH, V, MW, STAR['lime'], 'Violet band', 'Misty type, lime stars'), (V, L, CH, STAR['violet'], 'Lime band', 'On violet: Play energy'),
    (DEEP, CH, MW, STAR['lime'], 'Charcoal band', 'Quiet, for UI'), (MW, V, MW, STAR['lime'], 'On Misty', 'Violet band'),
    (L, CH, L, STAR['violet'], 'On Lime', 'Charcoal band, lime type'), ('#FFFFFF', MW, V, STAR['violet'], 'Light band', 'Violet type on Misty')]]
prod5 = []
for i, cat in enumerate(CATS):
    up = cat.upper(); sub = {'Consoles': 'PRELOADED', 'Games': 'GAME REFUEL', 'Handhelds': 'PLAY ANYWHERE', 'Controllers': 'MULTI-DEVICE', 'VR & Sim': 'STEP IN',
                             'PicXL TVs': 'LOW LAG', 'Retro': 'THOUSANDS OF CLASSICS', 'Accessories': 'GEAR UP'}[cat]
    g, b1, b2 = [(CH, V, L), (V, L, CH), (DEEP, V, L), (MW, V, CH)][i % 4]
    inner = multi([up, sub], b1, MW if b1 in (V, CH) else CH, STAR['lime'] if b1 != L else STAR['violet'], 16, -6, 40) + multi([up], b2, CH if b2 == L else MW, STAR['violet'] if b2 == L else STAR['lime'], 16, 5, 110)
    prod5.append(f'<div style="width: 340px">{ttile(inner, g, 340, 190)}{lab(cat, CATLINE[cat])}</div>')

cover5 = (giant(o['wout'], BW, BH, -20, -80, 4, 300) + multi(FACTS, L, CH, STAR['violet'], 34, -6, 520, -100, 2400) + multi(['HAPPY GAMING WORLD', 'PLAY'], V, MW, STAR['lime'], 34, 5, 640, -100, 2400))
board('c5-1-cover.dc.html', 'Ticker Type · cover', CH, cover5.replace(o['wout'], o['wout_c']) + f'<div style="position: absolute; left: 80px; top: 72px; font-size: 16px; font-weight: 700; letter-spacing: 2px; color: {L}">CONCEPT 05 · NEW</div>'
      f'<div style="position: absolute; left: 80px; top: 130px; color: {MW}; max-width: 900px"><div style="font-size: 124px; font-weight: 800; letter-spacing: -4px; line-height: .95">Ticker Type</div>'
      f'<div style="font-size: 28px; line-height: 1.35; margin-top: 22px">{c["line"]}</div></div>', True, **pos(0))
board('c5-2-source.dc.html', 'Ticker Type · source', MW, source_board(c, COPY['c5'], [('@@src_ticker.png@@', 'Trust ticker with star separators'), ('@@src_footer.png@@', 'Giant footer wordmark')]), **pos(1))
rule5 = (f'<div style="position: relative; width: 860px; height: 497px; overflow: hidden; background: {MW}">{multi(FACTS[:2], V, MW, STAR["lime"], 44, 0, 180, 40, 1400)}'
         f'<div style="position: absolute; left: 60px; top: 120px; font-size: 18px; font-weight: 700; color: {CH}">band = 2.2 × type size</div>'
         f'<div style="position: absolute; left: 60px; top: 300px; font-size: 18px; font-weight: 700; color: {CH}">star = 0.8 × type size, the separator</div>'
         f'<div style="position: absolute; left: 60px; top: 340px; font-size: 18px; font-weight: 700; color: {CH}">caps · ExtraBold · real copy only</div></div>')
board('c5-3-rule.dc.html', 'Ticker Type · rule', MW, rule_board(c, COPY['c5'], '').replace(f'{img("", 860, 497)}', rule5), **pos(2))
board('c5-4-library.dc.html', 'Ticker Type · library', '#FFFFFF', head('CONCEPT 05 · TICKER TYPE · LIBRARY', 'The library', 'Six ways to repeat real words.') +
      grid([f'<div style="width: 460px">{t}{lab(a, b)}</div>' for t, a, b in lib5], 3, 250, 26), **pos(3))
board('c5-5-colour.dc.html', 'Ticker Type · colourways', MW, head('CONCEPT 05 · TICKER TYPE · COLOURWAYS', 'Across the palette') +
      grid([f'<div style="width: 460px">{t}{lab(a, b)}</div>' for t, a, b in cw5], 3, 200, 30), **pos(4))
board('c5-6-products.dc.html', 'Ticker Type · products', '#FFFFFF', head('CONCEPT 05 · TICKER TYPE · PRODUCT CATEGORIES', 'Product categories', 'Each category gets its own tape, in its own words.') +
      grid(prod5, 4, 270, 34), **pos(5))
hero5 = (f'<div style="position: absolute; left: 72px; top: 200px; width: 1000px; height: 440px; overflow: hidden; background: {V}">{giant(o["wout"], 1000, 440, -10, 380, 2, 260, .9)}'
         f'{multi(["UP TO 75% OFF", "CONSOLE DEALS"], L, CH, STAR["violet"], 24, -7, 320, 380, 900)}'
         f'<div style="position: absolute; left: 48px; top: 44px; color: {MW}"><div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {L}">DEALS</div>'
         f'<div style="font-size: 54px; font-weight: 800; line-height: 1.02; letter-spacing: -1.5px; margin-top: 14px">Deals that<br>hit different.</div>{btn("Shop console deals")}</div>'
         f'<div style="position: absolute; left: 48px; bottom: 36px">{img(LOGO["horizontal-violet-reverse"], None, 44)}</div></div>')
card5 = (f'<div style="position: absolute; left: 1128px; top: 200px; width: 400px; height: 440px; overflow: hidden; background: {CH}">{lightbold(400, 440, V_LT, "DEALS", 40)}'
         f'<div style="position: absolute; left: 32px; bottom: 34px; color: {MW}; background: {CH}; padding: 16px 20px 16px 0"><div style="font-size: 13px; font-weight: 700; letter-spacing: 1.5px; color: {L}">UP TO</div>'
         f'<div style="font-size: 64px; font-weight: 800; letter-spacing: -2px; line-height: 1">75% off</div><div style="font-size: 18px; margin-top: 6px; opacity: .8">The best deals on consoles</div></div></div>')
strip5 = f'<div style="position: absolute; left: 72px; top: 668px; width: 1456px; height: 200px; overflow: hidden; background: {CH}">{multi(FACTS, V, MW, STAR["lime"], 26, 0, 24, -20, 2400)}{multi(FACTS[::-1], L, CH, STAR["violet"], 26, 0, 112, -300, 2400)}</div>'
board('c5-7-inuse.dc.html', 'Ticker Type · in use', '#FFFFFF', head('CONCEPT 05 · TICKER TYPE · IN USE', 'Banners and cards') + hero5 + card5 + strip5, **pos(6))
order[:] = sorted(order, key=lambda f: (boards[f]['y'], boards[f]['x']))

# ----------------------------------------------------------------- overview
thumbs = []
for c in C:
    th = c['o'].get('cover')
    vis = img(th, 340, 170, 'object-fit: cover') if th else ttile(multi(FACTS, L, CH, STAR['violet'], 14, -6, 50) + multi(['HAPPY GAMING WORLD'], V, MW, STAR['lime'], 14, 5, 100), CH, 340, 170)
    thumbs.append(f'<div style="width: 340px">{vis}<div style="margin-top: 12px; font-size: 13px; font-weight: 700; letter-spacing: 1.5px; color: {V}">{c["num"]} · {c["status"].upper()}</div>'
                  f'<div style="font-size: 24px; font-weight: 800; margin-top: 4px">{c["name"]}</div><div style="font-size: 15px; line-height: 1.4; margin-top: 4px; opacity: .75">{c["line"]}</div>'
                  f'<div style="font-size: 13px; margin-top: 6px; opacity: .55">From · {c["src"]}</div></div>')
key_box = (f'<div style="width: 340px; background: {V}; color: {MW}; padding: 26px; box-sizing: border-box; height: 280px; font-size: 15px">'
           f'<div style="font-size: 13px; font-weight: 700; letter-spacing: 1.5px; color: {L}">HOW TO READ THIS</div>'
           f'<div style="font-size: 15px; line-height: 1.45; margin-top: 10px">Each row is one core idea, in 7 boards: cover, source, rule, library, colourways, product categories, banners.<br><br>01 is the system we already explored. 02–05 come from the homepage. 06–07 come from the logo.</div></div>')
board('Main.dc.html', 'Pattern concepts · overview', MW, head('HAPPY GAMING WORLD · PATTERN CONCEPTS', 'Seven core ideas to choose from', 'Pick the cores worth taking further. Each can carry its own library, service sub-brands and product categories.') +
      grid(thumbs + [key_box], 4, 200, 30), x=0, y=0)
order.remove('Main.dc.html'); order.insert(0, 'Main.dc.html')

canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')}, 'title': 'HGW pattern concepts',
          'launch': {'view': 'canvas'}, 'pages': [], 'boards': boards, 'order': order, 'notes': notes, 'designSystems': []}
json.dump(canvas, open(f'{PR}/canvas.json', 'w'), indent=1)
json.dump(assets, open(f'{S}/assets.json', 'w'))
print(len(boards), 'boards', len(assets), 'assets')
