"""Round 2 boards for the HGW pattern canvas.
Assets go to scratchpad/r2/assets as @@name@@ tokens; boards to scratchpad/r2/build/project.
Round-1 boards stay on the canvas as an archive, moved below."""
import os, sys, json, shutil, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from r2lib import *
from newpat import doc, rand_plats
import random

S = '/tmp/claude-0/s/658874784539/scratchpad'
AS, PR = f'{S}/r2/assets', f'{S}/r2/build/project'
for d in (AS, PR):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
KIT = '/home/user/Brand-Design-Skill/hgw-logo/kit'
assets = []


def A(name, w, h, body, bg=None):
    assert '<text' not in body
    open(f'{AS}/{name}.svg', 'w').write(doc(w, h, body, bg)); assets.append(f'{name}.svg'); return f'@@{name}.svg@@'


def F(name, src):
    shutil.copy(src, f'{AS}/{name}'); assets.append(name); return f'@@{name}@@'


def sub(x, y, body):
    return f'<g transform="translate({x} {y})">{body}</g>'


# ------------------------------------------------------------------ HTML helpers
FONTCSS = ''.join(f'@font-face{{font-family:HG;font-weight:{w};src:url(@@hg{w}.ttf@@)}}' for w in (400, 700, 800))
BW, BH = 1600, 900
boards = {}; order = []; notes = {}
THEME = {'white': (W, CH, V), 'misty': (MW, CH, V), 'dark': (CH, MW, L), 'deep': (DEEP, MW, L), 'lime': (L, CH, V), 'violet': (V, MW, L)}


def board(fname, title, theme, body, x, y):
    bg, fg, _ = THEME[theme]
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
<div style="width: {BW}px; height: {BH}px; box-sizing: border-box; position: relative; overflow: hidden; background: {bg}; color: {fg}; font-family: HG, Helvetica, Arial, sans-serif">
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


def at(x, y, inner, w=None, st=''):
    ww = f'width: {w}px; ' if w else ''
    return f'<div style="position: absolute; left: {x}px; top: {y}px; {ww}{st}">{inner}</div>'


def head(kicker, title, lead='', theme='white', w=1300):
    _, fg, kc = THEME[theme]
    ld = f'<p style="margin: 12px 0 0; font-size: 20px; line-height: 1.45; max-width: {w}px; opacity: .78">{lead}</p>' if lead else ''
    return (f'<div style="position: absolute; left: 72px; top: 52px; right: 72px; color: {fg}">'
            f'<div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {kc}">{kicker}</div>'
            f'<h1 style="margin: 10px 0 0; font-size: 50px; line-height: 1.05; font-weight: 800; letter-spacing: -1.5px">{title}</h1>{ld}</div>')


def lab(t, s='', size=19):
    sd = f'<div style="margin-top: 4px; font-size: 14px; line-height: 1.4; opacity: .72">{s}</div>' if s else ''
    return f'<div style="margin-top: 10px; font-size: {size}px; font-weight: 700">{t}</div>{sd}'


def chip(t, bg, fg, size=12):
    return (f'<span style="display: inline-block; background: {bg}; color: {fg}; font-size: {size}px; font-weight: 700; letter-spacing: .8px; '
            f'padding: 4px 9px; margin: 2px 6px 2px 0; clip-path: polygon(0 0, 100% 0, 100% calc(100% - 6px), calc(100% - 6px) 100%, 0 100%)">{t}</span>')


def btn(t, bg=L, fg=CH, size=18):
    return (f'<div style="display: inline-block; margin-top: 22px; background: {bg}; color: {fg}; font-weight: 800; font-size: {size}px; '
            f'padding: 13px 22px; clip-path: polygon(0 0, 100% 0, 100% calc(100% - 12px), calc(100% - 12px) 100%, 0 100%)">{t}</div>')


def rules(items, col=V, size=19, line='rgba(0,0,0,.12)', start=0):
    return ''.join(f'<div style="display: flex; gap: 14px; align-items: baseline; padding: 11px 0; border-bottom: 1px solid {line}; font-size: {size}px; line-height: 1.35">'
                   f'<b style="color: {col}; min-width: 26px">{i+1+start:02d}</b><div>{r}</div></div>' for i, r in enumerate(items))


LEADNAME = {W: 'White lead', CH: 'Dark lead', L: 'Lime lead', V: 'Violet lead'}
LEADCHIP = {W: (MW, CH), CH: (CH, MW), L: (L, CH), V: (V, MW)}


def leadchip(g):
    b, f = LEADCHIP[g]; return chip(LEADNAME[g].upper(), b, f)


# ------------------------------------------------------------------ pattern swatches (reused across boards)
def drift_core(w, h): return drift(w, h, max(14, w // 40), 'br', 1.0, V_LT, L, 2, seed=7)


PATS = {  # key: (ground, fn, name)
    'drift': (V, drift_core, 'Drift'),
    'fix': (W, sv_fix, 'Fix grid'), 'refuel': (CH, sv_refuel, 'Level'), 'swap': (W, sv_swap, 'Swap'),
    'lap': (L, sv_lap, 'Lap'), 'checked': (W, sv_checked, 'Checklist'),
    'tv': (CH, fm_tv, 'Scan'), 'handheld': (L, fm_handheld, 'Mega'), 'pad': (V, fm_pad, 'Pad'), 'panel': (W, fm_panel, 'Sub-pixel'),
}
TH = {k: A(f'r2_pat_{k}', 800, 480, fn(800, 480), g) for k, (g, fn, _) in PATS.items()}


def thumb(k, w, h):
    g = PATS[k][0]; b = 'outline: 1px solid rgba(0,0,0,.14); ' if g == W else ''
    return img(TH[k], w, h, b + 'object-fit: cover')


# ------------------------------------------------------------------ raised icons (individual assets)
ICO = {}


def icon(name, face, gface=MW, s=160, key=None):
    key = key or f'{name}_{face}'
    if key not in ICO:
        safe = ''.join(ch for ch in key if ch.isalnum() or ch == '_').lower()
        ICO[key] = A(f'r2_ic_{safe}', s, s, raised_icon(name, s * .06, s * .06, s * .8, face=face, gface=gface))
    return ICO[key]


SERV = [  # key, name, job, ground, pattern, glyph, icon face, idea
    ('fix', 'Console Doctor', 'Repair', W, 'fix', 'Repair', L, 'A clean diagnostic grid. One zone is bracketed and being fixed.'),
    ('refuel', 'Game Refuel', 'Game loading', CH, 'refuel', 'Refuel', L, 'Columns fill up like a loading bar. Lime tops are games loaded.'),
    ('swap', 'Buyback &amp; Exchange', 'Sell and upgrade', W, 'swap', 'Buyback', V, 'Two chevrons, one in and one out. Calm and fair on white.'),
    ('lap', 'Rentals', 'Rent a console', L, 'lap', 'Rental', W, 'Loops of pixels, each partly used, like time left on a rental.'),
    ('checked', 'HG Renew Certified', 'Pre-owned, checked', W, 'checked', 'Renew', V, 'Rows ticked off left to right. The lime pixel is the pass.'),
]
FAM = [  # key, name, ground, pattern, glyph, tile face, letter colour, pattern idea
    ('tv', 'Retro TV consoles', CH, 'tv', 'TV console', CH, L, 'Scan: pixels melt into CRT scanlines, like a TV from the 90s.'),
    ('handheld', 'Retro handhelds', L, 'handheld', 'Handhelds', L, CH, 'Mega: chunky 8-bit pixels, big enough to read on a small box.'),
    ('pad', 'Gamepads', V, 'pad', 'Controllers', V, MW, 'Pad: D-pads and face buttons drawn in chamfer pixels.'),
    ('panel', 'PicXL screens', W, 'panel', 'PicXL TVs', W, CH, 'Sub-pixel: the red-green-blue stripes of a screen, in our colours.'),
]
CATS = [('Consoles', V), ('Games', L), ('Handhelds', CH), ('Controllers', W), ('VR & Sim', L), ('PicXL TVs', V), ('Retro', W), ('Accessories', CH)]

# ------------------------------------------------------------------ canvas rows
ROW = 1400; Y0 = 250
rows_meta = []


def row(i, text):
    y = Y0 + i * ROW; notes[f'r2_row{i}'] = {'x': 0, 'y': y - 250, 'text': text, 'kind': 'title1', 'maxW': 11680}; return y


def X(i): return i * 1680


# ================================================================== ROW 0 · overview + system map
y = row(0, 'Round 2 · Build on what worked: Chamfer Pixel, Shoulder Line, raised icons + services, own brands, stages, retro')

goA = A('r2_go_small', 520, 200, pixword_break('GO!', 10, 30, fit_u('GO!', 490, bold=True, extra=9), CH, seed=5, spread=8, lit_col=V)[0])


def col3(t, c, items, bg=None, fg=None):
    li = ''.join(f'<div style="padding: 9px 0; border-bottom: 1px solid rgba(0,0,0,.1); font-size: 18px; line-height: 1.35">{x}</div>' for x in items)
    return (f'<div style="width: 440px"><div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {c}">{t}</div>'
            f'<div style="margin-top: 10px">{li}</div></div>')


body = head('ROUND 2 · WHAT CHANGED', 'Build on what worked',
            'Your review kept three ideas and asked for a system: services and own brands that each look distinct, '
            'in brand colours only, with less violet and more lime, white and dark.', 'white')
body += at(72, 250, '<div style="display: flex; gap: 52px">' +
           col3('KEPT AND GROWN', V, ['<b>Chamfer Pixel</b>, still the core, now in four lead colours',
                                     '<b>Shoulder Line</b>, now with rules: one line, five jobs',
                                     '<b>Sticker glyphs</b> become <b>raised icons</b>, from the elevated app icons',
                                     '<b>GO! and PLAY</b> moments are back, in pixel type',
                                     '<b>The floor</b> becomes a game the team can build']) +
           col3('NEW', CH, ['<b>5 service patterns</b>: Console Doctor, Game Refuel, Buyback, Rentals, Renew',
                           '<b>4 own-brand families</b>, each with a pattern, monogram tiles and packaging',
                           '<b>Gradient stages</b> for product placement, from the deals banners',
                           '<b>Retro logo</b>: halftone, dot-matrix, dither and scanline']) +
           col3('DROPPED', '#8a8a90', ['<s>Signal Halo</s> → replaced by gradient stages', '<s>Rank Tiles</s>',
                                      '<s>69 Flip</s> → replaced by the retro logo', '<s>Ticker Type</s>', '<s>Shoulder line as texture</s>']) + '</div>')
sw = ''.join(f'<div style="flex: 1; background: {g}; color: {f}; padding: 16px 18px; {"outline: 1px solid #ddd; " if g == W else ""}">'
             f'<div style="font-size: 13px; font-weight: 800; letter-spacing: 1.2px">{n}</div><div style="font-size: 14px; margin-top: 4px; opacity: .8">{d}</div></div>'
             for g, f, n, d in [(V, MW, 'VIOLET LEAD', 'Master brand, HGW Signature, gamepads'), (CH, MW, 'DARK LEAD', 'Game Refuel, retro TV consoles'),
                                (W, CH, 'WHITE LEAD', 'Console Doctor, Buyback, Renew, PicXL'), (L, CH, 'LIME LEAD', 'Rentals, retro handhelds, GO! moments')])
body += at(72, 690, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}; margin-bottom: 10px">COLOUR RULE · BRAND COLOURS ONLY, THE LEAD ROTATES</div>'
           f'<div style="display: flex; gap: 12px">{sw}</div>', 1456)
body += at(1090, 520, img(goA, 440, 170))
board('r2-00-overview.dc.html', 'Round 2 · overview', 'white', body, X(0), y)

# system map
def maprow(thumbk, name, sub_, g, w=150, h=84):
    return (f'<div style="display: flex; gap: 14px; align-items: center; margin-bottom: 14px">{thumb(thumbk, w, h)}'
            f'<div><div style="font-size: 18px; font-weight: 800">{name}</div><div style="font-size: 13px; opacity: .7; margin: 2px 0 4px">{sub_}</div>{leadchip(g)}</div></div>')


def maphead(t, s):
    return f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}">{t}</div><div style="font-size: 14px; opacity: .7; margin: 4px 0 16px; height: 40px">{s}</div>'


