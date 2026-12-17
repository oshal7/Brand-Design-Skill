"""Pattern generators for the HGW pattern-concept exploration (concepts 02-07).
Every function returns SVG markup for a w x h box (no outer <svg>), plus defs via D()."""
import math, random, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from patlib import V, L, CH, MW, INK, DEEP, CARD, V_LT, V_DK, BAYER8, px, glowdefs, lit

P = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'paths.json')))
WJ = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'word.json')))
DARK = (V, CH, DEEP, V_DK, '#1a1a1d')


def doc(w, h, body, bg=None, defs=''):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs>{glowdefs()}{defs}</defs>{b}{body}</svg>')


def soft(col, op=1):
    return col if op == 1 else col


# ================================================================ 02 SHOULDER LINE
def shoulder(w, base, plats, ease=1.4):
    """Line at y=base. plats: (x0, x1, h) raised (h>0) or dipped (h<0) plateaus.
    Shoulders are eased S-curves, width = |h| * ease, like the homepage drop-timer tab."""
    d = f'M-20 {base:.1f}'
    for x0, x1, hh in sorted(plats):
        s = abs(hh) * ease; y = base - hh
        d += (f'L{x0-s:.1f} {base:.1f}C{x0-s/2:.1f} {base:.1f} {x0-s/2:.1f} {y:.1f} {x0:.1f} {y:.1f}'
              f'L{x1:.1f} {y:.1f}C{x1+s/2:.1f} {y:.1f} {x1+s/2:.1f} {base:.1f} {x1+s:.1f} {base:.1f}')
    return d + f'L{w+20} {base:.1f}'


def rand_plats(w, rnd, n, hmin, hmax, wmin, wmax, ease=1.4):
    out, x = [], rnd.uniform(0, wmax)
    while x < w and len(out) < n:
        hh = rnd.choice([hmin, (hmin + hmax) / 2, hmax]) * rnd.choice([1, 1, 1, -1 if hmin > 0 else 1])
        pw = rnd.uniform(wmin, wmax)
        x0 = x + abs(hh) * ease; out.append((x0, x0 + pw, hh)); x = x0 + pw + abs(hh) * ease + rnd.uniform(10, wmax * .6)
    return out


def sh_tab(w, h, ground=DEEP, line=L, glow=True):
    base = h * .62; pw = w * .36; x0 = (w - pw) / 2; hh = h * .2
    d = shoulder(w, base, [(x0, x0 + pw, hh)])
    fill = f'<path d="{d}V{h+20}H-20Z" fill="{V}" opacity=".18"/>'
    g = f'<path d="{d}" fill="none" stroke="{line}" stroke-width="10" opacity=".45" filter="url(#gw)"/>' if glow else ''
    return fill + g + f'<path d="{d}" fill="none" stroke="{line}" stroke-width="3"/>'


def sh_skyline(w, h, ground=CH, fill=V, top=L, seed=2):
    rnd = random.Random(seed); base = h * .92; u = h / 14
    plats = []; x = 0
    while x < w:
        hh = u * rnd.choice([2, 3, 4, 5, 6, 7, 8]); pw = rnd.uniform(u * 1.5, u * 4)
        plats.append((x + hh * .5, x + hh * .5 + pw, hh)); x += pw + hh * 1.1
    d = shoulder(w, base, plats, .5)
    return (f'<path d="{d}V{h+20}H-20Z" fill="{fill}"/>'
            f'<path d="{d}" fill="none" stroke="{top}" stroke-width="3"/>')


def sh_stack(w, h, ground=CH, col=V, hi=L, seed=4, n=None, gap=None, rhythm=None):
    rnd = random.Random(seed); gap = gap or h / 12; n = n or int(h / gap) + 2
    base_plats = rhythm or rand_plats(w, rnd, 6, gap * 1.2, gap * 3.2, w * .06, w * .2)
    out = ''
    for k in range(n):
        y = gap * (k + .5); sh = (k - n / 2) * gap * .35
        pl = [(a + sh, b + sh, hh * (1 - abs(k - n * .55) / n)) for a, b, hh in base_plats]
        c = hi if k == n // 2 else col
        out += f'<path d="{shoulder(w, y, pl)}" fill="none" stroke="{c}" stroke-width="{3 if c == hi else 2}" opacity="{1 if c == hi else .85}"/>'
    return out


