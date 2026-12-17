"""Round 3 boards: the system rebuilt from the logo, gradients, own-brand nameplates with full names,
comic-dot retro logo. Assets -> scratchpad/r3/assets (@@tokens@@), boards -> scratchpad/r3/build/project.
Rounds 1 and 2 stay on the canvas below as archives."""
import os, sys, json, shutil, copy, random, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from r3lib import *
from newpat import doc

S = '/tmp/claude-0/s/658874784539/scratchpad'
AS, PR = f'{S}/r3/assets', f'{S}/r3/build/project'
for d in (AS, PR):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
assets = []


def A(name, w, h, body, bg=None):
    assert '<text' not in body
    open(f'{AS}/{name}.svg', 'w').write(doc(w, h, body, bg)); assets.append(f'{name}.svg'); return f'@@{name}.svg@@'


def sub(x, y, b): return f'<g transform="translate({x} {y})">{b}</g>'


# ------------------------------------------------------------------ html helpers
FONTCSS = ''.join(f'@font-face{{font-family:HG;font-weight:{w};src:url(@@hg{w}.ttf@@)}}' for w in (400, 700, 800))
BW, BH = 1600, 900
boards, order, notes = {}, [], {}
THEME = {'white': (W, CH, V), 'misty': (MW, CH, V), 'dark': (CH, MW, L), 'lime': (L, CH, V), 'violet': (V, MW, L)}


def board(fname, title, theme, body, x, y, bg=None):
    b0, fg, _ = THEME[theme]; bg = bg or b0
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
    return f'<div style="position: absolute; left: {x}px; top: {y}px; {f"width: {w}px; " if w else ""}{st}">{inner}</div>'


def head(kicker, title, lead='', theme='white', w=1250):
    _, fg, kc = THEME[theme]
    ld = f'<p style="margin: 12px 0 0; font-size: 20px; line-height: 1.45; max-width: {w}px; opacity: .8">{lead}</p>' if lead else ''
    return (f'<div style="position: absolute; left: 72px; top: 52px; right: 72px; color: {fg}">'
            f'<div style="font-size: 14px; font-weight: 700; letter-spacing: 1.5px; color: {kc}">{kicker}</div>'
            f'<h1 style="margin: 10px 0 0; font-size: 50px; line-height: 1.05; font-weight: 800; letter-spacing: -1.5px">{title}</h1>{ld}</div>')


def lab(t, s='', size=19):
    sd = f'<div style="margin-top: 4px; font-size: 14px; line-height: 1.4; opacity: .75">{s}</div>' if s else ''
    return f'<div style="margin-top: 10px; font-size: {size}px; font-weight: 700">{t}</div>{sd}'


def rules(items, col=V, size=18, line='rgba(0,0,0,.12)', start=0):
    return ''.join(f'<div style="display: flex; gap: 14px; align-items: baseline; padding: 10px 0; border-bottom: 1px solid {line}; font-size: {size}px; line-height: 1.35">'
                   f'<b style="color: {col}; min-width: 26px">{i+1+start:02d}</b><div>{r}</div></div>' for i, r in enumerate(items))


def kick(t, c=V): return f'<div style="font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: {c}">{t}</div>'


def btn(t, bg=L, fg=CH, ink=INK, size=18):
    return (f'<div style="display: inline-block; margin-top: 22px; background: {bg}; color: {fg}; font-weight: 800; font-size: {size}px; padding: 12px 22px; '
            f'border: 2px solid {ink}; border-radius: {size}px 6px 6px 6px; box-shadow: {",".join(f"{i}px {i}px 0 {ink}" for i in range(1, 5))}">{t}</div>')


# ------------------------------------------------------------------ gradients (CSS): lit from top-left, shaded bottom-right, like the logo's depth
GR = {
    'glow': ('Violet Glow', f'linear-gradient(135deg, {V_LT} 0%, {V} 45%, {V_DK} 100%)', 'Master brand, deals, gamepads'),
    'dusk': ('Dusk', f'linear-gradient(135deg, {V_DK} 0%, #2a1a6e 40%, {CH} 100%)', 'Night drops, retro TV consoles'),
    'lime': ('Lime Light', f'linear-gradient(135deg, #F4FFDC 0%, #DDFF9A 40%, {L} 100%)', 'Handhelds, GO! moments, rentals'),
    'studio': ('Studio White', f'linear-gradient(135deg, #FFFFFF 0%, {MW} 60%, #E4E4EA 100%)', 'Services: Buyback, Renew, Console Doctor'),
    'pop': ('Pop Glow', f'radial-gradient(circle at 78% 80%, rgba(202,255,97,.85) 0%, rgba(202,255,97,0) 38%), linear-gradient(135deg, {V} 0%, {V_DK} 100%)', 'Launches. Lime only as light, never mixed'),
}