m1 = maphead('MASTER', 'Happy Gaming World. Violet stays here.') + thumb('drift', 250, 150) + lab('HGW Signature', 'Drift · the core pattern') + f'<div style="margin-top: 6px">{leadchip(V)}</div>'
m2 = maphead('SERVICES · 5', 'Each owns one pattern and one lead.') + ''.join(maprow(p, n, j, g) for _, n, j, g, p, *_ in SERV)
m3 = maphead('OWN-BRAND FAMILIES · 4', 'One pattern per family. Brands get a monogram.') + ''.join(maprow(p, n, PATS[p][2], g) for _, n, g, p, *_ in FAM)
m4 = maphead('CATEGORIES · NO PATTERN', 'Raised icons only. Shop navigation.') + ''.join(
    f'<div style="display: flex; gap: 12px; align-items: center; margin-bottom: 8px">{img(icon(n, f), 52, 52)}<div style="font-size: 17px; font-weight: 700">{n.replace("&", "&amp;")}</div></div>' for n, f in CATS)
body = head('ROUND 2 · SYSTEM MAP', 'One core, four levels', '', 'white')
body += at(72, 190, f'<div style="display: flex; gap: 40px">'
           f'<div style="width: 250px">{m1}<div style="margin-top: 30px; font-size: 15px; line-height: 1.45; opacity: .8">Everything is built from the same chamfer pixel. '
           f'What changes is the arrangement (the pattern) and which colour leads.</div></div>'
           f'<div style="width: 400px">{m2}</div><div style="width: 400px">{m3}</div><div style="width: 300px">{m4}</div></div>')
board('r2-01-system.dc.html', 'Round 2 · system map', 'white', body, X(1), y)

# ================================================================== ROW 1 · Chamfer Pixel
y = row(1, 'Core A · Chamfer Pixel (kept): four lead colours, GO! and PLAY moments, the Floor Fill game')
cov = A('r2_a1_cover', 1600, 900, drift(1600, 900, 40, 'br', 1.05, CH, V, 3, seed=7), L)
body = img(cov, BW, BH, 'position: absolute; inset: 0')
body += at(80, 72, f'<div style="font-size: 16px; font-weight: 700; letter-spacing: 2px; color: {V}">CORE A · KEPT</div>')
body += at(80, 520, f'<div style="font-size: 124px; font-weight: 800; letter-spacing: -4px; line-height: .95">Chamfer Pixel</div>'
           f'<div style="font-size: 28px; line-height: 1.35; margin-top: 22px; max-width: 760px">Still the core. Now it can lead in lime, white or dark, not only violet.</div>', 900)
board('r2-a1-cover.dc.html', 'Chamfer Pixel · cover', 'lime', body, X(0), y)

lead_imgs = {k: A(f'r2_a2_{k}', 680, 840, drift(680, 840, 30, 'br', 1.0, p, a, 2, seed=7, uid='g'), g) for k, (g, p, a, t) in LEADS.items()}
cards = ''
for k, (g, p, a, t) in LEADS.items():
    use = {'violet': 'Master brand, HGW Signature, gamepads', 'dark': 'Game Refuel, retro TV consoles, night drops',
           'white': 'Console Doctor, Buyback, Renew, PicXL', 'lime': 'Rentals, handhelds, GO! moments, sale'}[k]
    b = 'outline: 1px solid #ddd; ' if g == W else ''
    cards += f'<div style="width: 340px">{img(lead_imgs[k], 340, 420, b)}{lab(k.capitalize() + " lead", use)}</div>'
body = head('CORE A · CHAMFER PIXEL · LEADS', 'One pattern, four lead colours',
            'Ground, pixels, accent. Any ground carries at most two pattern colours. Lime is a lead now, not only a spark.', 'white')
body += at(72, 220, f'<div style="display: flex; gap: 32px">{cards}</div>')
board('r2-a2-leads.dc.html', 'Chamfer Pixel · four leads', 'white', body, X(1), y)

# GO / PLAY
_u = fit_u('GO!', 780, 250, bold=True, extra=9); go_svg, go_w = pixword_break('GO!', 0, 0, _u, CH, seed=5, spread=8, lit_col=V)
goB = A('r2_a3_go', 900, 420, sub(70, 70, go_svg) + sub(70, 70 + 7 * _u * 1.125 + 40, pixword('GAME ON', 0, 0, 4.5, CH, bold=True)[0]), L)
_p = fit_u('PLAY', 300, 110, bold=True); pl, plw, plh = pixword('PLAY', 0, 0, _p, L, bold=True)
tri = ''.join(px(j * _p * 1.125, i * _p * 1.125, _p) for i in range(7) for j in range(7) if j <= min(i, 6 - i))
plB = A('r2_a3_play', 528, 200, sub(48, (200 - plh) / 2, f'<path fill="{MW}" d="{tri}"/>') + sub(48 + 6 * _p * 1.125, (200 - plh) / 2, pl), V)
_q = fit_u('PRESS PLAY', 400, bold=True); pp, ppw, pph = pixword('PRESS PLAY', 0, 0, _q, MW, bold=True)
ppB = A('r2_a3_press', 528, 196, sub(40, (196 - pph) / 2, pp) + sub(40 + ppw + 16, (196 - pph) / 2, lit(''.join(px(0, j * _q * 1.125, _q) for j in range(7)), L)), CH)
cds = ''
for i, (t, k) in enumerate([('3', 'white'), ('2', 'dark'), ('1', 'violet'), ('GO!', 'lime')]):
    g, p, a, _ = LEADS[k]; s, ww, hh = pixword(t, 0, 0, fit_u(t, 200, 110, bold=True), a if k != 'white' else V, bold=True)
    extra = drift(340, 180, 14, 'br', .55, p if k != 'white' else GREY, None, 0, seed=i + 2)
    cds += img(A(f'r2_a3_cd{i}', 340, 180, extra + sub((340 - ww) / 2, (180 - hh) / 2, s), g), 340, 180, 'outline: 1px solid #ddd' if g == W else '')
