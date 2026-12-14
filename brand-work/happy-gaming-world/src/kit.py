"""Shared toolkit for the Happy Gaming World brand book.

Logo DNA (measured from the supplied logo, symbol height = H):
  keyline   ~4.5% H   violet outline around a lavender fill
  extrusion ~12% H    solid, no blur, falling bottom-right at 45 deg
  tilt      -6 deg    the pads lean back
  corners   ~35% W    soft squircles
  controls  d-pad (four petals) + button disc (four keys), the disc doubles as an "O"

`sticker()` applies the same construction to Host Grotesk so type and logo speak one language.
"""
import base64
import math
import os
import re

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from palette import FUNCTIONAL, GRADIENTS, INK, VIOLET, VOLT

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONTS = os.environ.get("HGW_FONTS", "/tmp/claude-0/s/180956700824/scratchpad/fonts")
FONT_B64 = base64.b64encode(open(os.path.join(HERE, "HostGrotesk.woff2"), "rb").read()).decode()
G = {g["name"]: g["css"] for g in GRADIENTS}
W = "#FFFFFF"

KEY = 0.085       # keyline as a fraction of cap height for type (optically matched to the logo's 4.5% of symbol)
DEPTH = 0.16      # extrusion depth as a fraction of cap height
TILT = -6         # degrees

_fonts = {}


def font(weight):
    if weight not in _fonts:
        _fonts[weight] = TTFont(os.path.join(FONTS, f"HG-{weight}.ttf"))
    return _fonts[weight]


def glyph_run(txt, weight=800, size=100, track=-0.03):
    """Return list of (glyphname, x) and total advance for txt at size (baseline y=0)."""
    f = font(weight)
    cm, hm, s = f.getBestCmap(), f["hmtx"], size / f["head"].unitsPerEm
    out, x = [], 0.0
    for ch in txt:
        if ch == " ":
            x += hm[cm[32]][0] * s + track * size
            continue
        g = cm[ord(ch)]
        out.append((g, x))
        x += hm[g][0] * s + track * size
    return out, x - track * size


def text_d(txt, weight=800, size=100, x=0, y=0, track=-0.03):
    f = font(weight)
    gs, s = f.getGlyphSet(), size / f["head"].unitsPerEm
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}")
    run, adv = glyph_run(txt, weight, size, track)
    for g, gx in run:
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x + gx, y)))
    return pen.getCommands(), adv


def cap_height(weight=800):
    f = font(weight)
    return f["OS/2"].sCapHeight / f["head"].unitsPerEm


def button_disc(cx, cy, r, fill, hole):
    """The logo's button cluster as a glyph (used as an 'O')."""
    k = r * 0.23
    d = r * 0.45
    keys = "".join(f'<circle cx="{cx + dx * d:.1f}" cy="{cy + dy * d:.1f}" r="{k:.1f}" fill="{hole}"/>'
                   for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)))
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"/>' + keys


def dpad(cx, cy, r, fill):
    """The logo's d-pad: four soft petals."""
    pw, ph = r * 0.62, r * 0.78
    petals = "".join(
        f'<rect x="{-pw / 2:.1f}" y="{-r:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="{pw * 0.42:.1f}" '
        f'transform="translate({cx:.1f} {cy:.1f}) rotate({a})"/>' for a in (0, 90, 180, 270))
    return f'<g fill="{fill}">{petals}</g>'


STYLES = {   # fill, keyline, extrusion
    "classic": (VIOLET[100], VIOLET[700], VIOLET[700]),    # = the logo
    "white": (W, VIOLET[700], VIOLET[900]),
    "volt": (VOLT[300], VIOLET[900], VIOLET[900]),
    "violet": (VIOLET[700], VIOLET[900], VIOLET[900]),
    "night": (VOLT[300], INK[950], VIOLET[700]),
}


