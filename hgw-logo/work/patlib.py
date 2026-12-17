"""HGW pattern system: one atom (the chamfer pixel), one grid, many patterns.

Atom    : square pixel, side u, bottom-right corner cut at 45 deg by u/4
          (the same cut the homepage UI uses on cards and buttons).
Grid    : cell = u + gap, gap = u/8.
Glow    : a lit pixel = pixel + blurred copy behind it (lime or violet).
"""
import random, math

V, L, CH, MW, INK = '#683AFC', '#CAFF61', '#262527', '#F2F2F2', '#212121'
DEEP = '#0B0B0F'          # UI near-black from the homepage wireframe
CARD = '#131519'          # UI card surface from the wireframe
V_LT = '#8A66FF'          # tonal violet (violet + 20% white) for violet-on-violet
V_DK = '#4F22E0'          # tonal violet (violet + 15% black)

BAYER8 = None
def _bayer(n):
    if n == 1: return [[0]]
    m = _bayer(n // 2); k = n // 2; o = [[0] * n for _ in range(n)]
    for y in range(k):
        for x in range(k):
            v = m[y][x] * 4
            o[y][x], o[y][x + k], o[y + k][x], o[y + k][x + k] = v, v + 2, v + 3, v + 1
    return o
BAYER8 = [[v / 64 + 1 / 128 for v in r] for r in _bayer(8)]


def px(x, y, s, cut=None, rot=0):
    """Chamfer pixel path. rot: which corner is cut 0=BR 1=BL 2=TL 3=TR."""
    c = s / 4 if cut is None else cut
    X, Y, R, B = x, y, x + s, y + s
    if rot == 0: pts = [(X, Y), (R, Y), (R, B - c), (R - c, B), (X, B)]
    elif rot == 1: pts = [(X, Y), (R, Y), (R, B), (X + c, B), (X, B - c)]
    elif rot == 2: pts = [(X + c, Y), (R, Y), (R, B), (X, B), (X, Y + c)]
    else: pts = [(X, Y), (R - c, Y), (R, Y + c), (R, B), (X, B)]
    return 'M' + 'L'.join(f'{a:.2f} {b:.2f}' for a, b in pts) + 'Z'


def bar(x, y, w, h, cut=None):
    """Chamfered bar (merged pixels): same 45 deg cut, size from the bar height."""
    c = h / 4 if cut is None else cut
    return f'M{x:.2f} {y:.2f}H{x+w:.2f}V{y+h-c:.2f}L{x+w-c:.2f} {y+h:.2f}H{x:.2f}Z'


def glowdefs(uid='g', blur=6):
    return (f'<filter id="{uid}" x="-150%" y="-150%" width="400%" height="400%">'
            f'<feGaussianBlur stdDeviation="{blur}"/></filter>'
            f'<filter id="{uid}w" x="-300%" y="-300%" width="700%" height="700%">'
            f'<feGaussianBlur stdDeviation="{blur*3.5}"/></filter>')


def lit(d, col, uid='g', strength=1.0):
    return (f'<path d="{d}" fill="{col}" filter="url(#{uid}w)" opacity="{0.55*strength:.2f}"/>'
            f'<path d="{d}" fill="{col}" filter="url(#{uid})" opacity="{1.0*strength:.2f}"/>'
            f'<path d="{d}" fill="{col}"/>')


def svg(w, h, body, bg=None, defs=''):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs>{defs}</defs>{b}{body}</svg>')


# ------------------------------------------------------------------ density
def density(src, i, j, cols, rows, reach):
    """0..1 field. Corners use a 45 deg (L1) front so the macro edge of every
    pattern is itself a chamfer. src: 'br','bl','tr','tl','r','l','b','t','c'"""
    u, v = (i + .5) / cols, (j + .5) / rows
    asp = rows / cols
    if src == 'c':
        d = math.hypot(u - .5, (v - .5) * asp) * 2
    elif len(src) == 2:
        ux = 1 - u if src[1] == 'r' else u
        vy = 1 - v if src[0] == 'b' else v
        d = (ux + vy * asp) / (1 + asp) * 2
    elif src in 'rl': d = 1 - u if src == 'r' else u
    else: d = 1 - v if src == 'b' else v
    return max(0.0, min(1.0, 1 - d / reach))


def thr(i, j, rnd, mix=.35):
    """Dither threshold: ordered Bayer softened with noise so it never reads as a checkerboard."""
    return BAYER8[j % 8][i % 8] * (1 - mix) + rnd.random() * mix


def cells(w, h, u):
    g = u / 8; c = u + g
    return int(w // c) + 1, int(h // c) + 1, c


# ------------------------------------------------------------------ patterns
def drift(w, h, u=24, src='br', reach=1.0, col=V, lit_col=None, lit_n=2, seed=3,
          mega=True, uid='g', jitter=.12):
    """CORE. Bayer-dithered chamfer pixels dissolving away from a source edge.
    Near the source, 2x2 pixels merge into mega-pixels (the 'level' bit)."""
    cols, rows, c = cells(w, h, u)
    rnd = random.Random(seed); out = []; used = set(); cand = []
    if mega:
        for j in range(0, rows - 1, 2):
            for i in range(0, cols - 1, 2):
                dv = density(src, i + .5, j + .5, cols, rows, reach)
                if .55 < dv < .8 and rnd.random() < .22:
                    out.append(px(i * c, j * c, c + u, None))
                    used |= {(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)}
    for j in range(rows):
        for i in range(cols):
            if (i, j) in used: continue
            dv = density(src, i, j, cols, rows, reach)
            if dv > thr(i, j, rnd):
                out.append(px(i * c, j * c, u)); cand.append((dv, i, j))
    body = f'<path fill="{col}" d="{"".join(out)}"/>'
    if lit_col and lit_n:
        mids = [t for t in cand if .25 < t[0] < .6]; rnd.shuffle(mids)
        for _, i, j in mids[:lit_n]:
            body += lit(px(i * c, j * c, u), lit_col, uid)
    return body


def rush(w, h, u=24, period=6, on=2, col=V, fade=None, reach=1.0, seed=1, point='r'):
    """Chevrons made of pixels, pointing like the play button. Motion / drops / deals."""
    cols, rows, c = cells(w, h, u); out = []; mid = rows / 2 - .5
    rnd = random.Random(seed)
    for j in range(rows):
        for i in range(cols):
            k = i + abs(j - mid) if point == 'r' else -i + abs(j - mid)
            if (k % period) < on:
                if fade:
                    dv = density(fade, i, j, cols, rows, reach) + (rnd.random() - .5) * .1
                    if dv <= BAYER8[j % 8][i % 8]: continue
                out.append(px(i * c, j * c, u))
    return f'<path fill="{col}" d="{"".join(out)}"/>'


def stair(w, h, u=24, period=5, on=2, col=V, fade=None, reach=1.0, seed=1):
    """45 deg stepped diagonal bands. The angle language of the UI, pixel-built."""
    cols, rows, c = cells(w, h, u); out = []; rnd = random.Random(seed)
    for j in range(rows):
        for i in range(cols):
            if ((i + j) % period) < on:
                if fade:
                    dv = density(fade, i, j, cols, rows, reach) + (rnd.random() - .5) * .1
                    if dv <= BAYER8[j % 8][i % 8]: continue
                out.append(px(i * c, j * c, u))
    return f'<path fill="{col}" d="{"".join(out)}"/>'


def gridglow(w, h, u=24, line='#ffffff', line_op=.10, fill=None, fill_p=.05, lit_col=L,
             lit_n=3, seed=5, uid='g', fade=None, reach=1.2):
    """Outline pixel grid with a few filled and a few lit pixels. Dark UI surfaces."""
    cols, rows, c = cells(w, h, u); rnd = random.Random(seed)
    outl, fl, lits = [], [], []
    for j in range(rows):
        for i in range(cols):
            if fade:
                dv = density(fade, i, j, cols, rows, reach)
                if dv <= BAYER8[j % 8][i % 8] * .9: continue
            d = px(i * c + .5, j * c + .5, u - 1)
            outl.append(d)
            r = rnd.random()
            if fill and r < fill_p: fl.append(px(i * c, j * c, u))
            elif r > 1 - lit_n / (cols * rows) * 1.0: lits.append(px(i * c, j * c, u))
    s = f'<path fill="none" stroke="{line}" stroke-opacity="{line_op}" stroke-width="1" d="{"".join(outl)}"/>'
    if fl: s += f'<path fill="{fill}" d="{"".join(fl)}"/>'
    for d in lits[:lit_n]: s += lit(d, lit_col, uid)
    return s


def pad(w, h, u=16, col=V, col2=None, seed=2, lit_col=None, uid='g', fade=None, reach=1.1):
    """D-pad plus + face-button cluster, from the controller in the symbol. Tile 12x7 cells."""
    cols, rows, c = cells(w, h, u); out, out2 = [], []; rnd = random.Random(seed)
    plus = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]
    btn = [(7, 0), (6, 1), (8, 1), (7, 2)]
    tw, th = 12, 5
    lits = []
    for tj in range(-1, rows // th + 2):
        for ti in range(-1, cols // tw + 2):
            ox = ti * tw + (6 if tj % 2 else 0); oy = tj * th + 1
            if fade:
                dv = density(fade, ox + 4, oy + 1, cols, rows, reach) + (rnd.random() - .5) * .2
                if dv < .25: continue
            for a, b in plus: out.append(px((ox + a) * c, (oy + b) * c, u))
            for a, b in btn:
                (out2 if col2 else out).append(px((ox + a) * c, (oy + b) * c, u))
            if lit_col and rnd.random() < .08:
                a, b = rnd.choice(btn); lits.append(px((ox + a) * c, (oy + b) * c, u))
    s = f'<path fill="{col}" d="{"".join(out)}"/>'
    if col2: s += f'<path fill="{col2}" d="{"".join(out2)}"/>'
    for d in lits[:3]: s += lit(d, lit_col, uid)
    return s


def scan(w, h, u=12, col=V, col2=None, seed=4, fade=None, reach=1.0, lit_col=None, uid='g'):
    """Scanlines: pixels merge into chamfered bars of random length. Screens / PicXL."""
    rnd = random.Random(seed); g = u / 8; c = u + g
    rows = int(h // (c * 1.5)) + 1; out, out2, lits = [], [], []
    for r in range(rows):
        y = r * c * 1.5; x = rnd.choice([0, c, 2 * c]) - c * 2
        while x < w:
            n = rnd.choice([1, 1, 2, 3, 4, 6, 9, 14]); gapn = rnd.choice([1, 1, 2, 3, 5])
            bw = n * c - g
            ok = True
            if fade:
                dv = density(fade, (x + bw / 2) / c, r * 1.5, w / c, h / c, reach) + (rnd.random() - .5) * .15
                ok = dv > BAYER8[r % 8][int(x / c) % 8]
            if ok:
                d = bar(x, y, bw, u)
                if col2 and n <= 2 and rnd.random() < .5: out2.append(d)
                else: out.append(d)
                if lit_col and n == 1 and rnd.random() < .04: lits.append(d)
            x += (n + gapn) * c
    s = f'<path fill="{col}" d="{"".join(out)}"/>'
    if col2: s += f'<path fill="{col2}" d="{"".join(out2)}"/>'
    for d in lits[:3]: s += lit(d, lit_col, uid)
    return s


def levelup(w, h, u=20, col=V, top=L, seed=6, uid='g', glow=True, step=1, start=1, lo=0):
    """Rising stepped columns: progress, refuel, level-up. Top pixel lit."""
    cols, rows, c = cells(w, h, u); out = []; tops = []; rnd = random.Random(seed)
    for i in range(cols):
        if i < lo * cols: continue
        hgt = min(rows, start + int(i * step * rows / cols) + rnd.choice([0, 0, 1]))
        for k in range(hgt):
            y = h - (k + 1) * c + c - u
            d = px(i * c, y, u)
            (tops if k == hgt - 1 else out).append(d)
    s = f'<path fill="{col}" d="{"".join(out)}"/>'
    for n, d in enumerate(tops):
        s += lit(d, top, uid, .7) if (glow and n % 3 == 2) else f'<path fill="{top}" d="{d}"/>'
    return s


def swap(w, h, u=20, col=V, col2=L, period=7, on=2):
    """Exchange / buyback: top half chevrons point right, bottom half left."""
    cols, rows, c = cells(w, h, u); a, b = [], []
    half = rows // 2; mid1 = half / 2 - .5; mid2 = half + (rows - half) / 2 - .5
    for j in range(rows):
        for i in range(cols):
            if j < half:
                if ((i - abs(j - mid1)) % period) < on: a.append(px(i * c, j * c, u))
            else:
                if ((-i - abs(j - mid2)) % period) < on: b.append(px(i * c, j * c, u, rot=1))
    return f'<path fill="{col}" d="{"".join(a)}"/><path fill="{col2}" d="{"".join(b)}"/>'


def brackets(w, h, u=14, col=L, arm=3, inset=0, lit_col=None, uid='g'):
    """HUD corner brackets built from pixels; the corner pixel carries the chamfer."""
    g = u / 8; c = u + g; out = []
    for (cx, cy, sx, sy, rot) in [(inset, inset, 1, 1, 2), (w - inset - u, inset, -1, 1, 3),
                                  (inset, h - inset - u, 1, -1, 1), (w - inset - u, h - inset - u, -1, -1, 0)]:
        out.append(px(cx, cy, u, rot=rot))
        for k in range(1, arm):
            out.append(px(cx + sx * k * c, cy, u)); out.append(px(cx, cy + sy * k * c, u))
    return f'<path fill="{col}" d="{"".join(out)}"/>'


def chamfer_rect(x, y, w, h, cut, corner='br'):
    if corner == 'br':
        return f'M{x} {y}H{x+w}V{y+h-cut}L{x+w-cut} {y+h}H{x}Z'
    if corner == 'tl+br':
        return f'M{x+cut} {y}H{x+w}V{y+h-cut}L{x+w-cut} {y+h}H{x}V{y+cut}Z'
    return f'M{x} {y}H{x+w}V{y+h}H{x}Z'


def underglow(x, y, w, col=L, uid='ug', h=3):
    """The lime underglow line from the homepage cards: fades out at both ends."""
    return (f'<linearGradient id="{uid}" x1="0" x2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset=".25" stop-color="{col}"/><stop offset=".75" stop-color="{col}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>'
            f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="url(#{uid})"/>'
            f'<rect x="{x}" y="{y-h*4}" width="{w}" height="{h*4}" fill="url(#{uid})" opacity=".25" filter="url(#{uid}b)"/>'
            f'<filter id="{uid}b" x="-20%" y="-300%" width="140%" height="700%"><feGaussianBlur stdDeviation="{h*2}"/></filter>')
