"""Round 4 boards: three own-brand wordmark styles, one per family, applied to every brand's full name.
Assets -> scratchpad/r4/assets, boards -> scratchpad/r4/build/project. Earlier rounds move down the canvas."""
import os, sys, json, shutil, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'round3'))
from r3lib import *
from newpat import doc
from wordmarks import edge, edge_band, round_, arcade, checker, SK

S = '/tmp/claude-0/s/658874784539/scratchpad'
AS, PR = f'{S}/r4/assets', f'{S}/r4/build/project'
for d in (AS, PR):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
assets = []


def A(name, w, h, body, bg=None):
    assert '<text' not in body
    open(f'{AS}/{name}.svg', 'w').write(doc(w, h, body, bg)); assets.append(f'{name}.svg'); return f'@@{name}.svg@@'


# shared HTML helpers (board, img, at, head, lab, rules, kick, GR, ENDORSE, ROW ...) from round 3
_src = open(os.path.join(HERE, '..', 'round3', 'r3.py')).read()
exec(_src[_src.index('FONTCSS ='):_src.index('# ================================================================== ROW 0')])

ICON = {k: f'@@r3_ic_{k}.svg@@' for k in ('games', 'controllers', 'handhelds', 'retro', 'consoles', 'repair', 'refuel', 'renew')}

FAM = {
    'handheld': dict(
        style='Edge', name='Retro handhelds', gr='glow', fg=MW, kc=L, theme='violet',
        why=['Slant = the logo’s 12° tilt, so the names lean like the pads.', 'The tag is cut at 45°: the old chamfer pixel lives here, in its own family.',
             'Chequered flag built from chamfer pixels: speed, go, play.', 'Descriptor in wide-spaced caps under the name.'],
        brands=[('PlayBro', 'Ultra', 'R36 Ultra', ''), ('PlayBro', 'R36S', '', 'Your Game. Your Bro. Always Ready to Play!'), ('PlayBFF', 'S10', '', ''),
                ('HappyHands', 'P5', '', ''), ('RewindX', 'SUP', '', ''), ('RetroSoul', 'G5', '4in1 Mix Pro (to confirm)', ''), ('PlayPort', None, 'R46S · G7 · X7M · G620', '')],
        hero=('PlayBro', 'Ultra', 'HANDHELD GAMING CONSOLE')),
    'pad': dict(
        style='Round', name='Gamepads', gr='lime', fg=CH, kc=V, theme='lime',
        why=['Letters drawn the way the logo is drawn: Misty face, ink outline.', 'Solid depth down-right, 8.5% of the type size, like the logo.',
             'Model in a round pill, tilted like the 6 and 9.', 'Soft and toy-like: a controller you want to hold.'],
        brands=[('CoreSense', 'Gamepad', '', ''), ('Hypersense', 'Gamepad', '', ''), ('NexForce', 'Gamepad', '', 'Premium Feel. Unstoppable Performance. Smart Value.'),
                ('SmilesBox', 'x3 · v8', 'Multi-device gamepad', '')],
        hero=('NexForce', 'Gamepad', 'Premium Feel. Unstoppable Performance. Smart Value.')),
    'tv': dict(
        style='Arcade', name='Retro TV consoles', gr='dusk', fg=MW, kc=L, theme='dark',
        why=['80s arcade-marquee caps, wide-spaced.', 'Scanline stripes run through the letters, like a CRT.',
             'Violet extrude down-right (the logo’s depth) and a lime offset print.', 'Model in a rounded screen-shaped badge.'],
        brands=[('Memoria', 'M8', '', 'Where Memories Come to Play!'), ('PowerRush', 'M15', '', ''), ('BoomPlay', 'GD30', '', ''), ('TimeWarp', 'M33', '', ''),
                ('BlastX', 'M22', '', ''), ('ShockPlay', 'P15', 'Extreme AV · Extreme HDMI', ''), ('FunRoots', 'GS5 Mini', '', ''), ('HappyNest', 'GS5 Pro', '', ''),
                ('GamePop', 'P15', '', ''), ('NexPlay', 'M88', '', ''), ('SmilesBox', 'H7', 'SAMEO iPlay Plus', ''), ('FamilyQuest', 'M300 Max', 'Projector', '')],
        hero=('Memoria', 'M8', 'WHERE MEMORIES COME TO PLAY!')),
}


