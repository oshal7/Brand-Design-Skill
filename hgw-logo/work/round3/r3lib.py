"""Round 3: a system grown from the logo, not from the website.
Logo features used: the pad shape (one big round corner + three small ones, like the bowl of the 6 and the 9),
the solid depth down-right, the tilt, the curl, the controls, the sticker style (Misty face, ink outline)."""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round2'))
from r2lib import *          # noqa  (colours, P, glyph, G, stage, product, retro_*, sym_at ...)
import patlib, r2lib

# ------------------------------------------------------------------ logo measurements (from the symbol)
RB, RS = .50, .14     # big corner radius (the bowl of the 6 / 9) and small corner radius, × tile side
DEPTH = .12           # solid depth down-right, × tile side
TILT = -12            # both pads lean ~12° anticlockwise


def padtile(x, y, w, h=None, kind='6', rb=RB, rs=RS):
    """The core unit: the silhouette of one pad. '6' = big corner top-left, '9' = big corner bottom-right."""
    h = w if h is None else h; m = min(w, h); B, s = rb * m, rs * m
    tl, tr, br, bl = {'6': (B, s, s, s), '9': (s, s, B, s), 'sq': (s, s, s, s)}[kind]
    return (f'M{x+tl:.2f} {y:.2f}H{x+w-tr:.2f}A{tr:.2f} {tr:.2f} 0 0 1 {x+w:.2f} {y+tr:.2f}'
            f'V{y+h-br:.2f}A{br:.2f} {br:.2f} 0 0 1 {x+w-br:.2f} {y+h:.2f}'
            f'H{x+bl:.2f}A{bl:.2f} {bl:.2f} 0 0 1 {x:.2f} {y+h-bl:.2f}'
            f'V{y+tl:.2f}A{tl:.2f} {tl:.2f} 0 0 1 {x+tl:.2f} {y:.2f}Z')


def pop(d, ink, depth, steps=None):
    """Logo depth: the same shape stacked down-right in ink."""
    steps = steps or max(2, int(depth / 1.2)); out = ''
    for k in range(steps, 0, -1):
        t = depth * k / steps; out += f'<path d="{d}" fill="{ink}" transform="translate({t:.2f} {t:.2f})"/>'
    return out


def poptile(x, y, s, face=MW, ink=INK, kind='6', rot=TILT, depth=None, sw=None, inner=''):
    depth = s * DEPTH if depth is None else depth; sw = s * .045 if sw is None else sw
    d = padtile(-s / 2, -s / 2, s, kind=kind)
    return (f'<g transform="translate({x+s/2:.1f} {y+s/2:.1f}) rotate({rot})">{pop(d, ink, depth)}'
            f'<path d="{d}" fill="{face}" stroke="{ink}" stroke-width="{sw:.1f}"/>{inner}</g>')


def _px(x, y, s, cut=None, rot=0):
    return padtile(x, y, s, kind='6' if int(round(x / max(s, 1) + y / max(s, 1))) % 2 == 0 else '9')


def use_pad_unit():
    """Swap the chamfer pixel for the pad tile in every existing pattern generator."""
    patlib.px = _px; r2lib.px = _px


# ------------------------------------------------------------------ logo features as drawable parts
def curl(cx, cy, s, ink=INK, rot=0, sw=None):
    """The hook of the 6 / 9: a short arc with round ends."""
    sw = s * .2 if sw is None else sw
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s/100:.3f})">'
            f'<path d="M-38 22C-40 -14 -8 -34 30 -24" fill="none" stroke="{ink}" stroke-width="{sw*100/s:.1f}" stroke-linecap="round"/></g>')


def dpad(cx, cy, s, col=INK, rot=0):
    """The logo D-pad: four rounded petals pointing in, set as an X."""
    pet = 'M-9 -46H9Q14 -46 14 -41V-14L0 0L-14 -14V-41Q-14 -46 -9 -46Z'
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot + 20}) scale({s/100:.3f})">'
            + ''.join(f'<path d="{pet}" fill="{col}" transform="rotate({a}) translate(0 -4)"/>' for a in (0, 90, 180, 270)) + '</g>')