body = head('CORE A · CHAMFER PIXEL · GO! AND PLAY', 'GO! and PLAY are back', '', 'white')
body += at(72, 160, img(goB, 900, 420))
body += at(1000, 160, img(plB, 528, 200) + '<div style="height: 24px"></div>' + img(ppB, 528, 196))
body += at(72, 612, f'<div style="display: flex; gap: 32px">{cds}</div>')
body += at(72, 806, '<div style="font-size: 16px; opacity: .75; max-width: 1456px">Pixel type is for moments only: GO!, PLAY, countdowns, a score. '
           'Two words at most. Headlines and prices stay in Host Grotesk. GO! breaks into pixels on the right, so it reads as moving.</div>', 1456)
board('r2-a3-go-play.dc.html', 'Chamfer Pixel · GO! and PLAY', 'white', body, X(2), y)

# Floor Fill game
def phone(state):
    w, h = 250, 500; gw, gh = 226, 420
    s = f'<rect x="0" y="0" width="{w}" height="{h}" rx="30" fill="#000" stroke="#3a3a42" stroke-width="2"/>'
    s += sub(12, 60, game_frame(gw, gh, state))
    s += sub(22, 26, pixword(['LINES 0', 'LINES 0', 'LINES 1'][state], 0, 0, 2.6, L)[0])
    s += sub(160, 26, pixword(['GO!', 'DROP', 'NICE!'][state].replace('NICE!', 'GO!'), 0, 0, 2.6, MW)[0])
    s += f'<rect x="12" y="{60+gh+4}" width="{gw}" height="2" fill="#2a2a30"/>'
    return A(f'r2_a4_ph{state}', w, h, s)


phs = ''.join(f'<div style="width: 250px">{img(phone(k), 250, 500)}{lab(t, s_)}</div>' for k, t, s_ in
              [(0, '1 · A block drops', 'Slide it left or right with the pointers.'),
               (1, '2 · Find the gap', 'The ghost shows where it lands.'),
               (2, '3 · Fill a row', 'The row lights lime and clears.')])
body = head('CORE A · CHAMFER PIXEL · FLOOR FILL', 'The floor becomes a game', '', 'deep')
body += at(72, 170, f'<div style="display: flex; gap: 34px; color: {MW}">{phs}</div>')
body += at(960, 176, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {L}">BRIEF FOR THE TEAM</div>'
           + rules(['The Drift floor is the level: 10 columns of chamfer pixels.',
                    'One lime block drops at a time. Pointers slide it; tap to drop.',
                    'A full row glows lime, clears, and the floor drops one step.',
                    'Clear 5 rows to win a reward: a coupon, a Game Refuel credit.',
                    'Colours: violet floor, lime block, white pointers on deep ground.'], L, 18, 'rgba(255,255,255,.14)'), 568)
body += at(960, 610, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {L}; margin-bottom: 10px">WHERE IT LIVES</div>'
           + ''.join(chip(t, '#2a2a30', MW, 14) for t in ['Loading screens', 'In-store kiosk', 'Drop countdowns', 'Instagram story', 'Repair wait time', 'Event screens']), 568)
board('r2-a4-floor-game.dc.html', 'Chamfer Pixel · Floor Fill game', 'deep', body, X(3), y)

# ================================================================== ROW 2 · Shoulder Line rules
y = row(2, 'Core B · Shoulder Line (kept, with rules): a line, never a texture. One per layout, and it always holds something')


def demo(kind):
    w, h = 272, 170
    if kind == 'edge':
        base = 74; d = shoulder(w, base, [(140, 230, -30)])
        s = f'<rect width="{w}" height="{h}" fill="{W}"/><path d="{d}V-20H-20Z" fill="{CH}"/><path d="{d}" fill="none" stroke="{V}" stroke-width="3"/>'
        s += sub(158, base + 6, pixword('NEW', 0, 0, 2.6, V)[0]) + sub(20, 22, pixword('SECTION', 0, 0, 2.2, '#5a5a60')[0])
        s += ''.join(f'<rect x="{20+i*84}" y="122" width="72" height="34" fill="{MW}"/>' for i in range(3)); return s, W
    if kind == 'timer':
        base = 110; d = shoulder(w, base, [(70, 210, 40)])
        s = f'<path d="{d}V{h+20}H-20Z" fill="{V}" opacity=".18"/><path d="{d}" fill="none" stroke="{L}" stroke-width="3"/>'
        t, tw, _ = pixword('02:14:09', 0, 0, 3.2, L); s += sub((w - tw) / 2, 82, t); return s, DEEP
    if kind == 'progress':
        base = 112; x1 = w * .64; d = shoulder(w, base, [(24, x1, 26)])
        s = f'<path d="M20 {base}H{w-20}" stroke="{GREY}" stroke-width="3"/><path d="{d}" fill="none" stroke="{L}" stroke-width="4" clip-path="url(#pc)"/>'
        s = f'<defs><clipPath id="pc"><rect x="0" y="0" width="{x1+40}" height="{h}"/></clipPath></defs>' + s
        s += f'<path d="M{x1+38} {base}H{w-20}" stroke="{CH}" stroke-width="3"/>'
        t, tw, _ = pixword('64%', 0, 0, 3, CH); s += sub(x1 - tw - 4, base - 54, t); return s, W
    if kind == 'pack':
        s = f'<rect x="56" y="10" width="160" height="150" fill="{L}" stroke="{INK}" stroke-width="2"/>'
        s += sub(56, 10, f'<g clip-path="url(#pk)">{drift(160, 150, 12, "br", .8, CH, None, 0, seed=3)}</g>').replace('<g clip', '<defs><clipPath id="pk"><rect width="160" height="150"/></clipPath></defs><g clip', 1)
        base = 62; d = shoulder(160, base, [(84, 140, 16)])
        s += sub(56, 10, f'<path d="{d}" fill="none" stroke="{CH}" stroke-width="2.5" clip-path="url(#pk)"/>' + sub(88, 50, pixword('R36S', 0, 0, 1.4, CH)[0]))
        s += f'<path d="M216 10L234 0V140L216 160Z" fill="#a9d94c" stroke="{INK}" stroke-width="2"/><path d="M56 10L74 0H234L216 10Z" fill="#ddff99" stroke="{INK}" stroke-width="2"/>'
        return s, MW
    if kind == 'live':
        base = 96; d = shoulder(w, base, [(118, 132, 22)], ease=.8)
        s = f'<path d="{d}" fill="none" stroke="{L}" stroke-width="3"/>' + lit(px(196, base - 22, 10), L)
        s += sub(212, base - 22, pixword('LIVE', 0, 0, 1.3, L)[0]); return s, DEEP


dm = {k: A(f'r2_b1_{k}', 272, 170, *demo(k)) for k in ['edge', 'timer', 'progress', 'pack', 'live']}
jobs = [('edge', 'Section edge', 'Ends a section. The tab holds a label.'), ('timer', 'Drop timer', 'Holds the countdown. Lime: it is live.'),
        ('progress', 'Progress', 'Loading, repair status, Refuel.'), ('pack', 'Packaging band', 'One band holds the model number.'),
        ('live', 'Live pulse', 'A short blip for live and in-stock.')]
cards = ''.join(f'<div style="width: 272px">{img(dm[k], 272, 170, "outline: 1px solid #ddd")}{lab(t, s_)}</div>' for k, t, s_ in jobs)
body = head('CORE B · SHOULDER LINE · RULES', 'One line, five jobs',
            'Taken from the homepage drop-timer tab: a line that steps up, holds something, and steps back down.', 'white')
body += at(72, 228, f'<div style="display: flex; gap: 24px">{cards}</div>')
body += at(72, 530, rules(['<b>One shoulder line per layout.</b> Never stacked, never repeated as a texture.',
                           '<b>It always holds something:</b> a label, timer, price, progress or model number.',
                           '<b>Line only:</b> 2 to 4 px. A fill below is allowed only as a section edge.'], V, 19), 700)