def ground(k, w, h, st=''):
    return f'<div style="width: {w}px; height: {h}px; background: {GR[k][1]}; {st}"></div>'


# ------------------------------------------------------------------ nameplates (full names, CSS so the type stays live)
def plate(name, face=MW, ink=INK, fs=40, kind='6', rot=-6, tab=None, tabbg=L, tabfg=CH):
    big, sm = fs * 1.05, fs * .26
    rad = f'{big:.0f}px {sm:.0f}px {sm:.0f}px {sm:.0f}px' if kind == '6' else f'{sm:.0f}px {sm:.0f}px {big:.0f}px {sm:.0f}px'
    d = max(3, round(fs * .16)); sh = ','.join(f'{i}px {i}px 0 {ink}' for i in range(1, d + 1)); bw = max(2, round(fs * .07))
    t = (f'<div style="position: absolute; right: {fs*.35:.0f}px; top: {-fs*.36:.0f}px; background: {tabbg}; color: {tabfg}; font-size: {max(11, fs*.28):.0f}px; '
         f'font-weight: 800; letter-spacing: .5px; padding: 3px 9px; border: 2px solid {ink}; border-radius: 99px; white-space: nowrap">{tab}</div>') if tab else ''
    return (f'<div style="display: inline-block; position: relative; transform: rotate({rot}deg)">'
            f'<div style="background: {face}; color: {ink}; border: {bw}px solid {ink}; border-radius: {rad}; box-shadow: {sh}; '
            f'padding: {fs*.2:.0f}px {fs*.5:.0f}px {fs*.24:.0f}px; font-size: {fs}px; font-weight: 800; letter-spacing: -.02em; line-height: 1.05; white-space: nowrap">{name}</div>{t}</div>')


ENDORSE = lambda col=CH, sym='@@logo_symbol.png@@', size=14: (f'<div style="display: flex; align-items: center; gap: 8px; font-size: {size}px; font-weight: 700; color: {col}">'
                                                              f'{img(sym, size * 2.1, None)}by Happy Gaming World</div>')

ROW = 1400; Y0 = 250


def row(i, text):
    y = Y0 + i * ROW; notes[f'r3_row{i}'] = {'x': 0, 'y': y - 250, 'text': text, 'kind': 'title1', 'maxW': 11680}; return y


def X(i): return i * 1680


# ================================================================== ROW 0 · from the logo
y = row(0, 'Round 3 · From the logo: one pad shape, its depth, its tilt, its curl. Everything else is cut from these')

SYM = A('r3_sym', 600, 540, sym_at(symbol(), 300, 270, 600))
FEAT = [  # key, title, from, becomes
    ('shape', 'The pad', 'Each controller is a slab with one big round corner (the bowl of the 6 and the 9) and three small ones.', 'The core tile. Replaces the cut-corner pixel.'),
    ('depth', 'The depth', 'A solid drop down-right in the ink colour. It makes the mark feel like a toy you can press.', 'Raised icons, nameplates, buttons, boxes.'),
    ('tilt', 'The tilt', 'Both pads lean about 12°. Two players, side by side, leaning in.', 'One tilt for tiles, stickers and nameplates.'),
    ('curl', 'The curl', 'The hooks that turn the pads into a 6 and a 9. They read as a smile: the Happy.', 'A small accent and the handhelds pattern.'),
    ('controls', 'The controls', 'The D-pad and the four-button cluster.', 'The gamepads pattern.'),
    ('face', 'The sticker face', 'Misty White face, ink outline. The white never changes.', 'Every tile face and nameplate face.'),
]
FI = {
    'shape': A('r3_f_shape', 160, 160, f'<path d="{padtile(22, 22, 116, kind="6")}" fill="none" stroke="{INK}" stroke-width="5"/>'),
    'depth': A('r3_f_depth', 160, 160, poptile(18, 18, 112, MW, INK, '6', 0)),
    'tilt': A('r3_f_tilt', 160, 160, f'<path d="M20 130H140" stroke="{GREY}" stroke-width="3"/><path d="M30 130L140 {130 - 110*math.tan(math.radians(12)):.0f}" stroke="{V}" stroke-width="3" stroke-dasharray="6 5"/>' + poptile(36, 20, 92, MW, INK, '6')),
    'curl': A('r3_f_curl', 160, 160, curl(84, 86, 120, INK)),
    'controls': A('r3_f_controls', 160, 160, dpad(52, 82, 78, INK) + buttons(116, 80, 62, INK, MW)),
    'face': A('r3_f_face', 160, 160, f'<path d="{padtile(22, 22, 116, kind="9")}" fill="{MW}" stroke="{INK}" stroke-width="7"/>'),
}
cells = ''.join(f'<div style="display: flex; gap: 16px; width: 430px">{img(FI[k], 96, 96, "flex: none")}<div><div style="font-size: 13px; font-weight: 800; color: {V}">0{i+1}</div>'
                f'<div style="font-size: 19px; font-weight: 800">{t}</div><div style="font-size: 14px; line-height: 1.4; opacity: .8; margin-top: 3px">{f}</div>'
                f'<div style="font-size: 14px; line-height: 1.4; margin-top: 5px"><b style="color: {V}">→</b> {b}</div></div></div>' for i, (k, t, f, b) in enumerate(FEAT))