def sh_pulse(w, h, ground=DEEP, col=L, seed=3):
    rnd = random.Random(seed); base = h * .55; u = h * .08
    plats = []; x = w * .05
    while x < w:
        hh = u * rnd.choice([1, 1, 2, 4, -1, 3]); pw = rnd.uniform(u * .6, u * 2.5)
        plats.append((x + abs(hh) * .4, x + abs(hh) * .4 + pw, hh)); x += pw + abs(hh) * .8 + rnd.uniform(u, u * 4)
    d = shoulder(w, base, plats, .4)
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="12" opacity=".5" filter="url(#gw)"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<path d="{shoulder(w, base + u * 2.2, [(a, b, hh * .5) for a, b, hh in plats], .4)}" fill="none" stroke="{V}" stroke-width="2" opacity=".7"/>')


def sh_scoop(w, h, ground=MW, fill=V, line=L):
    base = h * .55; pw = w * .3; x0 = (w - pw) / 2; hh = -h * .2
    d = shoulder(w, base, [(x0, x0 + pw, hh)])
    return (f'<path d="{d}V-20H-20Z" fill="{fill}"/>'
            f'<path d="{_chrect(w/2-70, base-hh-50, 140, 34, 9)}" fill="{line}"/>')


def _chrect(x, y, w, h, c):
    return f'M{x} {y}H{x+w}V{y+h-c}L{x+w-c} {y+h}H{x}Z'


def staircase(w, base, xs, u, ease=1.4):
    d = f'M-20 {base:.1f}'; y = base
    for x in xs:
        s = u * ease
        d += f'L{x-s:.1f} {y:.1f}C{x-s/2:.1f} {y:.1f} {x-s/2:.1f} {y-u:.1f} {x:.1f} {y-u:.1f}'; y -= u
    return d + f'L{w+20} {y:.1f}'


def sh_steps(w, h, ground=V, col=V_LT, top=L, n=7):
    u = h / 12; xs = [w * (k + .5) / 6 for k in range(6)]; out = ''
    for k in range(n):
        last = k == n - 1
        out += f'<path d="{staircase(w, h*.95 - k*u*.55, xs, u)}" fill="none" stroke="{top if last else col}" stroke-width="{3 if last else 2}" opacity="{1 if last else .35+k*.08:.2f}"/>'
    return out


RHYTHM = {  # product silhouettes as shoulder rhythms (fractions of width, height in gaps)
    'Consoles': [(.40, .52, 4.2)],
    'Games': [(.12, .2, 1.4), (.3, .38, 1.4), (.48, .56, 1.4), (.66, .74, 1.4)],
    'Handhelds': [(.14, .22, 1.6), (.3, .7, .8), (.78, .86, 1.6)],
    'Controllers': [(.2, .34, 2.2), (.66, .8, 2.2)],
    'VR & Sim': [(.28, .42, 1.8), (.58, .72, 1.8)],
    'PicXL TVs': [(.1, .9, 2.6)],
    'Retro': [(.2, .8, .9), (.3, .7, 1.8)],
    'Accessories': [(.18, .3, 2.4), (.42, .58, 1.2), (.7, .82, 2.4)],
}


def sh_product(w, h, cat, ground=CH, col=V, hi=L):
    gap = h / 11
    r = [(a * w, b * w, hh * gap) for a, b, hh in RHYTHM[cat]]
    return sh_stack(w, h, ground, col, hi, n=12, gap=gap, rhythm=r)


# ================================================================ 03 SIGNAL HALO
def oct(cx, cy, rx, ry, c=None):
    c = min(rx, ry) * .58 if c is None else c
    x0, y0, x1, y1 = cx - rx, cy - ry, cx + rx, cy + ry
    return (f'M{x0+c:.1f} {y0:.1f}H{x1-c:.1f}L{x1:.1f} {y0+c:.1f}V{y1-c:.1f}L{x1-c:.1f} {y1:.1f}'
            f'H{x0+c:.1f}L{x0:.1f} {y1-c:.1f}V{y0+c:.1f}Z')