body += at(828, 530, rules(['<b>Lime only when live:</b> timers, progress, live. Otherwise violet or charcoal.',
                            '<b>Never behind text</b> and never on top of a pixel pattern.',
                            '<b>Shoulder slope</b> = 1.4 × its height. Corners are eased, never sharp.'], V, 19, start=3), 700)
board('r2-b1-shoulder-rules.dc.html', 'Shoulder Line · one line, five jobs', 'white', body, X(0), y)


def dont(kind):
    w, h = 300, 168; s = f'<rect width="{w}" height="{h}" fill="{W}"/>'
    if kind == 'stack':
        rnd = random.Random(3)
        for k in range(6): s += f'<path d="{shoulder(w, 30 + k * 24, rand_plats(w, rnd, 3, 8, 14, 20, 50))}" fill="none" stroke="{V}" stroke-width="3"/>'
    if kind == 'text':
        s += ''.join(f'<rect x="30" y="{40+k*22}" width="{200 - k * 30}" height="12" fill="{CH}"/>' for k in range(5))
        s += f'<path d="{shoulder(w, 84, [(90, 180, 20)])}" fill="none" stroke="{L}" stroke-width="4"/>'
    if kind == 'empty':
        s += f'<path d="{shoulder(w, 100, [(60, 140, 30)])}" fill="none" stroke="{L}" stroke-width="3"/><path d="{shoulder(w, 100, [(190, 250, -24)])}" fill="none" stroke="{L}" stroke-width="3" opacity="0"/>'
        s += ''.join(f'<rect x="{30+i*86}" y="126" width="72" height="26" fill="{MW}"/>' for i in range(3))
    s += f'<circle cx="{w-24}" cy="24" r="14" fill="{CH}"/><path d="M{w-30} 18L{w-18} 30M{w-18} 18L{w-30} 30" stroke="{MW}" stroke-width="3"/>'
    return A(f'r2_b2_{kind}', w, h, s)


dn = ''.join(f'<div style="display: flex; gap: 20px; align-items: center; margin-bottom: 22px">{img(dont(k), 300, 168, "outline: 1px solid #ddd")}'
             f'<div style="width: 170px">{lab(t, s_, 17)}</div></div>' for k, t, s_ in
             [('stack', 'Not a texture', 'Stacked lines turn it into noise.'), ('text', 'Not behind text', 'It cuts through words.'),
              ('empty', 'Not empty', 'A tab that holds nothing. Lime when nothing is live.')])
# in-use: website section
WW, WH = 900, 600
s = stage(WW, 330, 'night', 'wu') + product(WW * .72, 300, 70, 'both', 'light', 'wp')
base = 330; d = shoulder(WW, base, [(WW - 380, WW - 120, -44)])
s += f'<path d="{d}V{WH+20}H-20Z" fill="{W}"/><path d="{d}" fill="none" stroke="{L}" stroke-width="3"/>'
t, tw, _ = pixword('ENDS 02:14:09', 0, 0, 2.6, CH); s += sub(WW - 250 - tw / 2, base + 12, t)
s += ''.join(f'<rect x="{40+i*280}" y="410" width="250" height="150" fill="{MW}"/><rect x="{40+i*280}" y="572" width="160" height="12" fill="{GREY}"/>' for i in range(3))
web = A('r2_b2_web', WW, WH, s)
body = head('CORE B · SHOULDER LINE · DO AND DON’T', 'Where it goes, where it doesn’t', '', 'white')
body += at(72, 196, dn)
body += at(628, 196, img(web, 900, 600, 'outline: 1px solid #ddd') +
           f'<div style="position: absolute; left: 44px; top: 60px; color: {MW}"><div style="font-size: 13px; font-weight: 700; letter-spacing: 1.5px; color: {L}">FRIDAY DROP</div>'
           f'<div style="font-size: 44px; font-weight: 800; line-height: 1.02; letter-spacing: -1px; margin-top: 10px">Pre-owned<br>consoles</div>{btn("Shop the drop", L, CH, 16)}</div>')
body += at(628, 812, '<div style="font-size: 16px; opacity: .75">In use: the section edge holds the drop timer, in lime because it is live. One line on the page.</div>', 900)
board('r2-b2-shoulder-use.dc.html', 'Shoulder Line · do and don’t', 'white', body, X(1), y)

# ================================================================== ROW 3 · Services
y = row(3, 'Services · each service owns one pattern and one lead colour. Clean services lead with white')
cols = ''
for k, n, j, g, p, gl, face, idea in SERV:
    tall = A(f'r2_s0_{k}', 540, 700, PATS[p][1](540, 700) + raised_icon(gl, 40, 40, 150, face=face), g)
    cols += f'<div style="width: 268px">{img(tall, 268, 348, "outline: 1px solid #ddd" if g == W else "")}{lab(n, j)}<div style="margin-top: 8px">{leadchip(g)}</div>' \
            f'<div style="font-size: 14px; line-height: 1.4; margin-top: 8px; opacity: .78">{idea}</div></div>'
body = head('SERVICES · OVERVIEW', 'Five services, five patterns',
            'Buyback, Renew and Console Doctor are about trust, so they lead with white and stay calm. Game Refuel and Rentals are about play, so they lead dark and lime.', 'white')
body += at(72, 250, f'<div style="display: flex; gap: 29px">{cols}</div>')
board('r2-s0-services.dc.html', 'Services · overview', 'white', body, X(0), y)


def svc_mock(k):
    card = 'clip-path: polygon(0 0, 100% 0, 100% calc(100% - 22px), calc(100% - 22px) 100%, 0 100%); '
    if k == 'fix':
        steps = ''.join(f'<div style="flex: 1; height: 10px; background: {c}"></div>' for c in (V, V, L, GREY))
        return (f'<div style="width: 460px; background: {W}; border: 2px solid {CH}; {card}padding: 26px 30px 30px; box-sizing: border-box">'
                f'<div style="display: flex; justify-content: space-between; font-size: 13px; font-weight: 800; letter-spacing: 1.4px"><span style="color: {V}">CONSOLE DOCTOR</span><span>JOB CD-2418</span></div>'
                f'<div style="font-size: 30px; font-weight: 800; margin-top: 16px">PS5 · HDMI port</div>'
                f'<div style="font-size: 16px; opacity: .7; margin-top: 4px">Diagnosed · parts in stock</div>'
                f'<div style="display: flex; gap: 6px; margin-top: 22px">{steps}</div>'
                f'<div style="display: flex; justify-content: space-between; font-size: 13px; margin-top: 8px; opacity: .7"><span>Received</span><span>Diagnosed</span><span>Repairing</span><span>Ready</span></div>'
                f'<div style="margin-top: 22px; background: {L}; padding: 12px 16px; font-size: 16px; font-weight: 700">Ready by Thursday, 6 pm. We will WhatsApp you.</div></div>')
    if k == 'refuel':
        bar_ = ''.join(f'<div style="flex: 1; height: {20 + i * 7}px; background: {L if i < 6 else "#3a3a42"}; align-self: flex-end"></div>' for i in range(9))
        return (f'<div style="width: 460px; background: #1b1a1c; color: {MW}; {card}padding: 26px 30px 30px; box-sizing: border-box">'
                f'<div style="font-size: 13px; font-weight: 800; letter-spacing: 1.4px; color: {L}">GAME REFUEL · LOADING</div>'
                f'<div style="font-size: 30px; font-weight: 800; margin-top: 14px">Racing pack · 6 games</div>'
                f'<div style="display: flex; gap: 6px; height: 90px; margin-top: 22px">{bar_}</div>'
                f'<div style="display: flex; justify-content: space-between; margin-top: 14px; font-size: 16px"><span>4 of 6 loaded</span><b style="color: {L}">64%</b></div>'
                f'{btn("Refuel another pack", L, CH, 16)}</div>')
    if k == 'swap':
        li = ''.join(f'<div style="display: flex; justify-content: space-between; padding: 9px 0; border-bottom: 1px solid #e3e3e8; font-size: 16px"><span>{a}</span><b>{b}</b></div>'
                     for a, b in [('Powers on, all ports work', 'Yes'), ('Body condition', 'Good'), ('Box and pad included', 'Yes')])
        return (f'<div style="width: 460px; background: {W}; border: 1px solid #d9d9de; {card}padding: 26px 30px 30px; box-sizing: border-box">'
                f'<div style="font-size: 13px; font-weight: 800; letter-spacing: 1.4px; color: {V}">BUYBACK &amp; EXCHANGE · YOUR QUOTE</div>'
                f'<div style="font-size: 26px; font-weight: 800; margin-top: 14px">PS4 Slim · 1 TB</div><div style="margin-top: 10px">{li}</div>'
                f'<div style="display: flex; align-items: baseline; gap: 10px; margin-top: 18px"><span style="font-size: 44px; font-weight: 800; color: {V}">₹14,500</span><span style="font-size: 15px; opacity: .7">instant quote, valid 48 h</span></div>'
                f'{btn("Swap and upgrade", V, MW, 16)}</div>')
    if k == 'lap':
        return (f'<div style="width: 460px; background: {CH}; color: {MW}; {card}padding: 26px 30px 30px; box-sizing: border-box">'
                f'<div style="font-size: 13px; font-weight: 800; letter-spacing: 1.4px; color: {L}">RENTALS · ACTIVE</div>'
                f'<div style="font-size: 30px; font-weight: 800; margin-top: 14px">Handheld + 2 pads</div>'
                f'<div style="display: flex; align-items: center; gap: 20px; margin-top: 18px">{img(A("r2_s4_ring", 120, 120, ring_svg(), None), 110, 110)}'
                f'<div><div style="font-size: 44px; font-weight: 800; color: {L}">3 days</div><div style="font-size: 16px; opacity: .75">left · return by Sunday</div></div></div>'
                f'{btn("Extend rental", L, CH, 16)}</div>')
    if k == 'checked':
        li = ''.join(f'<div style="display: flex; gap: 10px; align-items: center; padding: 7px 0; font-size: 16px"><span style="width: 16px; height: 16px; background: {V}; display: inline-block"></span>{t}</div>'
                     for t in ['42-point hardware check', 'Cleaned and re-pasted', 'Wiped, updated, tested on 3 games'])
        return (f'<div style="width: 460px; background: {W}; border: 1px solid #d9d9de; {card}padding: 26px 30px 30px; box-sizing: border-box">'
                f'<div style="display: flex; gap: 18px; align-items: center">{img(icon("Renew", V), 84, 84)}<div><div style="font-size: 13px; font-weight: 800; letter-spacing: 1.4px; color: {V}">HG RENEW CERTIFIED</div>'
                f'<div style="font-size: 28px; font-weight: 800; margin-top: 4px">Checked. Like new.</div></div></div>'
                f'<div style="margin-top: 16px">{li}</div>'
                f'<div style="margin-top: 18px; background: {L}; padding: 12px 16px; font-size: 16px; font-weight: 700">6-month warranty · certificate RC-0912</div></div>')