def sticker(lines, size=120, style="classic", weight=800, leading=0.96, track=-0.035, tilt=TILT,
            align="left", stagger=0.0, width=None, o_disc=None, flat=False, colors=None):
    """Sticker type: Host Grotesk with the logo's keyline + extrusion (+ tilt). Returns an <svg> string.

    lines   list of strings; a line may contain '●' to place the button disc as an O (o_disc overrides).
    stagger each following line shifts right by stagger * size (the two-pad offset).
    flat    no keyline / extrusion (for the flat headline style).
    colors  optional per-line fill override list.
    """
    fill, key, ext = STYLES[style]
    ch = cap_height(weight) * size
    kw = 0 if flat else KEY * ch
    depth = 0 if flat else DEPTH * ch
    lh = size * leading
    body, maxw = "", 0
    widths = []
    for i, line in enumerate(lines):
        segs = line.split("●")
        w = 0
        for j, seg in enumerate(segs):
            _, a = text_d(seg, weight, size, 0, 0, track)
            w += a
            if j < len(segs) - 1:
                w += ch * 1.02 + track * size * 2
        widths.append(w)
    maxw = max(widths) + stagger * size * (len(lines) - 1)
    layers = []
    for i, line in enumerate(lines):
        if align == "center":
            x = (maxw - widths[i]) / 2
        elif align == "right":
            x = maxw - widths[i]
        else:
            x = stagger * size * i
        y = ch + i * lh
        segs = line.split("●")
        lf = colors[i] if colors and colors[i] else fill
        lb = ""
        for j, seg in enumerate(segs):
            d, a = text_d(seg, weight, size, x, y, track)
            lb += f'<path d="{d}" fill="{lf}"/>'
            x += a
            if j < len(segs) - 1:
                r = ch * 0.51
                x += track * size
                lb += button_disc(x + r, y - ch / 2, r, lf, key if not flat else VIOLET[100])
                x += 2 * r + track * size
        layers.append(lb)
    pad = kw + 4
    H = ch + (len(lines) - 1) * lh
    desc = size * 0.22 if any(c in "".join(lines) for c in "gjpqy,") else 0
    vb_w, vb_h = maxw + 2 * pad + depth, H + 2 * pad + depth + desc
    if flat:
        inner = "".join(layers)
    else:
        inner = ""
        steps = max(6, int(depth / 1.2))
        for i, lb in enumerate(layers):      # each line is its own sticker; later lines sit in front
            gid = f"s{abs(hash((tuple(lines), size, style, weight, i))) % 10**9}"
            shape = re.sub(r'fill="[^"]+"', "", lb)
            ext_layers = "".join(f'<use href="#{gid}" transform="translate({depth * k / steps:.2f} {depth * k / steps:.2f})"/>'
                                 for k in range(1, steps + 1))
            inner += (f'<defs><g id="{gid}">{shape}</g></defs>'
                      f'<g fill="{ext}" stroke="{ext}" stroke-width="{2 * kw:.1f}" stroke-linejoin="round">{ext_layers}</g>'
                      f'<use href="#{gid}" fill="{key}" stroke="{key}" stroke-width="{2 * kw:.1f}" stroke-linejoin="round"/>{lb}')
    t = f' transform="rotate({tilt} {vb_w / 2:.0f} {vb_h / 2:.0f})"' if tilt else ""
    extra = abs(math.sin(math.radians(tilt))) * vb_w if tilt else 0
    wattr = f' width="{width}"' if width else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad:.0f} {-pad - extra / 2:.0f} {vb_w:.0f} {vb_h + extra:.0f}"{wattr}>'
            f'<g{t}>{inner}</g></svg>')


def logo(name, w, style=""):
    s = open(os.path.join(ROOT, "logo", name)).read()
    s = re.sub(r"<title>.*?</title>", "", s)
    return s.replace("<svg ", f'<svg width="{w}" style="{style}" ', 1)