def core_glow(cx, cy, r, col=V, uid='cg', op=.9):
    return (f'<radialGradient id="{uid}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r}" fill="url(#{uid})"/>')


def ha_rings(w, h, cx=None, cy=None, r0=None, n=8, col=V_LT, hi=L, sx=1, sy=1, dash=None, glow=True, uid='h1'):
    cx = w * .7 if cx is None else cx; cy = h * .55 if cy is None else cy; r0 = r0 or h * .12
    out = core_glow(cx, cy, r0 * 3.2, V, uid) if glow else ''
    for k in range(n):
        r = r0 * (1 + k * .55); op = max(.12, 1 - k / n)
        da = f' stroke-dasharray="{dash}"' if dash and k % 2 else ''
        c = hi if k == 1 else col
        out += f'<path d="{oct(cx, cy, r*sx, r*sy)}" fill="none" stroke="{c}" stroke-width="{3 if k == 1 else 2}" opacity="{op:.2f}"{da}/>'
    return out


def ha_sweep(w, h, col=V_LT, hi=L):
    cx, cy = w * .62, h * .55; R = max(w, h)
    body = ha_rings(w, h, cx, cy, h * .1, 9, col, hi, uid='sw')
    body += (f'<linearGradient id="swg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{hi}" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="{hi}" stop-opacity=".35"/></linearGradient>'
             f'<path d="M{cx} {cy}L{cx+R} {cy-R*.45}L{cx+R} {cy-R*.05}Z" fill="url(#swg)"/>')
    return body


def ha_spot(w, h, col=V, hi=L):
    cx, fy = w * .5, h * .78
    out = core_glow(cx, h * .45, h * .55, col, 'sp', .8)
    for k in range(4):
        rx = w * (.12 + k * .08); ry = rx * .22
        out += f'<path d="{oct(cx, fy, rx, ry, ry*.9)}" fill="none" stroke="{hi if k == 0 else V_LT}" stroke-width="2" opacity="{1-k*.22:.2f}"/>'
    return out


def ha_echo(w, h, col=V_LT, hi=L):
    out = ''; cx, cy, r = w * .35, h * .4, h * .22
    for k in range(9, -1, -1):
        out += f'<path d="{oct(cx+k*r*.22, cy+k*r*.22, r, r)}" fill="none" stroke="{hi if k == 0 else col}" stroke-width="{3 if k == 0 else 2}" opacity="{1 if k == 0 else .9-k*.08:.2f}"/>'
    return out


def ha_field(w, h, col=V, hi=L, seed=5, s=None):
    rnd = random.Random(seed); s = s or h / 7; out = ''
    for j in range(int(h / s) + 1):
        for i in range(int(w / s) + 1):
            cx, cy = i * s + s / 2, j * s + s / 2
            if rnd.random() < .07:
                out += core_glow(cx, cy, s * .7, hi, f'f{i}_{j}', .55)
                out += f'<path d="{oct(cx, cy, s*.32, s*.32)}" fill="{hi}"/>'
            else:
                out += f'<path d="{oct(cx, cy, s*.32, s*.32)}" fill="none" stroke="{col}" stroke-width="2" opacity=".75"/>'
    return out


HALO_SHAPE = {'Consoles': (.55, 1.25), 'Games': (1, 1), 'Handhelds': (1.6, .7), 'Controllers': (1.4, .8),
              'VR & Sim': (1.5, .75), 'PicXL TVs': (1.8, .9), 'Retro': (1, 1), 'Accessories': (1, 1.05)}