def buttons(cx, cy, s, col=INK, hole=MW, rot=0):
    """The logo button cluster: a disc with four holes."""
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s/100:.3f})"><circle r="48" fill="{col}"/>'
            + ''.join(f'<circle cx="{26*math.cos(math.radians(a)):.1f}" cy="{26*math.sin(math.radians(a)):.1f}" r="12" fill="{hole}"/>' for a in (-90, 0, 90, 180)) + '</g>')


def sym_part(which, uid, body):
    """Show one pad: the other one is faded back (the pads overlap, so a hard clip would cut the depth)."""
    poly = {'6': '147,0 300,0 300,270 160,270 163,212 147,165 141,80', '9': '0,0 147,0 141,80 147,165 163,212 160,270 0,270'}[which]
    return body + f'<polygon points="{poly}" fill="{W}" opacity=".82"/>'


def symbol(ink=INK, face=MW):
    return f'<path d="{P["sil"]}" fill="{ink}"/><path d="{P["face"]}" fill="{face}"/>'


# ------------------------------------------------------------------ fields (patterns) built from the features
def density_at(x, y, w, h, src='br', reach=1.0):
    fx, fy = x / w, y / h
    v = {'br': (fx + fy) / 2, 'bl': ((1 - fx) + fy) / 2, 'r': fx, 'b': fy, 'tr': (fx + (1 - fy)) / 2}[src]
    return max(0, min(1, (v - (1 - reach)) / reach))


def field(w, h, cell, draw, src='br', reach=1.0, seed=3, keep=.15, jit=.25):
    rnd = random.Random(seed); out = ''
    for j in range(-1, int(h / cell) + 2):
        for i in range(-1, int(w / cell) + 2):
            x = (i + (.5 if j % 2 else 0)) * cell + rnd.uniform(-jit, jit) * cell; y = j * cell + rnd.uniform(-jit, jit) * cell
            dv = density_at(x, y, w, h, src, reach)
            if dv > keep and rnd.random() < dv * 1.15:
                out += draw(x, y, dv, rnd)
    return out


def f_pop(w, h, s=None, faces=(MW,), ink=INK, src='br', seed=3, reach=1.0):
    s = s or w / 9
    return field(w, h, s * 1.35, lambda x, y, dv, r: poptile(x - s / 2, y - s / 2, s * (.55 + .45 * dv), r.choice(faces), ink,
                                                            r.choice('69'), TILT + r.uniform(-8, 8)), src, reach, seed)


def f_curl(w, h, s=None, inks=(INK,), src='br', seed=4, reach=1.0):
    s = s or w / 9
    return field(w, h, s * 1.1, lambda x, y, dv, r: curl(x, y, s * (.5 + .5 * dv), r.choice(inks), r.choice([0, 90, 180, 270]) + r.uniform(-15, 15)), src, reach, seed)


def f_controls(w, h, s=None, col=MW, col2=L, hole=V, src='br', seed=5, reach=1.0):
    s = s or w / 9

    def dr(x, y, dv, r):
        k = s * (.45 + .5 * dv); rot = TILT + r.uniform(-10, 10)
        return dpad(x, y, k, col, rot) if r.random() < .55 else buttons(x, y, k * .9, col2, hole, rot)
    return field(w, h, s * 1.2, dr, src, reach, seed)


def f_dots(w, h, step=14, col=V, src='br', reach=1.1, angle=15, rmin=.0, rmax=.5):
    """Comic halftone: dot size ramps toward a corner."""
    out = ''; diag = int(math.hypot(w, h) / step) + 2; a = math.radians(angle)
    for j in range(-diag, diag):
        for i in range(-diag, diag):
            u, v = i * step, j * step
            x = w / 2 + u * math.cos(a) - v * math.sin(a); y = h / 2 + u * math.sin(a) + v * math.cos(a)
            if -step < x < w + step and -step < y < h + step:
                r = step * (rmin + (rmax - rmin) * density_at(x, y, w, h, src, reach))
                if r > .4: out += f'M{x+r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0'
    return f'<path d="{out}" fill="{col}"/>'