mk = ''.join(f'<div style="position: absolute; left: {x}px; top: {y_}px; width: 32px; height: 32px; border-radius: 16px 5px 5px 5px; background: {L}; border: 2px solid {INK}; '
             f'box-shadow: 2px 2px 0 {INK}, 3px 3px 0 {INK}; font-weight: 800; font-size: 15px; display: flex; align-items: center; justify-content: center">{n}</div>'
             for n, x, y_ in [(1, 40, 60), (2, 90, 352), (3, 4, 215), (4, 352, 318), (5, 120, 260), (6, 420, 170)])
body = head('ROUND 3 · THE BRAND STORY', 'Two players, one world',
            'Happy Gaming World is where people come to play together. The logo says it: two controllers reading 6 and 9, leaning into each other. '
            'So the system is cut from those two pads, not from the website.', 'white', 1400)
body += at(90, 250, f'<div style="position: relative">{img(SYM, 480, 432)}{mk}</div>', 480)
body += at(640, 238, f'<div style="display: grid; grid-template-columns: 430px 430px; gap: 26px 28px">{cells}</div>', 900)
board('r3-l1-story.dc.html', 'From the logo · brand story', 'white', body, X(0), y)

# L2 the pad tile
six = A('r3_l2_six', 300, 300, sym_at(sym_part('6', 'c6', symbol()), 165, 150, 300))
cons = (f'<g transform="translate(150 150) rotate({TILT})"><path d="{padtile(-100, -100, 200, kind="6")}" fill="none" stroke="{INK}" stroke-width="4"/>'
        f'<circle cx="0" cy="0" r="100" fill="none" stroke="{V}" stroke-width="2" stroke-dasharray="6 5" transform="translate(0 0)"/>'
        f'<circle cx="72" cy="72" r="28" fill="none" stroke="{V}" stroke-width="2" stroke-dasharray="5 4"/>'
        f'<path d="M-100 -100H0" stroke="{L}" stroke-width="0"/></g>')
con = A('r3_l2_cons', 300, 300, cons)
u6 = A('r3_l2_u6', 300, 300, poptile(55, 50, 180, MW, INK, '6'))
u9 = A('r3_l2_u9', 300, 300, poptile(55, 50, 180, L, INK, '9'))
old = A('r3_l2_old', 120, 120, f'<path d="M20 20H100V80L80 100H20Z" fill="{V}"/><path d="M10 110L110 10" stroke="{CH}" stroke-width="5"/>')
steps = ''.join(f'<div style="width: 300px">{img(s_, 300, 300, f"background: {MW}")}{lab(t, d)}</div>' for s_, t, d in
                [(six, '1 · Take one pad', 'The 6: one big round corner, three small ones.'), (con, '2 · Measure it', 'Big corner = 50% of the side. Small corners = 14%.'),
                 (u6, '3 · The 6-tile', 'Add the logo depth: 12% of the side, down-right.'), (u9, '4 · The 9-tile', 'Turn it: the big corner goes bottom-right.')])