def ha_product(w, h, cat, col=V_LT, hi=L):
    sx, sy = HALO_SHAPE[cat]; cx, cy = w / 2, h / 2
    if cat in ('VR & Sim', 'Controllers'):
        return (ha_rings(w, h, cx - h * .3, cy, h * .1, 5, col, hi, 1, 1, uid='pa') +
                ha_rings(w, h, cx + h * .3, cy, h * .1, 5, col, hi, 1, 1, uid='pb'))
    if cat == 'Retro':
        out = core_glow(cx, cy, h * .5, V, 'pr')
        for k in range(6):
            r = h * (.12 + k * .07); out += f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="none" stroke="{hi if k == 1 else col}" stroke-width="2" opacity="{1-k*.14:.2f}" stroke-dasharray="{h*.04} {h*.02}"/>'
        return out
    return ha_rings(w, h, cx, cy, h * .1, 7, col, hi, sx, sy, dash='6 6' if cat == 'Games' else None, uid='pc')


# ================================================================ 04 RANK TILES (4.8.8)
def tiles488(w, h, a, fn):
    """fn(kind, i, j, path) -> svg. kind 'o' octagon or 'd' diamond."""
    Pp = a * (1 + math.sqrt(2)); c = a / math.sqrt(2); hw = Pp / 2; out = []
    for j in range(-1, int(h / Pp) + 2):
        for i in range(-1, int(w / Pp) + 2):
            cx, cy = i * Pp, j * Pp
            out.append(fn('o', i, j, oct(cx, cy, hw, hw, c), cx, cy))
            dx, dy = cx + hw, cy + hw
            out.append(fn('d', i, j, f'M{dx} {dy-c}L{dx+c} {dy}L{dx} {dy+c}L{dx-c} {dy}Z', dx, dy))
    return ''.join(o for o in out if o)


def rk_outline(w, h, col=V, a=None, sw=2):
    a = a or h / 9
    return f'<path d="{tiles488(w, h, a, lambda k, i, j, p, x, y: p)}" fill="none" stroke="{col}" stroke-width="{sw}"/>'


def rk_checker(w, h, c1=V, c2=V_LT, hi=L, a=None):
    a = a or h / 8; A, B, Dd = [], [], []
    def f(k, i, j, p, x, y):
        (Dd if k == 'd' else (A if (i + j) % 2 else B)).append(p)
    tiles488(w, h, a, f)
    return f'<path d="{"".join(A)}" fill="{c1}"/><path d="{"".join(B)}" fill="{c2}"/><path d="{"".join(Dd)}" fill="{hi}"/>'


def rk_drift(w, h, col=V, line=V, hi=L, a=None, src='br', seed=3):
    a = a or h / 9; rnd = random.Random(seed); F, O, D_ = [], [], []
    def f(k, i, j, p, x, y):
        u, v = x / w, y / h
        d = ((1 - u) + (1 - v)) if src == 'br' else (u + (1 - v))
        dv = 1 - d / 1.4
        if k == 'd':
            if dv > .2 and rnd.random() < .5: D_.append(p)
            return
        (F if dv > BAYER8[j % 8][i % 8] * .9 + rnd.random() * .15 else O).append(p)
    tiles488(w, h, a, f)
    return (f'<path d="{"".join(O)}" fill="none" stroke="{line}" stroke-width="1.5" opacity=".5"/>'
            f'<path d="{"".join(F)}" fill="{col}"/><path d="{"".join(D_)}" fill="{hi}"/>')


def rk_unlocked(w, h, col=V, hi=L, a=None, seed=4):
    a = a or h / 8; rnd = random.Random(seed); O, Lit, F = [], [], []
    def f(k, i, j, p, x, y):
        if k == 'd':
            if rnd.random() < .12: Lit.append(p)
        else:
            (F if rnd.random() < .1 else O).append(p)
    tiles488(w, h, a, f)
    return (f'<path d="{"".join(O)}" fill="none" stroke="{col}" stroke-width="2"/><path d="{"".join(F)}" fill="{col}"/>'
            f'<path d="{"".join(Lit)}" fill="{hi}" filter="url(#gw)" opacity=".8"/><path d="{"".join(Lit)}" fill="{hi}"/>')