BASE_CSS = f"""
@font-face{{font-family:HG;src:url(data:font/woff2;base64,{FONT_B64}) format('woff2');font-weight:300 800}}
*{{box-sizing:border-box;margin:0}}
body{{font-family:HG,sans-serif;background:{INK[50]};color:{INK[950]};width:1600px;padding:72px 72px 96px}}
.top{{display:flex;justify-content:space-between;align-items:flex-start}}
.kicker{{font-weight:700;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:{VIOLET[700]}}}
h1{{font-weight:800;font-size:76px;letter-spacing:-.035em;line-height:.92;margin-top:14px}}
.lead{{font-weight:430;font-size:21px;color:{INK[600]};max-width:900px;margin-top:22px;line-height:1.45}}
h2{{font-weight:700;font-size:34px;letter-spacing:-.02em;margin:84px 0 8px;display:flex;gap:16px;align-items:baseline}}
h2 small{{font-weight:600;font-size:14px;letter-spacing:.14em;color:{VIOLET[700]}}}
.sub{{font-size:17px;color:{INK[600]};max-width:1000px;line-height:1.5;margin-bottom:26px}}
.grid{{display:grid;gap:16px}}
.card{{background:#fff;border-radius:28px;padding:28px;border:1px solid {INK[200]};position:relative;overflow:hidden}}
.mono{{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}}
.tag{{display:inline-block;font-weight:700;font-size:11px;letter-spacing:.1em;padding:5px 9px;border-radius:7px;text-transform:uppercase}}
.x,.ok{{position:absolute;top:14px;right:14px;width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px;color:#fff;z-index:5}}
.x{{background:{FUNCTIONAL['error']}}} .ok{{background:{FUNCTIONAL['success']}}}
.cap{{font-size:14.5px;color:{INK[600]};line-height:1.45;margin-top:12px}} .cap b{{color:{INK[950]}}}
.lbl{{font-weight:700;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:{VIOLET[700]}}}
table{{border-collapse:collapse;width:100%;font-size:15px}}
th,td{{padding:14px 12px;text-align:left;border-bottom:1px solid {INK[200]};vertical-align:middle}}
th{{font-weight:600;color:{INK[600]};font-size:12.5px;letter-spacing:.08em;text-transform:uppercase}}
.foot{{margin-top:90px;display:flex;justify-content:space-between;color:{INK[500]};font-size:13px;border-top:1px solid {INK[200]};padding-top:20px}}
"""


def page(title, kicker, h1, lead, body, num):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{BASE_CSS}</style></head><body>'
            f'<div class="top"><div><div class="kicker">{kicker}</div><h1>{h1}</h1><p class="lead">{lead}</p></div>'
            f'{logo("hgw-horizontal-primary.svg", 230)}</div>{body}'
            f'<div class="foot"><span>Happy Gaming World · Brand book</span><span>{num}</span></div></body></html>')


_uid = [0]


def sticker_art(shapes, vb, fill=None, key=None, ext=None, kw=2.2, depth=3.5, width=64, detail="", style="classic",
                tilt=0):
    """Any filled SVG shapes with the logo's keyline + 45deg extrusion. `detail` is drawn on top (in key colour)."""
    f0, k0, e0 = STYLES[style]
    fill, key, ext = fill or f0, key or k0, ext or e0
    _uid[0] += 1
    gid = f"a{_uid[0]}"
    x, y, w, h = vb
    steps = max(4, int(depth / 0.5))
    ext_l = "".join(f'<use href="#{gid}" transform="translate({depth * k / steps:.2f} {depth * k / steps:.2f})"/>'
                    for k in range(1, steps + 1))
    t = f' transform="rotate({tilt} {x + w / 2} {y + h / 2})"' if tilt else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x - kw - 1} {y - kw - 1} {w + 2 * kw + depth + 2} {h + 2 * kw + depth + 2}" width="{width}">'
            f'<defs><g id="{gid}">{shapes}</g></defs><g{t}>'
            f'<g fill="{ext}" stroke="{ext}" stroke-width="{2 * kw}" stroke-linejoin="round">{ext_l}</g>'
            f'<use href="#{gid}" fill="{key}" stroke="{key}" stroke-width="{2 * kw}" stroke-linejoin="round"/>'
            f'<use href="#{gid}" fill="{fill}"/><g fill="{key}" stroke="{key}">{detail}</g></g></svg>')