body = head('FROM THE LOGO · THE CORE TILE', 'The pad tile replaces the cut corner', '', 'white')
body += at(72, 180, f'<div style="display: flex; gap: 32px">{steps}</div>')
body += at(72, 640, rules(['Tiles lean 12°, like the pads. Never more, never the other way.', 'Depth is solid ink, never a soft shadow. Below 24 px, drop the depth.',
                           'Pair a 6-tile with a 9-tile and you have the logo again.'], V, 18), 900)
body += at(1100, 660, f'<div style="display: flex; gap: 18px; align-items: center">{img(old, 90, 90)}<div style="font-size: 15px; line-height: 1.45; opacity: .8">'
           f'The cut-corner pixel came from the website buttons. It had no root in the logo, so it is retired.</div></div>', 430)
board('r3-l2-tile.dc.html', 'From the logo · the pad tile', 'white', body, X(1), y)

# L3 gradients
sw = ''
for k, (n, css, use_) in GR.items():
    dark = k in ('glow', 'dusk', 'pop')
    sw += (f'<div style="width: 272px"><div style="position: relative; width: 272px; height: 300px; background: {css}; {"" if dark else "outline: 1px solid #ddd"}">'
           f'<div style="position: absolute; right: 26px; bottom: 30px">{img(u6 if k != "lime" else u9, 120, 120)}</div></div>{lab(n, use_)}</div>')
dont = A('r3_l3_dont', 200, 120, '')
body = head('FROM THE LOGO · GRADIENTS', 'Lit like the logo: light top-left, shade bottom-right',
            'The logo’s depth falls down-right, so every gradient does too. Two neighbouring brand colours per gradient. Lime enters as light, never mixed into violet.', 'white', 1400)
body += at(72, 250, f'<div style="display: flex; gap: 24px">{sw}</div>')
body += at(72, 708, rules(['Direction: 135°, top-left to bottom-right. Same as the depth.', 'Two stops from neighbours: violet with deep violet, charcoal, or light violet; lime with white.'], V, 17), 820)
body += at(940, 708, f'<div style="display: flex; gap: 18px; align-items: center"><div style="position: relative; width: 170px; height: 100px; background: linear-gradient(135deg, {V}, {L})">'
           f'<svg width="170" height="100" style="position: absolute; inset: 0"><path d="M10 90L160 10" stroke="{CH}" stroke-width="5"/></svg></div>'
           f'<div style="font-size: 15px; line-height: 1.45; opacity: .85"><b>Never violet → lime in a straight blend.</b> The middle turns grey. Use Pop Glow instead.</div></div>', 590)
board('r3-l3-gradients.dc.html', 'From the logo · gradients', 'white', body, X(2), y)

# L4 pattern library on gradients
use_pad_unit()
PAT = [('pop', 'glow', f_pop(912, 512, 92, (MW, MW, L), INK, 'br', 3, 1.1), 'Pop', 'Pad tiles with depth, tilted. The master pattern.', '01 pad + 02 depth + 03 tilt'),
       ('pair', 'studio', f_pair(912, 512, 92, MW, L, INK), 'Pair', 'A 6-tile beside a 9-tile, repeated. The logo as wallpaper.', '01 pad + 02 depth'),
       ('drift', 'dusk', drift(912, 512, 26, 'br', 1.05, V_LT, L, 3, seed=7), 'Drift', 'The old Drift, rebuilt in flat pad tiles.', '01 pad'),
       ('curl', 'lime', f_curl(912, 512, 110, (INK, INK, V), 'br', 4, 1.15), 'Curl', 'Hooks of the 6 and 9, scattered. Handhelds.', '04 curl'),
       ('controls', 'glow', f_controls(912, 512, 110, MW, L, V, 'br', 5, 1.15), 'Controls', 'D-pads and button clusters. Gamepads.', '05 controls'),
       ('dots', 'dusk', f_dots(912, 512, 18, V_LT, 'br', 1.2), 'Comic dots', 'Halftone from the retro logo. TV consoles.', 'retro print')]
cells = ''
for k, g, svg, t, d, frm in PAT:
    a = A(f'r3_l4_{k}', 912, 512, svg)
    cells += (f'<div style="width: 456px"><div style="position: relative; width: 456px; height: 256px; background: {GR[g][1]}; overflow: hidden; {"outline: 1px solid #ddd" if g == "studio" else ""}">'
              f'{img(a, 456, 256, "position: absolute; inset: 0")}</div>{lab(t, d, 17)}'
              f'<div style="font-size: 12px; font-weight: 800; letter-spacing: 1px; color: {V}; margin-top: 4px">FROM {frm.upper()}</div></div>')