def rk_medal(w, h, col=V, hi=L, ink=MW, ground=CH):
    cx, cy, r = w * .5, h * .44, h * .3
    out = rk_outline(w, h, col, h / 7, 1.5).replace('stroke-width="1.5"', 'stroke-width="1.5" opacity=".35"')
    for k, (rr, c) in enumerate([(1.0, col), (.82, hi), (.7, col)]):
        out += f'<path d="{oct(cx, cy, r*rr, r*rr)}" fill="{c}"/>'
    # ribbon chevrons
    for s in (-1, 1):
        x = cx + s * r * .4
        out += f'<path d="M{x-r*.22} {cy+r*.6}H{x+r*.22}V{cy+r*1.45}L{x} {cy+r*1.25}L{x-r*.22} {cy+r*1.45}Z" fill="{hi if s < 0 else col}"/>'
    out += f'<path d="M{cx-r*.12} {cy-r*.38}H{cx+r*.12}V{cy+r*.38}H{cx-r*.12}V{cy-r*.12}L{cx-r*.26} {cy-r*.06}V{cy-r*.24}Z" fill="{ink}"/>'
    return out


def rk_shatter(w, h, col=V, line=V, hi=L, a=None):
    a = a or h / 8; F, O = [], []
    def f(k, i, j, p, x, y):
        (F if (x / w + y / h) > 1.05 else O).append(p)
    tiles488(w, h, a, f)
    return (f'<path d="{"".join(O)}" fill="none" stroke="{line}" stroke-width="2" opacity=".6"/>'
            f'<path d="{"".join(F)}" fill="{col}"/>'
            f'<path d="M{w*1.05} 0L0 {h*1.05}" stroke="{hi}" stroke-width="3"/>')


# ================================================================ 06 STICKER GLYPHS (logo drawing style)
G = {  # (kind, svg element without fill) kind F=face I=ink S=ink stroke
    'dpad': [('F', f'path d="M38 6H62V32L50 44L38 32Z"'), ('F', f'path d="M94 38V62H68L56 50L68 38Z"'),
             ('F', f'path d="M62 94H38V68L50 56L62 68Z"'), ('F', f'path d="M6 62V38H32L44 50L32 62Z"')],
    'buttons': [('I', 'circle cx="50" cy="50" r="44"'), ('H', 'circle cx="50" cy="25" r="11"'), ('H', 'circle cx="75" cy="50" r="11"'),
                ('H', 'circle cx="50" cy="75" r="11"'), ('H', 'circle cx="25" cy="50" r="11"')],
    'curl': [('S', 'path d="M18 30 Q22 78 80 72"')],
    'Consoles': [('F', 'rect x="28" y="6" width="44" height="80" rx="12"'), ('I', 'rect x="46" y="18" width="8" height="44" rx="4"'), ('F', 'rect x="20" y="84" width="60" height="10" rx="5"')],
    'Games': [('F', 'circle cx="64" cy="46" r="30"'), ('I', 'circle cx="64" cy="46" r="7"'), ('F', 'rect x="10" y="20" width="50" height="70" rx="6"'), ('I', 'rect x="18" y="30" width="34" height="12" rx="3"')],
    'Handhelds': [('F', 'rect x="4" y="26" width="92" height="48" rx="22"'), ('I', 'rect x="28" y="34" width="44" height="32" rx="5"'), ('I', 'circle cx="16" cy="44" r="5"'), ('I', 'circle cx="84" cy="56" r="5"')],
    'Controllers': [('F', 'path d="M20 30Q50 20 80 30Q97 36 95 68Q93 86 79 80L67 66H33L21 80Q7 86 5 68Q3 36 20 30Z"'), ('I', 'path d="M25 40h8v-8h6v8h8v6h-8v8h-6v-8h-8z"'), ('I', 'circle cx="70" cy="38" r="5"'), ('I', 'circle cx="78" cy="48" r="5"')],
    'VR & Sim': [('I', 'rect x="2" y="42" width="96" height="10" rx="5"'), ('F', 'rect x="12" y="26" width="76" height="46" rx="18"'), ('I', 'circle cx="35" cy="50" r="10"'), ('I', 'circle cx="65" cy="50" r="10"')],
    'PicXL TVs': [('F', 'rect x="6" y="12" width="88" height="60" rx="6"'), ('I', 'rect x="14" y="20" width="72" height="44" rx="2"'), ('F', 'rect x="40" y="70" width="20" height="14"'), ('F', 'rect x="26" y="82" width="48" height="8" rx="4"')],
    'Retro': [('F', 'path d="M16 10H84V90H68V82H32V90H16Z"'), ('I', 'rect x="26" y="20" width="48" height="34" rx="3"'), ('I', 'rect x="28" y="62" width="44" height="6" rx="2"')],
    'Accessories': [('S', 'path d="M20 62V48A30 30 0 0 1 80 48V62"'), ('F', 'rect x="8" y="50" width="22" height="38" rx="9"'), ('F', 'rect x="70" y="50" width="22" height="38" rx="9"')],
}
CATS = ['Consoles', 'Games', 'Handhelds', 'Controllers', 'VR & Sim', 'PicXL TVs', 'Retro', 'Accessories']