def f_pair(w, h, s=None, a=MW, b=L, ink=INK):
    """6-tile + 9-tile side by side, like the logo, as a wallpaper."""
    s = s or w / 8; out = ''; gx, gy = s * 2.5, s * 1.6
    for j in range(-1, int(h / gy) + 2):
        for i in range(-1, int(w / gx) + 2):
            x = i * gx + (gx / 2 if j % 2 else 0); y = j * gy
            out += poptile(x, y, s, a, ink, '6', TILT) + poptile(x + s * .98, y + s * .22, s, b, ink, '9', TILT)
    return out


# ------------------------------------------------------------------ comic-dot logo (full coverage)
def _screen(step, rfun, angle=15):
    out = ''; a = math.radians(angle)
    for j in range(-60, 61):
        for i in range(-60, 61):
            u, v = i * step, j * step
            x = 150 + u * math.cos(a) - v * math.sin(a); y = 135 + u * math.sin(a) + v * math.cos(a)
            if -step < x < 300 + step and -step < y < 270 + step:
                r = rfun(x, y)
                if r > .3: out += f'M{x+r:.2f} {y:.2f}a{r:.2f} {r:.2f} 0 1 0 {-2*r:.2f} 0a{r:.2f} {r:.2f} 0 1 0 {2*r:.2f} 0'
    return out


def comic(variant, uid):
    sil, body, face = P['sil'], P['body'], P['face']
    cl = (f'<defs><clipPath id="{uid}s"><path d="{sil}"/></clipPath><clipPath id="{uid}f"><path d="{face}"/></clipPath></defs>')
    if variant == 'benday':      # violet Ben-Day dots over the whole face
        return cl + f'<path d="{sil}" fill="{INK}"/><path d="{face}" fill="{MW}"/><path clip-path="url(#{uid}f)" d="{_screen(5.2, lambda x, y: 1.75)}" fill="{V}"/>'
    if variant == 'comic':       # charcoal dots on the face, heavier dots on the depth
        return (cl + f'<path d="{sil}" fill="{W}"/><path clip-path="url(#{uid}s)" d="{_screen(5.0, lambda x, y: 2.05)}" fill="{INK}"/>'
                f'<path d="{body}" fill="{INK}"/><path d="{face}" fill="{MW}"/><path clip-path="url(#{uid}f)" d="{_screen(5.0, lambda x, y: 1.3)}" fill="{INK}"/>')
    if variant == 'ramp':        # dot ramp across the whole face, never fading to nothing
        return (cl + f'<path d="{sil}" fill="{INK}"/><path d="{face}" fill="{MW}"/>'
                f'<path clip-path="url(#{uid}f)" d="{_screen(5.6, lambda x, y: .7 + 1.6 * min(1, (x * .7 + y) / 380))}" fill="{INK}"/>')
    if variant == 'lime':        # lime face fully dotted in violet, violet ink
        return cl + f'<path d="{sil}" fill="{V}"/><path d="{face}" fill="{L}"/><path clip-path="url(#{uid}f)" d="{_screen(5.2, lambda x, y: 1.6)}" fill="{V}"/>'
    if variant == 'dotsonly':    # only dots: the depth in big dots, the face in small, outline solid
        return (cl + f'<path clip-path="url(#{uid}s)" d="{_screen(5.0, lambda x, y: 2.2)}" fill="{INK}"/>'
                f'<path d="{face}" fill="{W}"/><path clip-path="url(#{uid}f)" d="{_screen(5.0, lambda x, y: 1.05)}" fill="{INK}"/>'
                f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    if variant == 'twoscreen':   # cheap-print look: violet and lime screens at two angles
        return (cl + f'<path d="{sil}" fill="{INK}"/><path d="{face}" fill="{W}"/>'
                f'<path clip-path="url(#{uid}f)" d="{_screen(6.0, lambda x, y: 1.9, 15)}" fill="{L}"/>'
                f'<path clip-path="url(#{uid}f)" d="{_screen(6.0, lambda x, y: 1.25, 75)}" fill="{V}" opacity=".9"/>')
    raise KeyError(variant)