def circ(cx, cy, r):
    return f"M{cx - r} {cy} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0 Z"


ICONS = {  # 48 grid: (shapes, detail)
    "Home": ('<path d="M10 23 L24 10 L38 23 V37 Q38 39 36 39 H12 Q10 39 10 37 Z"/>',
             '<rect x="20.5" y="27" width="7" height="12" rx="2.5" stroke="none"/>'),
    "Games": (dpad(24, 24, 15, "inherit").replace('<g fill="inherit">', "").replace("</g>", ""), ""),
    "Multiplayer": ('<rect x="7" y="13" width="17" height="24" rx="7" transform="rotate(-7 15 25)"/>'
                    '<rect x="25" y="11" width="17" height="24" rx="7" transform="rotate(5 33 23)"/>',
                    '<rect x="12" y="22.5" width="7" height="2.6" rx="1.2" stroke="none"/><rect x="14.2" y="20.3" width="2.6" height="7" rx="1.2" stroke="none"/>'
                    '<circle cx="33.3" cy="22" r="3" stroke="none"/>'),
    "Trophy": ('<rect x="6" y="11" width="11" height="12" rx="5.5"/><rect x="31" y="11" width="11" height="12" rx="5.5"/>'
               '<path d="M13 8 H35 V19 A11 11 0 0 1 13 19 Z"/><rect x="21" y="28" width="6" height="7"/><rect x="14" y="33" width="20" height="7" rx="2.5"/>',
               '<path d="M24 12.5 L25.6 16 L29.2 16.3 L26.4 18.6 L27.3 22.2 L24 20.3 L20.7 22.2 L21.6 18.6 L18.8 16.3 L22.4 16 Z" stroke="none"/>'),
    "Star": ('<path d="M24 7 L29 18 L41 19 L32 27 L35 39 L24 33 L13 39 L16 27 L7 19 L19 18 Z"/>', ""),
    "Heart": ('<path d="M24 39 C11 31 7 24 7 18 A8.5 8.5 0 0 1 24 15 A8.5 8.5 0 0 1 41 18 C41 24 37 31 24 39 Z"/>', ""),
    "Search": ('<rect x="28" y="27.5" width="7" height="15" rx="3.5" transform="rotate(-45 31.5 35)"/>'
               f'<path d="{circ(21, 21, 12.5)}"/>',
               '<path d="M14.5 19 A7 7 0 0 1 20 13.8" fill="none" stroke-width="3" stroke-linecap="round"/>'),
    "New": ('<path d="M27 6 L11 27 H22 L19 42 L37 20 H26 Z"/>', ""),
    "Recent": (f'<path d="{circ(24, 24, 16)}"/>',
               '<path d="M24 15 V24 L30 28" fill="none" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'),
    "Offline": ('<path d="M14 36 A7.5 7.5 0 0 1 13 21 A11 11 0 0 1 34 18 A9 9 0 0 1 35 36 Z"/>',
                '<path d="M15 14 L34 39" fill="none" stroke-width="3.4" stroke-linecap="round"/>'),
    "Profile": (f'<path d="{circ(24, 16, 8)}"/><path d="M9 40 Q9 27 24 27 Q39 27 39 40 Z"/>', ""),
    "Play": ('<path d="M16 10 Q16 7 19 8.5 L37 21.5 Q40 24 37 26.5 L19 39.5 Q16 41 16 38 Z"/>', ""),
}


def icon(name, width=64, style="classic", **kw):
    s, d = ICONS[name]
    return sticker_art(s, (4, 4, 40, 40), width=width, detail=d, style=style, **kw)