def ring_svg():
    u = 14; g = u / 8; c = u + g; n = 6
    ring = [(i, 0) for i in range(n)] + [(n - 1, j) for j in range(1, n)] + [(i, n - 1) for i in range(n - 2, -1, -1)] + [(0, j) for j in range(n - 2, 0, -1)]
    on = ''.join(px(6 + a * c, 6 + b * c, u) for m, (a, b) in enumerate(ring) if m < 7)
    off = ''.join(px(6 + a * c, 6 + b * c, u) for m, (a, b) in enumerate(ring) if m >= 7)
    return f'<path d="{off}" fill="none" stroke="{MW}" stroke-opacity=".35" stroke-width="1.5"/><path d="{on}" fill="{L}"/>'


SVCOPY = {
    'fix': ('We open it, find it, fix it.', ['Lead: white. Grid lines in light grey.', 'One bracketed zone per layout, never more.', 'Violet = fixed parts. One lime pixel = the fix.']),
    'refuel': ('Load up. Play more.', ['Lead: dark. Columns in violet.', 'Lime tops are games loaded. Use as a progress bar.', 'Columns always rise left to right.']),
    'swap': ('Fair price. Fast swap.', ['Lead: white. Violet in, charcoal out.', 'Chevrons stay in calm rows, no dissolve.', 'Prices in Host Grotesk, never in pixel type.']),
    'lap': ('Play it for a weekend.', ['Lead: lime. Loops in charcoal.', 'Each loop is partly filled, like time left.', 'Use one loop alone as the time-left meter.']),
    'checked': ('Pre-owned. Properly checked.', ['Lead: white. Rows fill violet.', 'Every row ends on one lime pass pixel.', 'Seal = raised Renew icon on violet.']),
}
for i, (k, n, j, g, p, gl, face, idea) in enumerate(SERV):
    tag, rl = SVCOPY[k]
    dark = g == CH; th = 'dark' if dark else ('lime' if g == L else 'white')
    fg = MW if dark else CH; kc = L if dark else V
    pw, ph = 860, 796
    panel = A(f'r2_s{i+1}_panel', pw, ph, sub(0, 340, PATS[p][1](pw, ph - 340)) + raised_icon(gl, pw - 230, 150, 170, face=face), g)
    body = img(panel, pw, ph, 'position: absolute; left: 0; top: 0' + ('; outline: 1px solid #ddd' if g == W else ''))
    body += at(64, 56, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {kc}">SERVICE 0{i+1} · {j.upper()}</div>'
               f'<div style="font-size: 76px; font-weight: 800; letter-spacing: -2.5px; line-height: .98; margin-top: 14px; color: {fg}; max-width: 560px">{n}</div>'
               f'<div style="font-size: 24px; margin-top: 16px; color: {fg}; opacity: .85">{tag}</div>', 600)
    side_bg = MW if g == W else W
    body += f'<div style="position: absolute; left: {pw}px; top: 0; right: 0; bottom: 0; background: {side_bg}; color: {CH}"></div>'
    body += at(pw + 70, 56, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}">IN USE</div><div style="margin-top: 16px">{svc_mock(k)}</div>', 480, f'color: {CH}')
    body += at(pw + 70, 580, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}">RULES · {PATS[p][2].upper()} PATTERN</div>' + rules(rl, V, 16), 600, f'color: {CH}')
    body += at(pw + 70, 850, f'<div style="font-size: 14px; color: {CH}; opacity: .6">{n} · by Happy Gaming World</div>')
    board(f'r2-s{i+1}-{k}.dc.html', f'Service · {n.replace("&amp;", "&")}', th if g != W else 'white', body, X(i + 1), y)