body = head('FROM THE LOGO · PATTERN LIBRARY', 'Six patterns, each traced to a logo feature', '', 'white')
body += at(72, 160, f'<div style="display: grid; grid-template-columns: repeat(3, 456px); gap: 22px 44px">{cells}</div>')
board('r3-l4-patterns.dc.html', 'From the logo · pattern library', 'white', body, X(3), y)


# L5 icons + services in the new unit
def raised_pad(name, face, s=160):
    t = s * .8; x0 = s * .06; d = padtile(x0, x0, t, kind='6')
    g_ = (f'<g transform="translate({x0 + t/2:.1f} {x0 + t/2:.1f}) scale({t*.6/100:.3f}) translate(-50 -50)">{glyph(name, face=MW, ink=INK, sw=7, depth=6)}</g>')
    return pop(d, INK, t * DEPTH) + f'<path d="{d}" fill="{face}" stroke="{INK}" stroke-width="{t*.035:.1f}"/>' + g_


ICONS = [('Repair', L, 'Console Doctor'), ('Refuel', L, 'Game Refuel'), ('Buyback', V, 'Buyback'), ('Rental', W, 'Rentals'), ('Renew', V, 'Renew Certified'),
         ('Consoles', V, 'Consoles'), ('Games', L, 'Games'), ('Handhelds', CH, 'Handhelds'), ('Controllers', W, 'Controllers'), ('Retro', L, 'Retro')]
ic = ''.join(f'<div style="width: 130px; text-align: center">{img(A(f"r3_ic_{n.lower().replace(" ", "")}", 160, 160, raised_pad(n, f)), 120, 120, "margin: 0 auto")}'
             f'<div style="font-size: 14px; font-weight: 700; margin-top: 4px">{t}</div></div>' for n, f, t in ICONS)
SV = [('fix', sv_fix, W, 'Console Doctor'), ('refuel', sv_refuel, CH, 'Game Refuel'), ('swap', sv_swap, W, 'Buyback &amp; Exchange'), ('lap', sv_lap, L, 'Rentals'), ('checked', sv_checked, W, 'Renew Certified')]
svs = ''.join(f'<div style="width: 272px">{img(A(f"r3_sv_{k}", 544, 360, fn(544, 360), g), 272, 180, "outline: 1px solid #ddd" if g == W else "")}{lab(t, "", 16)}</div>' for k, fn, g, t in SV)
body = head('FROM THE LOGO · ICONS AND SERVICES', 'Icons and service patterns, re-cut in the pad tile', '', 'white')
body += at(72, 170, kick('RAISED ICONS · PAD TILE + DEPTH + STICKER GLYPH') + f'<div style="display: flex; gap: 16px; margin-top: 16px; flex-wrap: wrap; width: 1460px">{ic}</div>', 1460)
body += at(72, 500, kick('SERVICE PATTERNS · SAME LOGIC, NEW UNIT') + f'<div style="display: flex; gap: 24px; margin-top: 16px">{svs}</div>', 1460)
board('r3-l5-icons-services.dc.html', 'From the logo · icons and services', 'white', body, X(4), y)

