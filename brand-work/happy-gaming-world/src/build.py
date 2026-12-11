#!/usr/bin/env python3
"""Generate Happy Gaming World concept marks + lockups as clean SVG (wordmarks outlined from Host Grotesk).

Usage: python3 build.py <fonts-dir> <out-dir>
Fonts dir must contain HG-560.ttf / HG-700.ttf / HG-800.ttf (static instances of Host Grotesk, OFL).
"""
import os
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

INK = "#111111"          # black-first build; colour comes later


def text_path(txt, weight, size, x, y, tracking=0.0):
    """Return (svg path d, advance width) for txt set in Host Grotesk at `size`, baseline at y."""
    f = TTFont(os.path.join(FONTS, f"HG-{weight}.ttf"))
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    upm = f["head"].unitsPerEm
    s = size / upm
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    cx = x
    for ch in txt:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (s, 0, 0, -s, cx, y))
        gs[g].draw(tp)
        cx += hmtx[g][0] * s + tracking * size
    return pen.getCommands(), cx - x - tracking * size


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" role="img">'
            f'<title>{title}</title>{body}</svg>\n')


def write(name, content):
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(content)


# ---------------------------------------------------------------------------------------------------------
# A — "Pip": the controller becomes the character.
#   Body = gamepad silhouette: a 200x112 capsule-ish top (r 56) + two grip circles (r 46) — the classic pad
#   outline, read as a round creature with two little feet. Face plate = white rounded rect.
#   Eyes = the two controls: a d-pad (left) and a button (right). Expressions swap controls, not features.
#   A curled cable rises from the head: its antenna / tail — the signature, never cat ears.
# ---------------------------------------------------------------------------------------------------------
def pip_body(fill):
    return (f'<g fill="{fill}">'
            f'<path d="M84 52 H172 C208 52 236 80 236 116 C236 150 236 176 230 196 C224 218 206 228 190 226 '
            f'C174 224 164 210 156 194 C150 184 142 180 128 180 C114 180 106 184 100 194 C92 210 82 224 66 226 '
            f'C50 228 32 218 26 196 C20 176 20 150 20 116 C20 80 48 52 84 52 Z"/>'
            f'</g>')


def pip_cable(stroke, w=16):
    # rises from the top centre and curls once to the right — a cord with personality
    return (f'<path d="M128 60 C128 38 128 28 140 20 C152 12 168 16 170 30 C172 42 160 48 152 42" '
            f'fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def pip_face(plate, eye, mood="happy"):
    out = f'<rect x="48" y="80" width="160" height="96" rx="48" fill="{plate}"/>'
    # d-pad eye (left): plus with rounded arms, arm 18 wide, span 52
    dpad = (f'<g fill="{eye}"><rect x="68" y="120" width="52" height="18" rx="6"/>'
            f'<rect x="85" y="103" width="18" height="52" rx="6"/></g>')
    btn = f'<circle cx="164" cy="129" r="21" fill="{eye}"/>'

    if mood == "happy":
        out += dpad + btn
    elif mood == "wink":
        out += dpad + (f'<path d="M148 134 Q164 118 180 134" fill="none" stroke="{eye}" stroke-width="10" '
                       f'stroke-linecap="round"/>')
    return out


def pip(fill=INK, plate="#FFFFFF", eye=None, mood="happy"):
    eye = eye or fill
    return pip_cable(fill) + pip_body(fill) + pip_face(plate, eye, mood)


write("a-pip-symbol.svg", svg(256, 256, pip(), "Happy Gaming World — Pip"))


# ---------------------------------------------------------------------------------------------------------
# B — "Player Two": evolution of the current two-pad mark. Two soft squircle pads, tilted -10° / +10°,
#   one carrying the d-pad, one the button: two players side by side. Cleaner, solid, no 3D offset.
# ---------------------------------------------------------------------------------------------------------
def p2(fill=INK, knock="#FFFFFF"):
    left = (f'<g transform="rotate(-10 72 136)"><rect x="16" y="66" width="112" height="140" rx="46" fill="{fill}"/>'
            f'<g fill="{knock}"><rect x="46" y="128" width="52" height="17" rx="6"/>'
            f'<rect x="63.5" y="110.5" width="17" height="52" rx="6"/></g></g>')
    right = (f'<g transform="rotate(10 184 120)"><rect x="128" y="50" width="112" height="140" rx="46" fill="{fill}"/>'
             f'<circle cx="184" cy="120" r="22" fill="{knock}"/></g>')
    return left + right


write("b-player-two-symbol.svg", svg(256, 256, p2(), "Happy Gaming World — Player Two"))


# ---------------------------------------------------------------------------------------------------------
# C — "Happy World": the planet smiles back. A solid circle (the world) with its face cut out:
#   d-pad + button as eyes and a wide smile — a smiley that is also a controller. Emblem / app-icon first.
# ---------------------------------------------------------------------------------------------------------
def world(fill=INK, knock="#FFFFFF"):
    return (f'<circle cx="128" cy="128" r="108" fill="{fill}"/>'
            f'<g fill="{knock}"><rect x="62" y="98" width="46" height="16" rx="6"/>'
            f'<rect x="77" y="83" width="16" height="46" rx="6"/>'
            f'<circle cx="170" cy="106" r="17"/></g>'
            f'<path d="M72 150 C92 192 164 192 184 150" fill="none" stroke="{knock}" stroke-width="18" '
            f'stroke-linecap="round"/>')


write("c-happy-world-symbol.svg", svg(256, 256, world(), "Happy Gaming World — Happy World"))


# ---------------------------------------------------------------------------------------------------------
# Lockups: stacked caps wordmark (HAPPY / GAMING / WORLD) right of the symbol, cap-height grid locked so the
# three lines span the symbol's body height. Host Grotesk 800, tracked -2 %.
# ---------------------------------------------------------------------------------------------------------
def lockup(symbol_svg, name, title, weight=800, color=INK):
    size, lead = 74, 70          # cap height ~ 0.7em → ~52 px per line; leading tight like a poster
    x0, y0 = 276, 98
    body, maxw = "", 0
    for i, word in enumerate(["HAPPY", "GAMING", "WORLD"]):
        d, w = text_path(word, weight, size, x0, y0 + i * lead, tracking=-0.02)
        body += f'<path d="{d}"/>'
        maxw = max(maxw, w)
    W = x0 + maxw + 8
    content = symbol_svg + f'<g fill="{color}">{body}</g>'
    write(name, svg(W, 256, content, title))


lockup(pip(), "a-pip-lockup.svg", "Happy Gaming World — Pip lockup")
lockup(p2(), "b-player-two-lockup.svg", "Happy Gaming World — Player Two lockup")
lockup(world(), "c-happy-world-lockup.svg", "Happy Gaming World — Happy World lockup")
print("done")