def glyph(name, mode='sticker', face=MW, ink=INK, sw=7, depth=9):
    els = G[name]; out = ''
    if mode == 'sticker':
        step = 1.5; k = depth
        while k > 0:
            for kd, e in els:
                if kd == 'S': out += f'<{e} transform="translate({k} {k})" fill="none" stroke="{ink}" stroke-width="{sw+12}" stroke-linecap="round"/>'
                elif kd != 'H': out += f'<{e} transform="translate({k} {k})" fill="{ink}" stroke="{ink}" stroke-width="{sw}"/>'
            k -= step
    for kd, e in els:
        if kd == 'F':
            if mode == 'mono': out += f'<{e} fill="{ink}"/>'
            elif mode == 'line': out += f'<{e} fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>'
            else: out += f'<{e} fill="{face}" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>'
        elif kd == 'I':
            if mode == 'mono': out += f'<{e} fill="{face}"/>'
            elif mode == 'line': out += f'<{e} fill="{ink}"/>'
            else: out += f'<{e} fill="{ink}"/>'
        elif kd == 'H':
            out += f'<{e} fill="{face}"/>'
        elif kd == 'S':
            out += f'<{e} fill="none" stroke="{ink}" stroke-width="{sw+5}" stroke-linecap="round"/>'
    return out


def place(name, x, y, s, rot=0, **kw):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({s/100:.3f}) translate(-50 -50)">{glyph(name, **kw)}</g>'


GLYPHSET = ['dpad', 'buttons', 'curl', 'Controllers', 'Games', 'Consoles', 'Handhelds', 'VR & Sim', 'PicXL TVs', 'Retro', 'Accessories']


def st_scatter(w, h, seed=7, s=None, names=None, mode='sticker', face=MW, ink=INK, region=None):
    rnd = random.Random(seed); s = s or h * .28; names = names or GLYPHSET; out = ''
    cols, rows = int(w / (s * .8)) + 1, int(h / (s * .8)) + 1
    for j in range(rows):
        for i in range(cols):
            x = i * s * .8 + rnd.uniform(-s * .2, s * .2) + (s * .4 if j % 2 else 0); y = j * s * .8 + rnd.uniform(-s * .2, s * .2)
            if region and not region(x / w, y / h, rnd): continue
            out += place(rnd.choice(names), x, y, s * rnd.uniform(.6, 1.0), rnd.choice([-14, -10, -6, 8, 12]), mode=mode, face=face, ink=ink)
    return out


def st_grid(w, h, names=('dpad', 'buttons'), s=None, rot=-10, mode='sticker', face=MW, ink=INK, gapf=1.5):
    s = s or h / 4; out = ''; k = 0
    for j in range(int(h / (s * gapf)) + 2):
        for i in range(int(w / (s * gapf)) + 2):
            x = i * s * gapf + (s * gapf / 2 if j % 2 else 0); y = j * s * gapf
            out += place(names[(i + j) % len(names)], x, y, s, rot, mode=mode, face=face, ink=ink); k += 1
    return out


def st_crop(w, h, name='dpad', face=V_LT, ink=V_DK, mode='sticker'):
    return place(name, w * .78, h * .62, h * 1.25, -10, mode=mode, face=face, ink=ink, sw=5, depth=6)