def mark(k, name, tag=None, fs=80, desc=None, flag=False):
    if k == 'handheld': return edge(name, tag, fs, MW, L, CH, desc, MW, flag)
    if k == 'pad': return round_(name, tag, fs, MW, CH, V, MW, desc, CH)
    return arcade(name, fs, tag=tag, desc=desc)


def band(k, name, fs=36):
    if k == 'handheld': return edge_band(name, fs, L, CH)
    if k == 'pad':
        d = ','.join(f'{i}px {i}px 0 {CH}' for i in range(1, 6))
        return (f'<div style="display: inline-block; background: {MW}; border: 3px solid {CH}; border-radius: 999px; box-shadow: {d}; padding: {fs*.22:.0f}px {fs*.8:.0f}px">'
                f'{round_(name, None, fs, V, CH)}</div>')
    return (f'<div style="display: inline-block; border: 3px solid {L}; border-radius: {fs*.35:.0f}px; padding: {fs*.3:.0f}px {fs*.7:.0f}px {fs*.36:.0f}px; '
            f'box-shadow: 0 0 24px rgba(202,255,97,.35), inset 0 0 18px rgba(202,255,97,.25)">{arcade(name, fs)}</div>')


PAT = {'handheld': A('r4_pat_handheld', 1600, 900, f_dots(1600, 900, 30, V_LT, 'tr', .8, angle=0, rmax=.12)),   # faint grid of dots, like the reference
       'pad': A('r4_pat_pad', 1600, 900, f_controls(1600, 900, 130, W, V, L, 'br', 5, .5)),
       'tv': '@@r3_fam_tv.svg@@'}
PROD = {'handheld': A('r4_prod_handheld', 420, 260, product(210, 230, 130, 'handheld', 'light', 'ph')),
        'pad': A('r4_prod_pad', 420, 260, product(210, 240, 190, 'pad', 'light', 'pp')),
        'tv': A('r4_prod_tv', 420, 300, product(210, 290, 110, 'tv', 'light', 'pt'))}
GLOW = {'handheld': V_LT, 'pad': W, 'tv': V}
FEAT = {'handheld': [('games', 'Preloaded classics'), ('controllers', 'Multi-emulator'), ('handhelds', 'HD display'), ('refuel', 'Long battery')],
        'pad': [('controllers', 'Hall-effect sticks'), ('games', 'PC · Android · Switch'), ('refuel', '20 h battery'), ('renew', '1-year warranty')],
        'tv': [('retro', 'Thousands of classics'), ('controllers', 'Two wireless pads'), ('consoles', 'HDMI to any TV'), ('games', 'Plug and play')]}

y = 250
notes['r4_row0'] = {'x': 0, 'y': 0, 'text': 'Round 4 · Own-brand wordmarks: three families, three styles. Edge for handhelds, Round for gamepads, Arcade for TV consoles', 'kind': 'title1', 'maxW': 8000}
ORDER = ['handheld', 'pad', 'tv']