# ================================================================== ROW 1 · own brands
y = row(1, 'Own brands · full names on nameplates cut from the pad. Each family takes one logo feature and one gradient')
FAM = {
    'tv': dict(name='Retro TV consoles', gr='dusk', face=MW, ink=V, tab=L, tabfg=CH, fg=MW, kc=L, feat='Comic dots, from the retro logo',
               pat=lambda w, h: f_dots(w, h, 16, V_LT, 'br', .9),
               brands=[('Memoria', 'M8', 'Where Memories Come to Play!'), ('PowerRush', 'M15', ''), ('BoomPlay', 'GD30', ''), ('TimeWarp', 'M33', ''),
                       ('BlastX', 'M22', ''), ('ShockPlay', 'P15 · Extreme', ''), ('FunRoots', 'GS5 Mini', ''), ('HappyNest', 'GS5 Pro', ''),
                       ('GamePop', 'P15', ''), ('NexPlay', 'M88', ''), ('SmilesBox', 'H7 · iPlay Plus', ''), ('FamilyQuest', 'Projector M300 Max', '')]),
    'handheld': dict(name='Retro handhelds', gr='lime', face=W, ink=CH, tab=V, tabfg=MW, fg=CH, kc=V, feat='The curl, the smile of the 6 and 9',
                     pat=lambda w, h: f_curl(w, h, 120, (INK, INK, V), 'br', 4, .75),
                     brands=[('PlayBro', 'R36S', 'Your Game. Your Bro. Always Ready to Play!'), ('PlayBro Ultra', 'R36 Ultra', ''), ('PlayBFF', 'S10', ''),
                             ('HappyHands', 'P5', ''), ('RewindX', 'SUP', ''), ('RetroSoul', 'G5', ''), ('PlayPort', 'R46S · G7 · X7M · G620', '')]),
    'pad': dict(name='Gamepads', gr='glow', face=MW, ink=CH, tab=L, tabfg=CH, fg=MW, kc=L, feat='The controls: D-pad and buttons',
                pat=lambda w, h: f_controls(w, h, 120, MW, L, V, 'br', 5, .75),
                brands=[('CoreSense', 'Gamepad', ''), ('Hypersense', 'Gamepad', ''), ('NexForce', 'Gamepad', 'Premium Feel. Unstoppable Performance. Smart Value.'),
                        ('SmilesBox', 'x3 · v8 multi-device', '')]),
}
FP = {k: A(f'r3_fam_{k}', 1600, 900, f['pat'](1600, 900)) for k, f in FAM.items()}

# P1 nameplate system
ex = plate('PlayBro', W, CH, 96, '6', -6, 'R36S', V, MW)
trio = ''.join(f'<div style="width: 400px; height: 190px; background: {GR[f["gr"]][1]}; display: flex; align-items: center; justify-content: center; position: relative; overflow: hidden">'
               f'{img(FP[k], 400, 225, "position: absolute; inset: 0; object-fit: cover; opacity: .9")}'
               f'<div style="position: relative">{plate(f["brands"][0][0], f["face"], f["ink"], 40, "6", -6, f["brands"][0][1], f["tab"], f["tabfg"])}</div></div>' for k, f in FAM.items())
body = head('OWN BRANDS · NAMEPLATE', 'The name, always in full, on a pad', '', 'white')
body += at(72, 180, f'<div style="width: 760px; height: 400px; background: {GR["lime"][1]}; display: flex; align-items: center; justify-content: center; position: relative">'
           f'<div style="position: relative">{ex}</div><div style="position: absolute; left: 28px; bottom: 22px">{ENDORSE()}</div></div>', 760)
body += at(880, 176, rules(['<b>Plate</b> = the pad tile stretched to fit the name. The big corner leads.',
                            '<b>Depth</b> = 16% of the type size, solid, down-right. Like the logo.',
                            '<b>Tilt</b> = −6°, half the logo’s lean, so long names stay easy to read.',
                            '<b>Name</b> in full, Host Grotesk ExtraBold. No initials, no monograms.',
                            '<b>Model</b> sits in the round tab. <b>HGW</b> endorses below.'], V, 17), 650)
body += at(72, 620, kick('ONE PLATE, THREE FAMILY COLOURWAYS') + f'<div style="display: flex; gap: 28px; margin-top: 14px">{trio}</div>', 1460)
body += at(1300, 500, f'<div style="display: flex; gap: 10px; align-items: center"><div style="font-size: 30px; font-weight: 800; color: #b9b9c2; text-decoration: line-through">PB</div>'
           f'<div style="font-size: 14px; line-height: 1.4; opacity: .8">Initials are gone. The name is what we sell.</div></div>', 230)
board('r3-p1-nameplate.dc.html', 'Own brands · nameplate', 'white', body, X(0), y)

