"""Round 2 generators: pixel type, raised icons, service and family patterns,
gradient product stages, retro logo treatments, the floor game.
Every function returns SVG markup for a w x h box (no outer <svg>)."""
import math, random, json, os, sys
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, os.path.join(HERE, '..', 'concepts'))
from patlib import (V, L, CH, MW, INK, DEEP, V_LT, V_DK, BAYER8, px, bar, lit, glowdefs, density, thr, cells,
                    drift, scan, levelup, swap, pad, brackets, chamfer_rect)
from newpat import G, glyph, shoulder, P

W = '#FFFFFF'
GREY = '#D9D9DE'      # outline grey on white grounds

# ------------------------------------------------------------------ leads: one pattern, four lead colours
LEADS = {  # ground, pixel, accent, text
    'violet': (V, V_LT, L, MW),
    'dark': (CH, V, L, MW),
    'white': (W, V, CH, CH),
    'lime': (L, CH, V, CH),
}

# ------------------------------------------------------------------ 5x7 pixel font
FONT = {
 'A': ['.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
 'B': ['####.', '#...#', '#...#', '####.', '#...#', '#...#', '####.'],
 'C': ['.####', '#....', '#....', '#....', '#....', '#....', '.####'],
 'D': ['####.', '#...#', '#...#', '#...#', '#...#', '#...#', '####.'],
 'E': ['#####', '#....', '#....', '####.', '#....', '#....', '#####'],
 'F': ['#####', '#....', '#....', '####.', '#....', '#....', '#....'],
 'G': ['.###.', '#...#', '#....', '#.###', '#...#', '#...#', '.###.'],
 'H': ['#...#', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
 'I': ['###', '.#.', '.#.', '.#.', '.#.', '.#.', '###'],
 'K': ['#...#', '#..#.', '#.#..', '##...', '#.#..', '#..#.', '#...#'],
 'L': ['#....', '#....', '#....', '#....', '#....', '#....', '#####'],
 'M': ['#...#', '##.##', '#.#.#', '#.#.#', '#...#', '#...#', '#...#'],
 'N': ['#...#', '##..#', '#.#.#', '#..##', '#...#', '#...#', '#...#'],
 'O': ['.###.', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
 'P': ['####.', '#...#', '#...#', '####.', '#....', '#....', '#....'],
 'Q': ['.###.', '#...#', '#...#', '#...#', '#.#.#', '#..#.', '.##.#'],
 'R': ['####.', '#...#', '#...#', '####.', '#.#..', '#..#.', '#...#'],
 'S': ['.####', '#....', '#....', '.###.', '....#', '....#', '####.'],
 'T': ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'],
 'U': ['#...#', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
 'V': ['#...#', '#...#', '#...#', '#...#', '#...#', '.#.#.', '..#..'],
 'W': ['#...#', '#...#', '#...#', '#.#.#', '#.#.#', '##.##', '#...#'],
 'X': ['#...#', '#...#', '.#.#.', '..#..', '.#.#.', '#...#', '#...#'],
 'Y': ['#...#', '#...#', '.#.#.', '..#..', '..#..', '..#..', '..#..'],
 '!': ['#', '#', '#', '#', '#', '.', '#'],
 '1': ['..#..', '.##..', '..#..', '..#..', '..#..', '..#..', '.###.'],
 '2': ['.###.', '#...#', '....#', '...#.', '..#..', '.#...', '#####'],
 '3': ['####.', '....#', '....#', '.###.', '....#', '....#', '####.'],
 ' ': ['..', '..', '..', '..', '..', '..', '..'],
 'J': ['..###', '...#.', '...#.', '...#.', '...#.', '#..#.', '.##..'],
 'Z': ['#####', '....#', '...#.', '..#..', '.#...', '#....', '#####'],
 '0': ['.###.', '#...#', '#..##', '#.#.#', '##..#', '#...#', '.###.'],
 '4': ['...#.', '..##.', '.#.#.', '#..#.', '#####', '...#.', '...#.'],
 '5': ['#####', '#....', '####.', '....#', '....#', '#...#', '.###.'],
 '6': ['..##.', '.#...', '#....', '####.', '#...#', '#...#', '.###.'],
 '7': ['#####', '....#', '...#.', '..#..', '.#...', '.#...', '.#...'],
 '8': ['.###.', '#...#', '#...#', '.###.', '#...#', '#...#', '.###.'],
 '9': ['.###.', '#...#', '#...#', '.####', '....#', '...#.', '.##..'],
 ':': ['.', '#', '#', '.', '#', '#', '.'],
 '%': ['##..#', '##..#', '...#.', '..#..', '.#...', '#..##', '#..##'],
 '-': ['...', '...', '...', '###', '...', '...', '...'],
 '.': ['.', '.', '.', '.', '.', '.', '#'],
 '+': ['.....', '..#..', '..#..', '#####', '..#..', '..#..', '.....'],
 '>': ['#....', '.#...', '..#..', '...#.', '..#..', '.#...', '#....'],
}


def word_cells(text, gap=1, bold=False):
    """List of (col,row) lit cells and total width in cells. bold doubles every vertical stroke."""
    out = []; x = 0
    for ch in text:
        g = FONT[ch]; gw = len(g[0]) + (1 if bold and ch != ' ' else 0)
        for r, row in enumerate(g):
            on = {c for c, v in enumerate(row) if v == '#'}
            if bold: on |= {c + 1 for c in on}
            out += [(x + c, r) for c in on]
        x += gw + gap
    return out, x - gap


def pixword(text, x, y, u, col, gap=1, bold=False):
    cs, wc = word_cells(text, gap, bold); g = u / 8; c = u + g
    return f'<path fill="{col}" d="{"".join(px(x + i * c, y + j * c, u) for i, j in cs)}"/>', wc * c - g, 7 * c - g


def fit_u(text, maxw, maxh=1e9, bold=False, extra=0):
    wc = word_cells(text, 1, bold)[1] + extra
    return min(maxw / (wc * 1.125), maxh / (7 * 1.125))


def pixword_break(text, x, y, u, col, seed=3, spread=10, lit_col=None, uid='g', bold=True):
    """Pixel word whose right side breaks up into drifting pixels (GO! moment)."""
    cs, wc = word_cells(text, 1, bold); g = u / 8; c = u + g; rnd = random.Random(seed)
    out = [px(x + i * c, y + j * c, u) for i, j in cs]; lits = []
    for k in range(spread):
        for j in range(0, 7):
            p = (1 - k / spread) * .5
            if rnd.random() < p * (0.6 + .4 * BAYER8[j % 8][k % 8]):
                d = px(x + (wc + 1 + k) * c, y + j * c, u)
                (lits if lit_col and rnd.random() < .05 and len(lits) < 2 else out).append(d)
    s = f'<path fill="{col}" d="{"".join(out)}"/>'
    for d in lits: s += lit(d, lit_col, uid)
    return s, (wc + spread) * c


# ------------------------------------------------------------------ extra glyphs (100 grid, sticker style)
G.update({
    'Repair': [('F', 'path d="M15.4 74.7L45.8 44.3A22 22 0 0 1 74.4 14.3L61.3 27.4L72.6 38.7L85.7 25.6A22 22 0 0 1 55.7 54.2L25.3 84.6A7 7 0 0 1 15.4 74.7Z"'), ('I', 'circle cx="26.0" cy="74.0" r="4"')],
    'Refuel': [('F', 'path d="M24 8H70L84 22V92H24Z"'), ('I', 'rect x="34" y="18" width="34" height="22" rx="3"'),
               ('I', 'path d="M47 50H61V64H71L54 82L37 64H47Z"')],
    'Buyback': [('F', 'circle cx="50" cy="50" r="34"'), ('I', 'path d="M24 50L44 32V68Z"'), ('I', 'path d="M76 50L56 32V68Z"'),
                ('S', 'path d="M8 40A44 44 0 0 1 30 12"'), ('S', 'path d="M92 60A44 44 0 0 1 70 88"')],
    'Rental': [('F', 'circle cx="50" cy="54" r="38"'), ('I', 'rect x="46" y="28" width="8" height="30" rx="4"'),
               ('I', 'rect x="46" y="50" width="24" height="8" rx="4"'), ('F', 'rect x="38" y="4" width="24" height="12" rx="4"')],
    'Renew': [('F', 'path d="M50 6L88 20V48C88 70 72 86 50 94C28 86 12 70 12 48V20Z"'),
              ('I', 'path d="M32 50L44 62L70 36L62 30L44 48L38 42Z"')],
    'TV console': [('F', 'rect x="6" y="20" width="88" height="62" rx="14"'), ('I', 'rect x="16" y="30" width="54" height="42" rx="8"'),
                   ('I', 'circle cx="82" cy="40" r="5"'), ('I', 'circle cx="82" cy="58" r="5"'), ('S', 'path d="M36 18L26 6M60 18L72 6"')],
    'Projector': [('F', 'rect x="6" y="30" width="88" height="46" rx="10"'), ('I', 'circle cx="34" cy="53" r="15"'),
                  ('H', 'circle cx="34" cy="53" r="7"'), ('I', 'rect x="58" y="44" width="26" height="6" rx="3"'),
                  ('F', 'rect x="16" y="74" width="14" height="10"'), ('F', 'rect x="70" y="74" width="14" height="10"')],
})


def tile_path(x, y, s, cut):
    return f'M{x} {y}H{x+s}V{y+s-cut}L{x+s-cut} {y+s}H{x}Z'


def raised_icon(name, x, y, s, face=L, depth_col=INK, gface=MW, gink=INK, elev=None, rot=0):
    """Elevated icon tile: chamfer-cut tile + solid extrude down-right (the logo's depth),
    glyph drawn in the logo's sticker style on top."""
    elev = s * .08 if elev is None else elev; cut = s * .2; out = ''
    k = elev
    while k > 0:
        out += f'<path d="{tile_path(x + k, y + k, s, cut)}" fill="{depth_col}"/>'; k -= max(1, elev / 6)
    out += f'<path d="{tile_path(x, y, s, cut)}" fill="{face}" stroke="{depth_col}" stroke-width="{s*.03:.1f}"/>'
    gs = s * .62
    out += (f'<g transform="translate({x + s/2 - s*.03:.1f} {y + s/2 - s*.03:.1f}) rotate({rot}) scale({gs/100:.3f}) translate(-50 -50)">'
            f'{glyph(name, face=gface, ink=gink, sw=7, depth=6)}</g>')
    return out


# ------------------------------------------------------------------ service patterns (chamfer pixel library)
def sv_fix(w, h, u=26, ground=W, line=GREY, col=V, hi=L, br=CH, seed=2):
    """Console Doctor: a clean diagnostic grid; one bracketed zone is being repaired."""
    cols, rows, c = cells(w, h, u); rnd = random.Random(seed); o, f = [], []
    zi, zj, zn = int(cols * .62), max(1, int(rows * .28)), 4
    for j in range(rows):
        for i in range(cols):
            inz = zi <= i < zi + zn and zj <= j < zj + zn
            (f if inz and rnd.random() < .75 else o).append(px(i * c, j * c, u))
    s = f'<path d="{"".join(o)}" fill="none" stroke="{line}" stroke-width="1.5"/><path d="{"".join(f)}" fill="{col}"/>'
    x0, y0, x1, y1, a = zi * c - c * .45, zj * c - c * .45, (zi + zn) * c + c * .3, (zj + zn) * c + c * .3, c * .9
    s += (f'<path d="M{x0} {y0+a}V{y0}H{x0+a} M{x1-a} {y0}H{x1}V{y0+a} M{x0} {y1-a}V{y1}H{x0+a} M{x1-a} {y1}H{x1}V{y1-a}" '
          f'fill="none" stroke="{br}" stroke-width="{u*.22:.1f}"/>')
    s += f'<path d="{px((zi+1)*c, (zj+2)*c, u)}" fill="{hi}"/>'
    return s


def sv_refuel(w, h, u=22, ground=CH, col=V, top=L):
    """Game Refuel: rising level columns, lime tops = games loaded."""
    return levelup(w, h, u, col, top, seed=6, uid='g', glow=True, step=.9, start=1, lo=.25)


def sv_swap(w, h, u=22, ground=W, col=V, col2=CH):
    """Buyback & Exchange: one chevron in, one chevron out. Clean, on white."""
    return swap(w, h, u, col, col2, period=8, on=2)


def sv_lap(w, h, u=18, ground=L, col=CH, line=CH, seed=4):
    """Rental: little loops of pixels, each one partly used, like time left on a rental."""
    g = u / 8; c = u + g; n = 5; tile = (n + 2) * c; rnd = random.Random(seed); f, o = [], []
    ring = [(i, 0) for i in range(n)] + [(n - 1, j) for j in range(1, n)] + [(i, n - 1) for i in range(n - 2, -1, -1)] + [(0, j) for j in range(n - 2, 0, -1)]
    for tj in range(int(h / tile) + 2):
        for ti in range(int(w / tile) + 2):
            ox, oy = ti * tile + (tile / 2 if tj % 2 else 0) - tile / 2, tj * tile - tile / 3
            k = rnd.randint(3, len(ring) - 2); start = rnd.randint(0, len(ring) - 1)
            for m, (a, b) in enumerate(ring):
                (f if ((m - start) % len(ring)) < k else o).append(px(ox + a * c, oy + b * c, u))
    return f'<path d="{"".join(o)}" fill="none" stroke="{line}" stroke-width="1.6" opacity=".55"/><path d="{"".join(f)}" fill="{col}"/>'


def sv_checked(w, h, u=22, ground=W, line=GREY, col=V, hi=L):
    """HG Renew Certified: rows of points being checked off left to right; the last one passes in lime."""
    cols, rows, c = cells(w, h, u); rnd = random.Random(8); o, f, p = [], [], []
    for j in range(rows):
        if j % 2: continue
        k = int(cols * (.35 + .6 * rnd.random()))
        for i in range(cols):
            d = px(i * c, j * c, u)
            if i < k: f.append(d)
            elif i == k: p.append(d)
            else: o.append(d)
    return (f'<path d="{"".join(o)}" fill="none" stroke="{line}" stroke-width="1.5"/>'
            f'<path d="{"".join(f)}" fill="{col}"/><path d="{"".join(p)}" fill="{hi}" stroke="{CH}" stroke-width="1.5"/>')


# ------------------------------------------------------------------ family patterns
def fm_tv(w, h, u=14):        # Retro TV consoles: CRT scanlines on dark
    return scan(w, h, u, V, L, seed=4, fade='r', reach=1.25, lit_col=L, uid='g')


def fm_handheld(w, h, u=None):  # Handhelds: chunky 8-bit mega pixels on lime
    u = u or max(24, h // 9)
    return drift(w, h, u, 'br', 1.25, CH, None, 0, seed=5, mega=True)


def fm_pad(w, h, u=16):       # Gamepads: D-pad + buttons on violet
    return pad(w, h, u, MW, CH, seed=2, lit_col=None, fade='r', reach=1.3)


def fm_panel(w, h, u=12, seed=3):  # PicXL screens: sub-pixel triplets on white, dissolving to the left
    g = u / 8; c = u + g; rnd = random.Random(seed); cols3 = [V, CH, L]; outs = {k: [] for k in cols3}
    cols, rows = int(w / c) + 1, int(h / (c * 3)) + 1
    for j in range(rows):
        for i in range(cols):
            dv = density('r', i, j * 3, cols, rows * 3, 1.15)
            if dv > thr(i, j, rnd, .3):
                col = cols3[i % 3]
                outs[col].append(bar(i * c, j * c * 3, u, c * 3 - g * 2, u / 4))
    return ''.join(f'<path fill="{k}" d="{"".join(v)}"/>' for k, v in outs.items())


# ------------------------------------------------------------------ gradient product stages
def stage(w, h, kind='night', uid='st'):
    """Product stage inspired by the homepage deal banners: deep ground, two light arcs,
    a horizon glow where the product stands."""
    cx, cy = w * .72, h * .86
    K = {  # ground top, ground bottom, arc colour, arc 2, glow, floor
        'night': (DEEP, V_DK, V_LT, V, V, '#1a0f4d'),
        'lime': (L, '#E6FFB0', W, V, W, '#b4e84f'),
        'studio': (CH, '#1b1a1c', V, V_LT, V, '#121113'),
        'daylight': (W, MW, V_LT, L, V_LT, '#e6e1fb'),
        'split': (V, V_DK, L, V_LT, L, '#2a1484'),
        'pixel': (DEEP, CH, V, V_LT, V, '#0b0b0f'),
    }[kind]
    t, b, a1, a2, gl, fl = K
    d = (f'<linearGradient id="{uid}bg" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="{t}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
         f'<radialGradient id="{uid}gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{gl}" stop-opacity=".85"/><stop offset="1" stop-color="{gl}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="{uid}a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a1}" stop-opacity="0"/><stop offset=".55" stop-color="{a1}" stop-opacity=".95"/><stop offset="1" stop-color="{a1}" stop-opacity=".1"/></linearGradient>'
         f'<filter id="{uid}b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{h*.018:.1f}"/></filter>'
         f'<filter id="{uid}b2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{h*.06:.1f}"/></filter>')
    s = f'<defs>{d}</defs><rect width="{w}" height="{h}" fill="url(#{uid}bg)"/>'
    if kind == 'split':
        s += f'<path d="M{w*.48} 0H{w}V{h}H{w*.22}Z" fill="{V_DK}" opacity=".55"/>'
    # big light arcs
    s += (f'<ellipse cx="{w*.95}" cy="{h*1.55}" rx="{w*.95}" ry="{h*1.05}" fill="none" stroke="url(#{uid}a)" stroke-width="{h*.05:.1f}" filter="url(#{uid}b)" opacity=".9"/>'
          f'<ellipse cx="{w*.95}" cy="{h*1.55}" rx="{w*.95}" ry="{h*1.05}" fill="none" stroke="{a1}" stroke-width="{max(1.5,h*.006):.1f}" opacity=".9"/>'
          f'<ellipse cx="{w*1.05}" cy="{h*1.9}" rx="{w*.8}" ry="{h*1.2}" fill="none" stroke="{a2}" stroke-width="{h*.03:.1f}" filter="url(#{uid}b)" opacity=".7"/>')
    # floor + horizon glow
    s += (f'<ellipse cx="{cx}" cy="{cy}" rx="{w*.32}" ry="{h*.09}" fill="url(#{uid}gl)" filter="url(#{uid}b2)"/>'
          f'<ellipse cx="{cx}" cy="{cy+h*.02}" rx="{w*.22}" ry="{h*.035}" fill="{fl}" opacity=".9"/>')
    if kind == 'pixel':
        s += f'<g opacity=".95">{drift(w, h * .38, max(8, h // 36), "b", 1.0, V, L, 2, seed=4).replace("<path", f"<path transform=\"translate(0 {h*.62:.1f})\"", 1)}</g>'
    return s


def product(cx, by, s, kind='console', tone='light', uid='pd'):
    """Neutral stand-in for a product photo: a console tower and a pad, shaded like a render."""
    hi, mid, lo, ink = ('#FFFFFF', '#E9E9EE', '#B9B9C6', '#2b2b31') if tone == 'light' else ('#3a3a42', '#2a2a30', '#18181c', '#0e0e10')
    d = (f'<linearGradient id="{uid}t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{lo}"/><stop offset=".35" stop-color="{hi}"/><stop offset="1" stop-color="{mid}"/></linearGradient>'
         f'<linearGradient id="{uid}p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></linearGradient>')
    s0 = s / 100; out = f'<defs>{d}</defs><g transform="translate({cx} {by}) scale({s0:.3f})">'
    if kind in ('console', 'both'):
        out += (f'<path d="M-20 -230C-20 -236 -14 -240 -8 -240H26C34 -240 40 -234 40 -226L44 -6C44 -2 40 0 36 0H-16C-20 0 -24 -2 -24 -6Z" fill="url(#{uid}t)"/>'
                f'<path d="M4 -238H14L18 -2H8Z" fill="{ink}" opacity=".85"/>')
    if kind in ('pad', 'both'):
        ox = -70 if kind == 'both' else 0
        out += (f'<g transform="translate({ox} -10)"><path d="M-46 -46Q0 -60 46 -46Q70 -38 66 -6Q62 18 46 10L30 -6H-30L-46 10Q-62 18 -66 -6Q-70 -38 -46 -46Z" fill="url(#{uid}p)"/>'
                f'<circle cx="-22" cy="-30" r="9" fill="{ink}"/><circle cx="22" cy="-30" r="9" fill="{ink}"/></g>')
    if kind == 'handheld':
        out += (f'<rect x="-110" y="-80" width="220" height="80" rx="38" fill="url(#{uid}p)"/><rect x="-55" y="-68" width="110" height="56" rx="6" fill="{ink}"/>'
                f'<circle cx="-82" cy="-50" r="9" fill="{ink}"/><circle cx="82" cy="-30" r="9" fill="{ink}"/>')
    if kind == 'tv':
        out += (f'<rect x="-150" y="-190" width="300" height="172" rx="6" fill="{ink}"/><rect x="-144" y="-184" width="288" height="160" rx="3" fill="url(#{uid}t)" opacity=".35"/>'
                f'<path d="M-40 -18H40L56 0H-56Z" fill="url(#{uid}p)"/>')
    return out + '</g>'


# ------------------------------------------------------------------ retro logo treatments
SYM_BOX = (0, 0, 300, 270)


def sym_clip(uid, key='sil'):
    return f'<clipPath id="{uid}"><path d="{P[key]}"/></clipPath>'


def retro_halftone_depth(ink=INK, face=MW, dot=INK, ground=None, uid='rh', step=7.0):
    """Solid face, the 3D depth printed as halftone dots (comic print)."""
    dots = ''
    for j in range(int(270 / step) + 2):
        for i in range(int(300 / step) + 2):
            x = i * step + (step / 2 if j % 2 else 0); y = j * step
            r = step * .5 * (.35 + .65 * min(1, (x + y) / 420))
            dots += f'M{x+r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0'
    return (f'<defs>{sym_clip(uid+"s")}</defs><path d="{P["sil"]}" fill="{ground or W}" stroke="{ink}" stroke-width="5"/>'
            f'<path clip-path="url(#{uid}s)" d="{dots}" fill="{dot}"/>'
            f'<path d="{P["body"]}" fill="{ink}"/><path d="{P["face"]}" fill="{face}"/>')


def retro_halftone_face(ink=INK, face=MW, uid='rf', step=6.0):
    """Face shaded with a halftone ramp, like an old print ad."""
    dots = ''
    for j in range(int(270 / step) + 2):
        for i in range(int(300 / step) + 2):
            x = i * step + (step / 2 if j % 2 else 0); y = j * step
            t = max(0, min(1, (x * .6 + y) / 300 - .25)); r = step * .5 * t
            if r < .4: continue
            dots += f'M{x+r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0'
    return (f'<defs><clipPath id="{uid}f"><path d="{P["face"]}"/></clipPath></defs><path d="{P["sil"]}" fill="{ink}"/>'
            f'<path d="{P["face"]}" fill="{face}"/><path clip-path="url(#{uid}f)" d="{dots}" fill="{ink}"/>')


def retro_dotmatrix(on=L, off='#3a3a3a', face_on=MW, uid='rd', step=8.0):
    """LED dot-matrix sign: the whole symbol as a grid of dots."""
    grid = ''
    for j in range(int(270 / step) + 2):
        for i in range(int(300 / step) + 2):
            x, y, r = i * step, j * step, step * .36
            grid += f'M{x+r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0'
    return (f'<defs>{sym_clip(uid+"s")}<clipPath id="{uid}f"><path d="{P["face"]}"/></clipPath></defs>'
            f'<path d="{grid}" fill="{off}" opacity=".35"/><path clip-path="url(#{uid}s)" d="{grid}" fill="{on}"/>'
            f'<path clip-path="url(#{uid}f)" d="{grid}" fill="{face_on}"/>')


def retro_dither(ink=INK, face=MW, uid='rb', u=5.0):
    """1-bit Bayer dither: depth fades from solid to 50% to 25%, like an old handheld screen."""
    sq = ''
    for j in range(int(270 / u) + 1):
        for i in range(int(300 / u) + 1):
            t = max(0, min(1, 1 - ((i * u) + (j * u) * .4) / 360))
            if t > BAYER8[j % 8][i % 8]: sq += f'M{i*u:.1f} {j*u:.1f}h{u:.1f}v{u:.1f}h{-u:.1f}z'
    return (f'<defs>{sym_clip(uid+"s")}</defs><path d="{P["sil"]}" fill="{face}" stroke="{ink}" stroke-width="4"/>'
            f'<path clip-path="url(#{uid}s)" d="{sq}" fill="{ink}"/><path d="{P["face"]}" fill="{face}" stroke="{ink}" stroke-width="3"/>')


def retro_scan(ink=INK, face=MW, line=INK, uid='rs', gap=6.0):
    """CRT scanlines across the face."""
    ls = ''.join(f'M0 {y:.1f}h300v{gap*.42:.1f}h-300z' for y in [k * gap for k in range(int(270 / gap) + 1)])
    return (f'<defs><clipPath id="{uid}f"><path d="{P["face"]}"/></clipPath></defs><path d="{P["sil"]}" fill="{ink}"/>'
            f'<path d="{P["face"]}" fill="{face}"/><path clip-path="url(#{uid}f)" d="{ls}" fill="{line}" opacity=".55"/>')


def retro_offset(a=V, b=L, ink=INK, face=MW):
    """Misregistered print: violet and lime plates knocked off register under the black."""
    return (f'<path d="{P["sil"]}" fill="{b}" transform="translate(-7 6)"/><path d="{P["sil"]}" fill="{a}" transform="translate(7 -5)"/>'
            f'<path d="{P["sil"]}" fill="{ink}"/><path d="{P["face"]}" fill="{face}"/>')


def sym_at(body, x, y, s, rot=0):
    """Place a 300x270 symbol treatment centred at x,y with width s."""
    k = s / 300
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({k:.4f}) translate(-150 -135)">{body}</g>'


# ------------------------------------------------------------------ floor game frames
def game_frame(w, h, state=0, u=None):
    """Floor Fill: the Drift floor is the level. A block drops, you slide it, a full row lights up."""
    cols = 10; g = w / cols / 9; u = w / cols - g; c = u + g; rows = int(h / c)
    rnd = random.Random(11); floor = {}
    base = rows - 1
    heights = [3, 2, 4, 3, 1, 2, 4, 3, 2, 3]
    for i, hh in enumerate(heights):
        for k in range(hh):
            floor[(i, base - k)] = True
    gapc = 5
    full_row = base - 1
    for i in range(cols):
        if i != gapc: floor[(i, full_row)] = True
    if (gapc, full_row) in floor: del floor[(gapc, full_row)]
    out = [px(i * c, j * c, u) for (i, j) in floor]
    s = f'<rect width="{w}" height="{h}" fill="{DEEP}"/>'
    s += ''.join(f'<path d="{px(i*c, j*c, u)}" fill="none" stroke="#ffffff" stroke-opacity=".05"/>' for j in range(rows) for i in range(cols))
    s += f'<path d="{"".join(out)}" fill="{V}"/>'
    if state == 0:
        bi, bj = 2, 3
        s += lit(px(bi * c, bj * c, u) + px(bi * c, (bj + 1) * c, u), L)
        s += f'<path d="M{(bi-1)*c+u*.2} {(bj+.5)*c+u*.1}l{u*.5} {-u*.45}v{u*.9}z M{(bi+2)*c-u*.1} {(bj+.5)*c+u*.1}l{-u*.5} {-u*.45}v{u*.9}z" fill="{MW}" opacity=".8"/>'
    elif state == 1:
        bi, bj = gapc, full_row - 4
        s += ''.join(f'<path d="{px(bi*c, (full_row-k)*c, u)}" fill="none" stroke="{L}" stroke-width="2" stroke-dasharray="4 4"/>' for k in (0, 1))
        s += lit(px(bi * c, bj * c, u) + px(bi * c, (bj + 1) * c, u), L)
    else:
        row = ''.join(px(i * c, full_row * c, u) for i in range(cols))
        s += lit(row, L, 'g', 1.0)
        s += lit(px(gapc * c, (full_row - 1) * c, u), L)
    return s