# ---------------- W0 overview
cols = ''
for k in ORDER:
    f = FAM[k]; b = f['hero']
    cols += (f'<div style="width: 456px"><div style="position: relative; width: 456px; height: 470px; background: {GR[f["gr"]][1]}; overflow: hidden">'
             f'{img(PAT[k], 900, 506, "position: absolute; right: -200px; bottom: -36px")}'
             f'<div style="position: absolute; left: 34px; top: 150px; color: {f["fg"]}">{mark(k, b[0], b[1], 64 if k != "tv" else 54, None)}</div>'
             f'<div style="position: absolute; left: 34px; bottom: 34px">{band(k, b[0] if k != "handheld" else b[0] + " " + b[1], 30)}</div></div>'
             f'<div style="font-size: 13px; font-weight: 800; letter-spacing: 1.5px; color: {V}; margin-top: 16px">{f["name"].upper()}</div>'
             f'<div style="font-size: 30px; font-weight: 800; margin-top: 2px">{f["style"]}</div>'
             f'<div style="font-size: 15px; line-height: 1.45; opacity: .8; margin-top: 6px">{f["why"][0]} {f["why"][1]}</div></div>')
body = head('ROUND 4 · OWN-BRAND WORDMARKS', 'Three families, three styles',
            'Each family gets its own way of writing a name, so a PlayBro never looks like a NexForce or a Memoria. '
            'All three keep the master’s colours, Host Grotesk and the depth down-right.', 'white', 1400)
body += at(72, 220, f'<div style="display: flex; gap: 44px">{cols}</div>')
board('r4-w0-overview.dc.html', 'Wordmarks · three styles', 'white', body, X(0), y)