# family walls
for i, (k, f) in enumerate(FAM.items()):
    n = len(f['brands']); cols = 3 if n > 4 else 2; fs = 50 if n > 8 else (54 if n > 4 else 64)
    cells = ''
    for j, (b, m, tg) in enumerate(f['brands']):
        tl = f'<div style="font-size: 14px; font-style: italic; margin-top: 10px; opacity: .85; max-width: 300px">“{tg}”</div>' if tg else ''
        cells += (f'<div style="padding-top: 14px">{plate(b, f["face"], f["ink"], fs, "6" if j % 2 == 0 else "9", -6 if j % 3 else -4, m, f["tab"], f["tabfg"])}{tl}</div>')
    body = (f'<div style="position: absolute; inset: 0; background: {GR[f["gr"]][1]}"></div>{img(FP[k], BW, BH, "position: absolute; inset: 0")}'
            + head(f'OWN-BRAND FAMILY 0{i+1} · {f["feat"].upper()}', f['name'], '', 'dark' if f['fg'] == MW else 'lime')
            + at(72, 210, f'<div style="display: grid; grid-template-columns: repeat({cols}, max-content); gap: {40 if n > 8 else 60}px 70px; color: {f["fg"]}">{cells}</div>', 1460)
            + at(72, 830, ENDORSE(f['fg'], '@@logo_symbol-violet-reverse.svg@@' if f['fg'] == MW else '@@logo_symbol.png@@', 15)))
    board(f'r3-p{i+2}-{k}.dc.html', f'Own brands · {f["name"]}', 'dark' if f['fg'] == MW else 'lime', body, X(i + 1), y)


# packaging
def box(k, b, m, tg, w=300, h=400):
    f = FAM[k]; side = {'dusk': CH, 'lime': '#a9d94c', 'glow': V_DK}[f['gr']]
    front = (f'<div style="position: absolute; left: 0; top: 40px; width: {w}px; height: {h}px; background: {GR[f["gr"]][1]}; border: 2px solid {INK}; box-sizing: border-box; overflow: hidden">'
             f'{img(FP[k], w * 2.2, h * 2.2 * 9 / 16 * 1.0, "position: absolute; right: -40px; bottom: -40px; width: " + str(int(w*1.6)) + "px; height: auto")}'
             f'<div style="position: absolute; left: 22px; top: 70px">{plate(b, f["face"], f["ink"], 38 if len(b) < 9 else 30, "6", -6, m, f["tab"], f["tabfg"])}</div>'
             + (f'<div style="position: absolute; left: 24px; top: 160px; width: 240px; font-size: 13px; font-weight: 700; color: {f["fg"]}">{tg}</div>' if tg else '')
             + f'<div style="position: absolute; left: 22px; bottom: 18px">{ENDORSE(f["fg"], "@@logo_symbol-violet-reverse.svg@@" if f["fg"] == MW else "@@logo_symbol.png@@", 12)}</div></div>')
    sidep = (f'<div style="position: absolute; left: {w - 2}px; top: 40px; width: 50px; height: {h}px; background: {side}; border: 2px solid {INK}; box-sizing: border-box; '
             f'transform-origin: 0 0; transform: skewY(-38deg)"></div>')
    top = (f'<div style="position: absolute; left: 0; top: 40px; width: {w}px; height: 40px; background: {MW}; border: 2px solid {INK}; box-sizing: border-box; '
           f'transform-origin: 0 100%; transform: translateY(-40px) skewX(-51deg)"></div>')
    return f'<div style="position: relative; width: {w + 60}px; height: {h + 60}px">{top}{sidep}{front}</div>'


BOX = [('tv', 'Memoria', 'M8', 'Where Memories Come to Play!'), ('handheld', 'PlayBro', 'R36S', 'Your Game. Your Bro.'),
       ('pad', 'NexForce', 'Gamepad', 'Premium Feel. Smart Value.'), ('tv', 'FamilyQuest', 'M300 Max', 'Projector console')]
body = head('OWN BRANDS · PACKAGING', 'The name is the hero of the box', '', 'misty')
body += at(72, 190, f'<div style="display: flex; gap: 26px">{"".join(box(*b) for b in BOX)}</div>', 1460)
body += at(72, 690, '<div style="display: flex; gap: 40px"><div style="width: 700px">' +
           rules(['<b>Front</b>: family gradient, family pattern from the bottom-right corner.', '<b>Nameplate</b> top-left, full name, model in the tab.'], V, 17) +
           '</div><div style="width: 700px">' + rules(['<b>Tagline</b> under the plate, one line.', '<b>HGW</b> endorses bottom-left with the symbol.'], V, 17, start=2) + '</div></div>', 1460)
board('r3-p5-packaging.dc.html', 'Own brands · packaging', 'misty', body, X(4), y)