def st_pile(w, h, seed=3, face=MW, ink=INK):
    return st_scatter(w, h, seed, h * .3, face=face, ink=ink, region=lambda u, v, r: v > .45 + (1 - u) * .35 + r.uniform(-.08, .08))


# ================================================================ 07 69 FLIP (logo)
SYM_W, SYM_H, SYM_CX, SYM_CY = 278, 237, 160, 135.7


def symdefs(ink=INK, face=MW, mode='full', uid='s'):
    if mode == 'mono':
        return f'<g id="{uid}"><path fill="{ink}" fill-rule="evenodd" d="{P["sil"]}{P["face"]}"/></g>'
    if mode == 'line':
        return f'<g id="{uid}"><path fill="none" stroke="{ink}" stroke-width="6" d="{P["sil"]}"/></g>'
    return f'<g id="{uid}"><path fill="{ink}" d="{P["sil"]}"/><path fill="{face}" d="{P["face"]}"/></g>'


def use(x, y, s, rot=0, uid='s', op=1):
    return (f'<use href="#{uid}" transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({s:.3f}) translate({-SYM_CX} {-SYM_CY})"'
            f'{"" if op == 1 else f" opacity={chr(34)}{op}{chr(34)}"}/>')


def fl_wall(w, h, s=None, uid='s'):
    s = s or h / 700; out = ''; dx, dy = SYM_W * s * 1.15, SYM_H * s * 1.1
    for j in range(-1, int(h / dy) + 2):
        for i in range(-1, int(w / dx) + 2):
            out += use(i * dx + (dx / 2 if j % 2 else 0), j * dy, s, 180 if (i + j) % 2 else 0, uid)
    return out


def fl_pin(w, h, s=None, uid='s'):
    s = s or h / 900; out = ''; R = SYM_W * s * .62; step = R * 2.6
    for j in range(-1, int(h / step) + 2):
        for i in range(-1, int(w / step) + 2):
            cx, cy = i * step + (step / 2 if j % 2 else 0), j * step
            for q in range(4):
                a = math.radians(q * 90)
                out += use(cx + R * .55 * math.cos(a), cy + R * .55 * math.sin(a), s * .62, q * 90 + 90, uid)
    return out


def fl_echo(w, h, cols=(V, MW), ink=INK, face=MW, x=None, y=None, s=None, n=6, ring=26):
    x = w * .66 if x is None else x; y = h * .55 if y is None else y; s = s or h / 330
    out = f'<g transform="translate({x} {y}) scale({s}) translate({-SYM_CX} {-SYM_CY})">'
    for k in range(n, 0, -1):
        out += f'<path d="{P["sil"]}" fill="{cols[k % 2]}" stroke="{cols[k % 2]}" stroke-width="{k*ring}" stroke-linejoin="round"/>'
    out += f'<path fill="{ink}" d="{P["sil"]}"/><path fill="{face}" d="{P["face"]}"/></g>'
    return out


def fl_crop(w, h, uid='s'):
    return use(w * .8, h * .6, h / 150, -8, uid)


def fl_smiles(w, h, col=L, s=None, seed=2):
    """The tails of the 6 and the 9 are smiles. Rows of curls, alternating up/down (6/9)."""
    s = s or h / 6; out = ''; rnd = random.Random(seed)
    for j in range(int(h / s) + 2):
        for i in range(int(w / s) + 2):
            x, y = i * s + (s / 2 if j % 2 else 0), j * s
            rot = 180 if (i + j) % 2 else 0
            out += (f'<path transform="translate({x} {y}) rotate({rot})" d="M{-s*.3} {-s*.12}Q{-s*.26} {s*.26} {s*.3} {s*.2}"'
                    f' fill="none" stroke="{col}" stroke-width="{s*.12:.1f}" stroke-linecap="round"/>')
    return out


def word_outline(col, sw=3):
    return f'<path d="{WJ["word"]}" fill="none" stroke="{col}" stroke-width="{sw}"/>'