# ================================================================== ROW 4 · Own-brand families
y = row(4, 'Own brands · four families, one pattern each. Every brand gets a monogram tile; HGW endorses')
BR = {
    'tv': [('Memoria', 'ME', 'M8', 'Where Memories Come to Play!'), ('PowerRush', 'PR', 'M15', ''), ('BoomPlay', 'BP', 'GD30', ''),
           ('TimeWarp', 'TW', 'M33', ''), ('BlastX', 'BX', 'M22', ''), ('ShockPlay', 'SP', 'P15 · Extreme AV/HDMI', ''),
           ('FunRoots', 'FR', 'GS5 Mini', ''), ('HappyNest', 'HN', 'GS5 Pro', ''), ('GamePop', 'GP', 'P15', ''),
           ('NexPlay', 'NP', 'M88', ''), ('SmilesBox', 'SB', 'H7 · iPlay Plus', '')],
    'handheld': [('PlayBro', 'PB', 'R36S', 'Your Game. Your Bro. Always Ready to Play!'), ('PlayBro Ultra', 'PU', 'R36 Ultra', ''),
                 ('PlayBFF', 'BF', 'S10', ''), ('HappyHands', 'HH', 'P5', ''), ('RewindX', 'RX', 'SUP', ''),
                 ('RetroSoul', 'RS', 'G5 · 4in1 Mix Pro (tbc)', ''), ('PlayPort', 'PP', 'R46S · G7 · X7M · G620', '')],
    'pad': [('CoreSense', 'CS', 'Gamepad', ''), ('Hypersense', 'HS', 'Gamepad', ''),
            ('NexForce', 'NF', 'Gamepad', 'Premium Feel. Unstoppable Performance. Smart Value.'), ('SmilesBox', 'SB', 'x3 · v8 multi-device', '')],
    'panel': [('PicXL', 'PX', 'Essential Series', 'Gaming TVs'), ('PicXL', 'PX', 'Comfort Series', 'Gaming TVs'),
              ('FamilyQuest', 'FQ', 'Projector M300 Max', '')],
}
FAMPAT = {'tv': lambda w, h: scan(w, h, max(5, w // 34), V, L, seed=4, fade='r', reach=1.2),
          'handheld': lambda w, h: drift(w, h, max(12, w // 7), 'br', .9, CH, None, 0, seed=5, mega=False),
          'pad': lambda w, h: pad(w, h, max(5, w // 26), MW, CH, seed=2, fade='r', reach=1.2),
          'panel': lambda w, h: fm_panel(w, h, max(5, w // 32))}
MONO = {}


def mono(fk, m, face, lc, s=200):
    key = f'{fk}_{m}'
    if key in MONO: return MONO[key]
    t = s * .8; x0 = s * .06; cut = t * .2; elev = t * .08; out = ''
    k = elev
    while k > 0: out += f'<path d="{tile_path(x0 + k, x0 + k, t, cut)}" fill="{INK}"/>'; k -= max(1, elev / 6)
    out += f'<defs><clipPath id="mc"><path d="{tile_path(x0, x0, t, cut)}"/></clipPath></defs>'
    out += f'<path d="{tile_path(x0, x0, t, cut)}" fill="{face}"/>'
    out += f'<g clip-path="url(#mc)">{sub(x0, x0 + t * .56, FAMPAT[fk](t, t * .44))}</g>'
    out += f'<path d="{tile_path(x0, x0, t, cut)}" fill="none" stroke="{INK}" stroke-width="{s*.025:.1f}"/>'
    u = fit_u(m, t * .74, t * .34, bold=True)
    out += sub(x0 + t * .11, x0 + t * .11, pixword(m, 0, 0, u, lc, bold=True)[0])
    MONO[key] = A(f'r2_mono_{key.lower()}', s, s, out); return MONO[key]


fcols = ''
for fk, fn_, g, p, gl, face, lc, idea in FAM:
    tall = A(f'r2_f0_{fk}', 540, 300, PATS[p][1](540, 300), g)
    names = ''.join(f'<div style="display: flex; gap: 10px; align-items: center; padding: 3px 0; border-bottom: 1px solid #eee; font-size: 14px">'
                    f'<b style="min-width: 108px">{b}</b><span style="opacity: .7">{md}</span></div>' for b, m, md, tg in BR[fk])
    fcols += (f'<div style="width: 344px">{img(tall, 344, 150, "outline: 1px solid #ddd" if g == W else "")}{lab(fn_, f"{PATS[p][2]} pattern · {len(BR[fk])} lines")}'
              f'<div style="margin-top: 6px">{leadchip(g)}</div><div style="margin-top: 10px">{names}</div></div>')
body = head('OWN BRANDS · PORTFOLIO', 'Four families, not twenty-three brands', '', 'white')
body += at(72, 160, f'<div style="display: flex; gap: 26px">{fcols}</div>')
flags = [('Same model code, two brands', 'ShockPlay P15 and GamePop P15.'),
         ('Same base unit, two names', 'FunRoots GS5 Mini and HappyNest GS5 Pro.'),
         ('One name, three families', 'SmilesBox is a TV console, a multi-device pad and a 5in1 (to confirm).'),
         ('Seven "Play" names', 'PlayBro, PlayBFF, PlayPort, NexPlay, BoomPlay, ShockPlay, GamePop. Hard to tell apart on a shelf.')]
body += at(72, 712, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}">FLAGGED FOR LATER · NO RENAMING NOW</div>'
           f'<div style="display: flex; gap: 26px; margin-top: 12px">' + ''.join(
               f'<div style="width: 344px; background: {MW}; padding: 14px 16px; box-sizing: border-box; height: 104px"><div style="font-size: 16px; font-weight: 800">{a}</div>'
               f'<div style="font-size: 14px; line-height: 1.4; margin-top: 4px; opacity: .78">{b}</div></div>' for a, b in flags) + '</div>', 1456)
board('r2-f0-portfolio.dc.html', 'Own brands · portfolio', 'white', body, X(0), y)

for i, (fk, fn_, g, p, gl, face, lc, idea) in enumerate(FAM):
    dark = g in (CH, V); fg = MW if dark else CH; kc = L if dark else V
    pw, ph = 640, 900
    panel = A(f'r2_f{i+1}_panel', pw, ph, sub(0, 500, PATS[p][1](pw, ph - 500)) + raised_icon(gl, pw - 210, 340, 150, face={CH: V, L: W, V: L, W: L}[g]), g)
    body = img(panel, pw, ph, 'position: absolute; left: 0; top: 0')
    body += at(64, 56, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {kc}">OWN-BRAND FAMILY 0{i+1}</div>'
               f'<div style="font-size: 64px; font-weight: 800; letter-spacing: -2px; line-height: 1; margin-top: 14px; color: {fg}">{fn_}</div>'
               f'<div style="font-size: 19px; line-height: 1.4; margin-top: 16px; color: {fg}; opacity: .85; max-width: 400px">{idea}</div>', 480)
    br = BR[fk]; n = len(br); cols = 3 if n > 4 else 2; tsz = {11: 104, 7: 128}.get(n, 168)
    cells_ = ''
    for b, m, md, tg in br:
        tl = f'<div style="font-size: 13px; font-style: italic; margin-top: 4px; opacity: .8">“{tg}”</div>' if tg and tg[0].isupper() and '.' in tg or '!' in tg else ''
        cells_ += (f'<div style="display: flex; gap: 14px; align-items: flex-start; width: {860 // cols - 20}px">{img(mono(fk, m, face, lc), tsz, tsz)}'
                   f'<div style="padding-top: 6px"><div style="font-size: {20 if n > 6 else 24}px; font-weight: 800">{b}</div>'
                   f'<div style="font-size: 14px; opacity: .7; margin-top: 2px">{md}</div>{tl}</div></div>')
    body += at(pw + 70, 56, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}">BRANDS IN THIS FAMILY · MONOGRAM TILES</div>'
               f'<div style="display: grid; grid-template-columns: repeat({cols}, max-content); gap: {34 if n > 6 else 48}px 20px; margin-top: 26px">{cells_}</div>', 880)
    body += at(pw + 70, 770, rules(['Tile = family colour + family pattern from the corner + two pixel letters.',
                                    'Name in Host Grotesk. Model is a suffix. “by Happy Gaming World” endorses.'], V, 16), 860)
    board(f'r2-f{i+1}-{fk}.dc.html', f'Own brands · {fn_}', 'white', body, X(i + 1), y)


# packaging line-up
def box(fk, g, face, lc, m, model):
    FW, FH, dx, dy = 280, 380, 56, 38; x0, y0 = 0, dy
    shade = {CH: '#151416', L: '#a9d94c', V: V_DK, W: '#d9d9de'}[g]; top = {CH: '#3a393c', L: '#ddff99', V: V_LT, W: '#ffffff'}[g]
    s = f'<ellipse cx="{FW/2+30}" cy="{y0+FH+14}" rx="190" ry="14" fill="#000" opacity=".12"/>'
    s += f'<path d="M{FW} {y0}L{FW+dx} {y0-dy}V{y0+FH-dy}L{FW} {y0+FH}Z" fill="{shade}" stroke="{INK}" stroke-width="2"/>'
    s += f'<path d="M0 {y0}L{dx} {y0-dy}H{FW+dx}L{FW} {y0}Z" fill="{top}" stroke="{INK}" stroke-width="2"/>'
    s += f'<defs><clipPath id="bf"><rect x="0" y="{y0}" width="{FW}" height="{FH}"/></clipPath></defs><rect x="0" y="{y0}" width="{FW}" height="{FH}" fill="{g}"/>'
    s += f'<g clip-path="url(#bf)">{sub(0, y0 + 216, FAMPAT[fk](FW, FH - 216))}</g>'
    base = y0 + 200; lc2 = L if g in (CH, V) else CH
    d = shoulder(FW, base, [(150, 250, 22)])
    s += f'<g clip-path="url(#bf)"><path d="{d}" fill="none" stroke="{lc2}" stroke-width="3"/></g>'
    t, tw, _ = pixword(model.upper(), 0, 0, 2, lc2); s += sub(200 - tw / 2, base - 19.5, t)
    s += f'<rect x="0" y="{y0}" width="{FW}" height="{FH}" fill="none" stroke="{INK}" stroke-width="2"/>'
    return A(f'r2_f5_box_{fk}', FW + dx + 40, FH + dy + 40, s)


BX = [('tv', 'Memoria', 'ME', 'M8', 'Where Memories Come to Play!'), ('handheld', 'PlayBro', 'PB', 'R36S', 'Your Game. Your Bro.'),
      ('pad', 'NexForce', 'NF', 'Gamepad', 'Premium Feel. Smart Value.'), ('panel', 'PicXL', 'PX', 'Essential', 'Gaming TV')]
bx = ''
for fk, b, m, md, tg in BX:
    _, fn_, g, p, gl, face, lc, _ = next(f for f in FAM if f[0] == fk)
    fg = MW if g in (CH, V) else CH
    bx += (f'<div style="position: relative; width: 340px; height: 470px">{img(box(fk, g, face, lc, m, md), 376, 458)}'
           f'<div style="position: absolute; left: 18px; top: 56px; width: 250px; color: {fg}">{img(mono(fk, m, face, lc), 64, 64)}'
           f'<div style="font-size: 30px; font-weight: 800; letter-spacing: -.5px; margin-top: 8px; line-height: 1">{b}</div>'
           f'<div style="font-size: 13px; margin-top: 6px; opacity: .85">{tg}</div>'
           f'<div style="font-size: 11px; font-weight: 700; margin-top: 6px; opacity: .7">by Happy Gaming World</div></div></div>')
body = head('OWN BRANDS · PACKAGING', 'The family is the box', '', 'misty')
body += at(72, 170, f'<div style="display: flex; gap: 30px">{bx}</div>')
body += at(72, 670, f'<div style="display: flex; gap: 40px">' +
           '<div style="width: 700px">' + rules(['<b>Family pattern</b> rises from the base of the front face.',
                                                 '<b>Brand</b> = monogram tile + name, top left. Tagline under it.'], V, 17) + '</div>'
           '<div style="width: 700px">' + rules(['<b>Shoulder band</b>: the one line on the box. Its tab holds the model.',
                                                 '<b>HGW</b> endorses in small type. The side panel carries the full logo.'], V, 17, start=2) + '</div></div>', 1456)
board('r2-f5-packaging.dc.html', 'Own brands · packaging', 'misty', body, X(5), y)

# ================================================================== ROW 5 · Raised icons
y = row(5, 'Raised icons · sticker glyphs grown into elevated tiles, from the app icons and the logo’s depth')
F('r2_src_icons.png', f'{KIT}/guidelines/slides/slide-16.png')
st1 = A('r2_i1_s1', 260, 260, f'<path d="{tile_path(40, 40, 170, 34)}" fill="{L}" stroke="{INK}" stroke-width="5"/>')
st2 = A('r2_i1_s2', 260, 260, ''.join(f'<path d="{tile_path(40 + k, 40 + k, 170, 34)}" fill="{INK}"/>' for k in range(14, 0, -2)) +
        f'<path d="{tile_path(40, 40, 170, 34)}" fill="{L}" stroke="{INK}" stroke-width="5"/>')
st3 = A('r2_i1_s3', 260, 260, raised_icon('Refuel', 40, 40, 170, face=L))
steps = ''.join(f'<div style="width: 260px">{img(s_, 260, 260, f"background: {MW}")}{lab(t, d)}</div>' for s_, t, d in
                [(st1, '1 · Chamfer tile', 'The core pixel at icon size. Cut = 20% of the side.'),
                 (st2, '2 · Depth down-right', 'Solid charcoal extrude, 8% of the side. The logo’s depth.'),
                 (st3, '3 · Sticker glyph', 'Glyph with a charcoal outline and its own small depth.')])
body = head('RAISED ICONS · CONSTRUCTION', 'Three steps, all from the logo', '', 'white')
body += at(72, 190, f'<div style="display: flex; gap: 30px; align-items: flex-start">{steps}</div>')
body += at(960, 190, f'{img("@@r2_src_icons.png@@", 568, None, "outline: 1px solid #ddd")}<div style="font-size: 14px; margin-top: 8px; opacity: .7">Source: the elevated app icons in the guidelines.</div>', 568)
body += at(72, 640, rules(['Faces in brand colours only: lime, violet, white or charcoal. Glyph face is always Misty White.',
                           'Depth always goes down-right, like the logo. Never a soft drop shadow.',
                           'Minimum size 40 px. Below that, use the flat glyph without depth.'], V, 18), 820)
board('r2-i1-construction.dc.html', 'Raised icons · construction', 'white', body, X(0), y)


def icrow(label, items):
    cells_ = ''.join(f'<div style="width: 140px; text-align: center">{img(icon(n, f), 132, 132, "margin: 0 auto")}<div style="font-size: 14px; font-weight: 700; margin-top: 4px">{t}</div></div>' for n, f, t in items)
    return (f'<div style="display: flex; align-items: center; gap: 18px; margin-bottom: 22px"><div style="width: 170px; font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}">{label}</div>'
            f'<div style="display: flex; gap: 14px">{cells_}</div></div>')


body = head('RAISED ICONS · SET', 'Services, families, categories', '', 'white')
body += at(72, 180, icrow('SERVICES', [(gl, face, {'fix': 'Repair', 'refuel': 'Refuel', 'swap': 'Buyback', 'lap': 'Rentals', 'checked': 'Renew'}[kk]) for kk, n, j, g, p, gl, face, _ in SERV]) +
           icrow('FAMILIES', [(gl, {CH: CH, L: L, V: V, W: W}[g], fn_.replace('Retro ', '').capitalize().replace('Picxl', 'PicXL').replace('Tv', 'TV')) for _, fn_, g, p, gl, *_ in FAM] + [('Projector', L, 'Projector')]) +
           icrow('CATEGORIES', [(n, f, n.replace('&', '&amp;')) for n, f in CATS]))
board('r2-i2-set.dc.html', 'Raised icons · set', 'white', body, X(1), y)

nav = ''.join(f'<div style="text-align: center; width: 150px">{img(icon(n, f), 84, 84, "margin: 0 auto")}<div style="font-size: 15px; font-weight: 700; margin-top: 6px">{n.replace("&", "&amp;")}</div></div>' for n, f in CATS)
badges = ''.join(f'<div style="display: flex; align-items: center; gap: 12px; background: {bg}; color: {fg}; padding: 10px 18px 10px 10px; margin: 0 14px 14px 0; '
                 f'clip-path: polygon(0 0, 100% 0, 100% calc(100% - 12px), calc(100% - 12px) 100%, 0 100%)">{img(icon(gl, face), 56, 56)}<div><div style="font-size: 17px; font-weight: 800">{t}</div><div style="font-size: 13px; opacity: .75">{s_}</div></div></div>'
                 for gl, face, bg, fg, t, s_ in [('Repair', L, MW, CH, 'Console Doctor', 'Repairs in 48 hours'), ('Refuel', L, CH, MW, 'Game Refuel', 'Load 6 games in a visit'),
                                                  ('Buyback', V, MW, CH, 'Buyback', 'Instant quote in store'), ('Renew', V, L, CH, 'Renew Certified', '6-month warranty')])
pc_stage = A('r2_i3_card', 520, 340, stage(520, 340, 'daylight', 'ic') + product(380, 300, 80, 'console', 'light', 'icp'))
body = head('RAISED ICONS · IN USE', 'Navigation, badges, product cards', '', 'white')
body += at(72, 180, f'<div style="background: {W}; outline: 1px solid #e1e1e6; padding: 22px 10px; display: flex; justify-content: space-between">{nav}</div>', 1456)
body += at(72, 410, f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {V}; margin-bottom: 14px">SERVICE BADGES</div><div style="display: flex; flex-wrap: wrap; width: 820px">{badges}</div>')
body += at(1008, 410, f'<div style="position: relative; width: 520px">{img(pc_stage, 520, 340)}<div style="position: absolute; left: 20px; top: 20px">{img(icon("Renew", V), 84, 84)}</div></div>'
           f'<div style="font-size: 20px; font-weight: 800; margin-top: 12px">PS5 Slim · pre-owned</div><div style="font-size: 15px; opacity: .7; margin-top: 2px">Renew Certified badge sits top left on the card.</div>', 520)
board('r2-i3-in-use.dc.html', 'Raised icons · in use', 'white', body, X(2), y)

# ================================================================== ROW 6 · Gradient stages
y = row(6, 'Gradient stages (replaces Signal Halo) · product placement taken from the homepage deal banners')
ann = A('r2_g1_stage', 860, 484, stage(860, 484, 'night', 'g1') + product(860 * .72, 484 * .86 + 6, 92, 'both', 'light', 'g1p'))
mk = ''.join(f'<div style="position: absolute; left: {x}px; top: {y_}px; width: 34px; height: 34px; background: {L}; color: {CH}; font-weight: 800; font-size: 17px; '
             f'display: flex; align-items: center; justify-content: center; clip-path: polygon(0 0, 100% 0, 100% 72%, 72% 100%, 0 100%)">{n}</div>'
             for n, x, y_ in [(1, 60, 60), (2, 330, 300), (3, 500, 440), (4, 760, 360)])
body = head('GRADIENT STAGES · SOURCE AND RULE', 'A stage for every product', '', 'white')
body += at(72, 180, f'{img("@@src_deals.png@@", 520, None, "outline: 1px solid #ddd")}<div style="font-size: 14px; margin-top: 8px; opacity: .7">Source: the homepage deals banner.</div>', 520)
body += at(640, 180, f'<div style="position: relative">{img(ann, 860, 484)}{mk}</div>', 860)
body += at(640, 690, '<div style="display: flex; gap: 30px">' + ''.join(
    f'<div style="width: 190px"><b style="color: {V}">0{n}</b> <b>{t}</b><div style="font-size: 14px; opacity: .75; margin-top: 4px; line-height: 1.4">{d}</div></div>' for n, t, d in
    [(1, 'Ground', 'Two brand colours, top-left to bottom-right.'), (2, 'Two light arcs', 'Sweep in from the bottom right. Blurred plus a hairline.'),
     (3, 'Floor glow', 'Under the product. Where the eye lands.'), (4, 'Product', 'Right of centre. Text always on the left.')]) + '</div>', 880)
board('r2-g1-source.dc.html', 'Gradient stages · source and rule', 'white', body, X(0), y)

ST = [('night', 'both', 'Night', 'Violet to deep. Default for deals.'), ('lime', 'handheld', 'Lime', 'For GO! moments and handhelds.'),
      ('studio', 'pad', 'Studio', 'Charcoal. Premium pads, Game Refuel.'), ('daylight', 'tv', 'Daylight', 'White. Renew, Buyback, PicXL.'),
      ('split', 'both', 'Split', 'Violet with a lime arc. Launches.'), ('pixel', 'console', 'Pixel horizon', 'The floor rises in Drift pixels.')]
stg = {}
cells_ = ''
for k, prod, t, d in ST:
    tone = 'light'
    stg[k] = A(f'r2_g2_{k}', 912, 512, stage(912, 512, k, 's' + k) + product(912 * .72, 512 * .86 + 6, 96 if prod != 'tv' else 70, prod, tone, 'p' + k))
    cells_ += f'<div style="width: 456px">{img(stg[k], 456, 256, "outline: 1px solid #ddd" if k == "daylight" else "")}{lab(t, d, 17)}</div>'
body = head('GRADIENT STAGES · LIBRARY', 'Six stages, brand colours only', '', 'white')
body += at(72, 160, f'<div style="display: grid; grid-template-columns: repeat(3, 456px); gap: 22px 44px">{cells_}</div>')
board('r2-g2-library.dc.html', 'Gradient stages · library', 'white', body, X(1), y)

hero = A('r2_g3_hero', 1000, 440, stage(1000, 440, 'night', 'h') + product(760, 400, 120, 'both', 'light', 'hp'))
card = A('r2_g3_card', 400, 440, stage(400, 440, 'lime', 'c') + product(270, 410, 80, 'handheld', 'light', 'cp'))
strip = A('r2_g3_strip', 1456, 200, stage(1456, 200, 'daylight', 'd') + product(1200, 186, 50, 'tv', 'light', 'dp'))
body = head('GRADIENT STAGES · IN USE', 'Deals, launches, product pages', '', 'white')
body += at(72, 170, f'<div style="position: relative">{img(hero, 1000, 440)}<div style="position: absolute; left: 48px; top: 48px; color: {MW}">'
           f'<div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {L}">THIS WEEK’S DEALS</div><div style="font-size: 56px; font-weight: 800; line-height: 1.02; letter-spacing: -1.5px; margin-top: 12px">Up to 40% off<br>pre-owned</div>{btn("Shop deals")}</div>'
           f'<div style="position: absolute; left: 48px; bottom: 34px">{img("@@logo_horizontal-violet-reverse.svg@@", None, 40)}</div></div>', 1000)
body += at(1128, 170, f'<div style="position: relative">{img(card, 400, 440)}<div style="position: absolute; left: 32px; top: 36px; color: {CH}">'
           f'<div style="font-size: 13px; font-weight: 700; letter-spacing: 1.5px; color: {V}">NEW · PLAYBRO R36S</div><div style="font-size: 34px; font-weight: 800; line-height: 1.05; margin-top: 8px">Your game.<br>Your bro.</div></div></div>', 400)
body += at(72, 640, f'<div style="position: relative">{img(strip, 1456, 200, "outline: 1px solid #ddd")}<div style="position: absolute; left: 48px; top: 50px; color: {CH}">'
           f'<div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {V}">PICXL · ESSENTIAL SERIES</div><div style="font-size: 38px; font-weight: 800; letter-spacing: -1px; margin-top: 10px">A TV made for gaming</div></div></div>', 1456)
board('r2-g3-in-use.dc.html', 'Gradient stages · in use', 'white', body, X(2), y)

# ================================================================== ROW 7 · Retro logo
y = row(7, 'Retro logo (replaces 69 Flip) · the same symbol in old print and screen textures')
RT = [('halftone_depth', retro_halftone_depth(uid='a'), W, 'Halftone depth', 'The 3D depth printed as comic dots.'),
      ('halftone_face', retro_halftone_face(uid='b'), MW, 'Halftone face', 'A dot ramp across the face, like a print ad.'),
      ('dotmatrix', retro_dotmatrix(uid='c'), CH, 'Dot matrix', 'An LED sign. Only on dark grounds.'),
      ('dither', retro_dither(uid='d'), W, '1-bit dither', 'The depth fades in Bayer steps, like an old handheld.'),
      ('scan', retro_scan(uid='e'), L, 'Scanlines', 'CRT lines across the face.'),
      ('offset', retro_offset(), MW, 'Off-register', 'Violet and lime plates knocked out of line.')]
rc = ''.join(f'<div style="width: 456px">{img(A(f"r2_r1_{k}", 456, 270, sym_at(b, 228, 135, 250), g), 456, 270, "outline: 1px solid #ddd" if g in (W, MW) else "")}{lab(t, d, 17)}</div>' for k, b, g, t, d in RT)
body = head('RETRO LOGO · TREATMENTS', 'The logo, printed like it’s 1994',
            'Same shape, no new symbol. Black and white first. For HG Retro, merch and events, never the main logo.', 'white')
body += at(72, 200, f'<div style="display: grid; grid-template-columns: repeat(3, 456px); gap: 18px 44px">{rc}</div>')
board('r2-r1-treatments.dc.html', 'Retro logo · treatments', 'white', body, X(0), y)

# retro in use
fld = ''
for j in range(5):
    for i in range(5):
        fld += sym_at(retro_dither(uid=f'f{i}{j}', u=6.0), 50 + i * 120 + (60 if j % 2 else 0), 60 + j * 120, 96, -8 if (i + j) % 2 else 8)
field = A('r2_r2_field', 520, 600, fld, MW)
tee_path = 'M150 60L210 40Q260 70 310 40L370 60L440 130L390 180L360 155V560H100V155L70 180L20 130Z'
tee = A('r2_r2_tee', 460, 600, f'<path d="{tee_path}" fill="{CH}"/><path d="M210 20Q260 82 310 40" fill="none" stroke="#3a393c" stroke-width="6"/>' + sym_at(retro_dotmatrix(uid='t', step=6), 230, 270, 210)
        + sub(150, 420, pixword('PLAY ON', 0, 0, 3.2, L, bold=True)[0]), W)
stk = ''
rnd = random.Random(3)
for k, (b, x, y_, s_, r) in enumerate([(retro_halftone_depth(uid='k1'), 120, 120, 170, -10), (retro_offset(), 320, 140, 150, 8),
                                       (retro_scan(uid='k3'), 130, 340, 150, 6), (retro_halftone_face(uid='k4'), 320, 370, 170, -6)]):
    stk += sym_at(f'<path d="{P["sil"]}" fill="{W}" stroke="{W}" stroke-width="34" stroke-linejoin="round"/>' + b, x, y_, s_, r)
stk += sub(60, 500, pixword('GO!', 0, 0, 8, V, bold=True)[0])
sticker = A('r2_r2_stickers', 440, 600, stk, L)
body = head('RETRO LOGO · IN USE', 'Merch, stickers, HG Retro', '', 'white')
body += at(72, 170, f'<div style="display: flex; gap: 28px">'
           f'<div style="width: 520px">{img(field, 520, 600)}{lab("Dither field", "Repeat pattern for HG Retro boxes and bags.")}</div>'
           f'<div style="width: 440px">{img(tee, 440, 600, "outline: 1px solid #ddd; object-fit: cover")}{lab("Event tee", "Dot-matrix logo, lime on charcoal.")}</div>'
           f'<div style="width: 440px">{img(sticker, 440, 600, "object-fit: cover")}{lab("Sticker sheet", "Four treatments, one with a GO!.")}</div></div>')
board('r2-r2-in-use.dc.html', 'Retro logo · in use', 'white', body, X(1), y)

# ================================================================== canvas.json merge
NR = 8
old = json.load(open(f'{S}/cv/build/project/canvas.json'))
OFF = Y0 + NR * ROW + 400
cv = copy.deepcopy(old)
for k, b in cv['boards'].items(): b['y'] += OFF
for k, n in cv['notes'].items(): n['y'] += OFF
cv['notes']['r1_archive'] = {'x': 0, 'y': OFF - 500, 'text': 'ARCHIVE · Round 1 concepts, kept for reference. Review notes are on the Round 2 overview.', 'kind': 'title1', 'maxW': 11680}
cv['boards'] = {**boards, **cv['boards']}
cv['notes'] = {**notes, **cv['notes']}
cv['order'] = order + [o for o in old['order'] if o not in boards]
cv['title'] = 'HGW pattern system'
json.dump(cv, open(f'{PR}/canvas.json', 'w'), indent=1)
json.dump(assets, open(f'{S}/r2/assets.json', 'w'))
print(len(order), 'boards;', len(assets), 'assets')