# ================================================================== ROW 2 · retro comic print
y = row(2, 'Retro logo · comic dots across the whole face, not half of it')
CV = [('benday', W, 'Ben-Day face', 'Violet dots over the whole face. Charcoal ink.'), ('comic', L, 'Full comic', 'Small dots on the face, heavy dots in the depth.'),
      ('ramp', MW, 'Ramp, full face', 'Dots grow across the face but never fade out.'), ('lime', CH, 'Lime print', 'Lime face dotted in violet, violet ink.'),
      ('dotsonly', W, 'Dots only', 'Nothing solid but the outline.'), ('twoscreen', V, 'Two screens', 'Lime and violet screens at two angles, like cheap comics.')]
cc = ''.join(f'<div style="width: 456px">{img(A(f"r3_c1_{k}", 456, 270, sym_at(comic(k, "c" + k), 228, 135, 250), g), 456, 270, "outline: 1px solid #ddd" if g in (W, MW) else "")}{lab(t, d, 17)}</div>' for k, g, t, d in CV)
body = head('RETRO LOGO · COMIC PRINT', 'Comic dots, full coverage', 'Same symbol, printed like a 90s comic. Retro range, merch and events only. Never the main logo.', 'white')
body += at(72, 200, f'<div style="display: grid; grid-template-columns: repeat(3, 456px); gap: 18px 44px">{cc}</div>')
board('r3-c1-comic.dc.html', 'Retro logo · comic print', 'white', body, X(0), y)

poster = A('r3_c2_poster', 520, 640, f_dots(520, 640, 16, V, 'br', 1.1) + sym_at(comic('ramp', 'pp'), 280, 450, 340, -6), L)
tee_path = 'M150 60L210 40Q260 70 310 40L370 60L440 130L390 180L360 155V560H100V155L70 180L20 130Z'
tee = A('r3_c2_tee', 460, 640, f'<g transform="translate(0 30)"><path d="{tee_path}" fill="{V}"/><path d="M210 40Q260 82 310 40" fill="none" stroke="{V_DK}" stroke-width="6"/>'
        + sym_at(comic('benday', 'tt'), 230, 280, 220) + '</g>', W)
stick = ''
for k, (v, x, y_, s_, r) in enumerate([('comic', 120, 140, 180, -10), ('lime', 320, 160, 160, 8), ('twoscreen', 130, 380, 170, 6), ('ramp', 320, 420, 180, -6)]):
    stick += sym_at(f'<path d="{P["sil"]}" fill="{W}" stroke="{W}" stroke-width="34" stroke-linejoin="round"/>' + comic(v, f's{k}'), x, y_, s_, r)
stk = A('r3_c2_stickers', 440, 640, f_dots(440, 640, 18, V_LT, 'tr', 1.0) + stick, V)
body = head('RETRO LOGO · IN USE', 'Posters, tees, stickers', '', 'white')
body += at(72, 170, f'<div style="display: flex; gap: 28px">'
           f'<div style="width: 520px; position: relative">{img(poster, 520, 640)}<div style="position: absolute; left: 36px; top: 34px; font-size: 64px; font-weight: 800; letter-spacing: -2px; line-height: .95; color: {CH}">PLAY<br>LIKE<br>IT’S ’94</div></div>'
           f'<div style="width: 440px">{img(tee, 440, 640, "outline: 1px solid #ddd; object-fit: cover")}</div>'
           f'<div style="width: 440px">{img(stk, 440, 640)}</div></div>')
board('r3-c2-in-use.dc.html', 'Retro logo · in use', 'white', body, X(1), y)

# ================================================================== canvas merge: round 3 on top, rounds 2 and 1 below
NR = 3
old = json.load(open(f'{S}/r3/live_canvas.json'))  # the live canvas.json, read back from the server
OFF = Y0 + NR * ROW + 400
cv = copy.deepcopy(old)
for b in cv['boards'].values(): b['y'] += OFF
for n in cv['notes'].values(): n['y'] += OFF
cv['notes']['r2_archive'] = {'x': 0, 'y': OFF - 500, 'text': 'ARCHIVE · Round 2. Superseded where Round 3 rebuilds it from the logo.', 'kind': 'title1', 'maxW': 11680}
cv['boards'] = {**boards, **cv['boards']}
cv['notes'] = {**notes, **cv['notes']}
cv['order'] = order + [o for o in old['order'] if o not in boards]
cv['noteOrder'] = [k for k in notes] + ['r2_archive'] + [k for k in old.get('noteOrder', []) if k not in notes]
json.dump(cv, open(f'{PR}/canvas.json', 'w'), indent=1)
json.dump(assets, open(f'{S}/r3/assets.json', 'w'))
print(len(order), 'boards;', len(assets), 'assets')