xi = 1
for k in ORDER:
    f = FAM[k]; hb = f['hero']; dark = f['fg'] == MW
    # ---------------- style sheet
    hero = mark(k, hb[0], hb[1], 120 if k != 'tv' else 104, hb[2])
    vari = (f'<div style="display: flex; gap: 22px; align-items: center">'
            f'<div style="width: 440px; height: 150px; background: {MW}; display: flex; align-items: center; justify-content: center">'
            + (edge(hb[0], hb[1], 44, CH, V, MW) if k == 'handheld' else round_(hb[0], hb[1], 44, L, CH, V, MW) if k == 'pad' else arcade(hb[0], 40, top=CH, stripe=V, ext=V_LT, off=L)) +
            f'</div><div style="width: 440px; height: 150px; background: {CH}; display: flex; align-items: center; justify-content: center">{band(k, hb[0] + (" " + hb[1] if k == "handheld" else ""), 30)}</div>'
            f'<div style="width: 440px; height: 150px; background: {L if k != "pad" else V}; display: flex; align-items: center; justify-content: center">'
            + (edge(hb[0], hb[1], 44, CH, V, MW) if k == 'handheld' else round_(hb[0], None, 44, L, CH) if k == 'pad' else arcade(hb[0], 40, top=V, stripe=CH, ext=CH, off=W)) +
            '</div></div>')
    body = (f'<div style="position: absolute; left: 0; top: 0; width: 1600px; height: 540px; background: {GR[f["gr"]][1]}; overflow: hidden">'
            f'{img(PAT[k], 1600, 900, "position: absolute; inset: 0")}</div>'
            + at(72, 52, kick(f'FAMILY · {f["name"].upper()} · STYLE: {f["style"].upper()}', f['kc']))
            + at(72, 150, f'<div style="color: {f["fg"]}">{hero}</div>', 1000)
            + at(1060, 110, f'<div style="color: {f["fg"]}; background: {"rgba(20,10,60,.55)" if dark else "rgba(255,255,255,.7)"}; padding: 14px 20px">' + rules(f['why'], f['kc'], 16, 'rgba(255,255,255,.2)' if dark else 'rgba(0,0,0,.15)') + '</div>', 450)
            + at(72, 420, band(k, hb[0] + (' ' + hb[1] if k == 'handheld' else ''), 34))
            + at(72, 580, kick('ON OTHER GROUNDS') + f'<div style="margin-top: 14px">{vari}</div>', 1460)
            + at(72, 790, f'<div style="font-size: 15px; opacity: .75; max-width: 1400px">Primary lockup above, the band below it for small spaces and box edges. '
                          f'Every brand in the family uses the same construction; only the name and model change.</div>', 1460))
    board(f'r4-{k}-1-style.dc.html', f'{f["name"]} · {f["style"]} style', 'white', body, X(xi), y); xi += 1

    # ---------------- name wall
    n = len(f['brands']); cols_ = 2
    fs = {'handheld': 76, 'pad': 80, 'tv': 54}[k]
    cells = ''
    for b, tag, sub_, tg in f['brands']:
        extra = ''.join(f'<div style="font-size: 14px; margin-top: 8px; opacity: .85; {st}">{t}</div>' for t, st in ((sub_, ''), (f'“{tg}”' if tg else '', 'font-style: italic')) if t)
        cells += f'<div style="color: {f["fg"]}">{mark(k, b, tag, fs)}{extra}</div>'
    body = (f'<div style="position: absolute; inset: 0; background: {GR[f["gr"]][1]}"></div>{img(PAT[k], BW, BH, "position: absolute; inset: 0; opacity: .7")}'
            + head(f'{f["name"].upper()} · {f["style"].upper()} · EVERY NAME IN FULL', f'{n} lines, one style', '', f['theme'] if f['theme'] != 'violet' else 'dark')
            + at(72, 200, f'<div style="display: grid; grid-template-columns: repeat({cols_}, max-content); gap: {26 if n > 8 else 44}px 110px">{cells}</div>', 1460)
            + at(72, 840, ENDORSE(f['fg'], '@@logo_symbol-violet-reverse.svg@@' if dark else '@@logo_symbol.png@@', 14)))
    board(f'r4-{k}-2-names.dc.html', f'{f["name"]} · every name', f['theme'] if f['theme'] != 'violet' else 'dark', body, X(xi), y, bg=CH if dark else L); xi += 1

    # ---------------- in use: poster + box
    feats = ''.join(f'<div style="flex: 1; text-align: center; color: {f["fg"]}">{img(ICON[i], 52, 52, "margin: 0 auto")}<div style="font-size: 13px; font-weight: 700; margin-top: 6px; line-height: 1.25">{t}</div></div>' for i, t in FEAT[k])
    ghost = (f'<div style="position: absolute; left: -30px; top: 210px; font-size: 190px; font-weight: 800; line-height: .82; letter-spacing: -.04em; color: {W if dark else W}; opacity: .14; '
             f'transform: skewX({SK if k == "handheld" else 0}deg); white-space: nowrap; text-transform: uppercase">{hb[0]}<br>{hb[1] if k == "handheld" else hb[0][:4]}</div>')
    poster = (f'<div style="position: relative; width: 560px; height: 790px; background: {GR[f["gr"]][1]}; overflow: hidden">'
              f'{img(PAT[k], 1400, 788, "position: absolute; right: -500px; bottom: 0; opacity: .8")}{ghost}'
              f'<div style="position: absolute; left: 0; right: 0; top: 36px; text-align: center; font-size: 15px; font-weight: 700; letter-spacing: .5em; color: {f["fg"]}">PRESENTING</div>'
              f'<div style="position: absolute; left: 0; right: 0; top: 74px; display: flex; justify-content: center; color: {f["fg"]}">{mark(k, hb[0], hb[1], 62 if k != "tv" else 50, None)}</div>'
              f'<div style="position: absolute; left: 90px; right: 90px; top: 520px; height: 60px; border-radius: 50%; background: radial-gradient(ellipse at center, {GLOW[k]} 0%, rgba(0,0,0,0) 70%); opacity: .9"></div>'
              f'<div style="position: absolute; left: 110px; right: 110px; top: 536px; height: 34px; border-radius: 50%; background: {V_DK if dark else W}; border: 2px solid {GLOW[k]}; box-shadow: 0 0 30px {GLOW[k]}"></div>'
              f'<div style="position: absolute; left: 70px; top: 290px">{img(PROD[k], 420, 260 if k != "tv" else 300)}</div>'
              f'<div style="position: absolute; left: 30px; right: 30px; top: 610px; display: flex; gap: 8px">{feats}</div>'
              f'<div style="position: absolute; left: 0; right: 0; bottom: 30px; display: flex; justify-content: center">{band(k, hb[0] + (" " + hb[1] if k == "handheld" else ""), 24)}</div></div>')
    side = {'glow': V_DK, 'lime': '#a9d94c', 'dusk': CH}[f['gr']]
    bx = (f'<div style="position: relative; width: 470px; height: 560px">'
          f'<div style="position: absolute; left: 0; top: 40px; width: 400px; height: 40px; background: {MW}; border: 2px solid {INK}; box-sizing: border-box; transform-origin: 0 100%; transform: translateY(-40px) skewX(-51deg)"></div>'
          f'<div style="position: absolute; left: 398px; top: 40px; width: 50px; height: 500px; background: {side}; border: 2px solid {INK}; box-sizing: border-box; transform-origin: 0 0; transform: skewY(-38deg)"></div>'
          f'<div style="position: absolute; left: 0; top: 40px; width: 400px; height: 500px; background: {GR[f["gr"]][1]}; border: 2px solid {INK}; box-sizing: border-box; overflow: hidden">'
          f'{img(PAT[k], 1000, 562, "position: absolute; right: -360px; bottom: -40px; opacity: .8")}'
          f'<div style="position: absolute; left: 28px; top: 40px; color: {f["fg"]}">{mark(k, hb[0], hb[1], 48 if k != "tv" else 38, None)}</div>'
          f'<div style="position: absolute; left: -10px; top: 200px">{img(PROD[k], 420, 260 if k != "tv" else 300)}</div>'
          f'<div style="position: absolute; left: 28px; bottom: 24px">{ENDORSE(f["fg"], "@@logo_symbol-violet-reverse.svg@@" if dark else "@@logo_symbol.png@@", 13)}</div></div></div>')
    body = (head(f'{f["name"].upper()} · {f["style"].upper()} · IN USE', 'Poster and box', '', 'misty')
            + at(72, 60, '', 10) + at(560, 60, poster) + at(1150, 240, bx)
            + at(72, 200, rules([f'<b>Hero</b>: the primary lockup, centred, top.', '<b>Ghost name</b>: the name again, huge, at 14% behind the product.',
                                 '<b>Product</b> on a glowing platform, lit from top-left.', '<b>Features</b> with raised icons, then the band lockup to sign off.'], V, 17), 440)
            + at(72, 560, f'<div style="font-size: 14px; line-height: 1.5; opacity: .7">Product drawings are stand-ins for real photography.</div>', 440))
    board(f'r4-{k}-3-in-use.dc.html', f'{f["name"]} · in use', 'misty', body, X(xi), y); xi += 1

# ---------------- canvas: round 4 on top, everything else moves down
OFF = 1400 + 400
old = json.load(open(f'{S}/r4/live_canvas.json'))
cv = copy.deepcopy(old)
for b in cv['boards'].values(): b['y'] += OFF
for n in cv['notes'].values(): n['y'] += OFF
for n in notes.values(): n.setdefault('w', 240)
cv['boards'] = {**cv['boards'], **boards}
cv['notes'] = {**cv['notes'], **notes}
cv['order'] = order + [o for o in old['order'] if o not in boards]
cv['noteOrder'] = list(notes) + [k for k in old.get('noteOrder', []) if k not in notes]
out = {'v': cv.pop('v')}; out.update({k: json.loads(json.dumps(v, sort_keys=True)) for k, v in sorted(cv.items())})
open(f'{PR}/canvas.json', 'w').write(json.dumps(out, indent=2, ensure_ascii=False))
json.dump(assets, open(f'{S}/r4/assets.json', 'w'))
print(len(order), 'boards;', len(assets), 'assets')
