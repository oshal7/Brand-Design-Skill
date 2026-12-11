#!/usr/bin/env python3
"""Happy Gaming World: logo files + brand system board, built ON the existing identity.

The symbol is the existing two-pad mark. logo/source/hgw-symbol-traced.svg is a smoothed trace of the
supplied 303 px PNG; swap in the master vector when available and re-run. The wordmark is the existing
setting: Host Grotesk 700, sentence case, two lines, matched to the original by overlay.

Usage: python3 src/system.py <fonts-dir with HG-700.ttf>   (run from the project folder)
"""
import base64
import os
import re
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, "logo")
SYS = os.path.join(ROOT, "system")
os.makedirs(SYS, exist_ok=True)

# ---- brand colours (first two are the existing logo colours, sampled from the original) ----------------
VIOLET = "#3E00DF"    # Happy Violet: logo line + wordmark (existing)
LAV = "#F1ECFF"       # Lavender: logo fill (existing)
DEEP = "#22007F"      # Deep Violet
LIME = "#C6F432"      # Volt Lime: new accent
LILAC = "#B7A3FF"
MINT = "#BDF4E6"
NIGHT = "#0E0A24"
WHITE = "#FFFFFF"

# ---- symbol layers from the trace ----------------------------------------------------------------------
raw = open(os.path.join(LOGO, "source", "hgw-symbol-traced.svg")).read()
groups = re.findall(r"(<g transform.*?</g>)", raw, re.S)
FILL_G, LINE_G = groups[0], groups[1]
SYM_VB = (300, 216, 1181, 1020)          # 12x units


def symbol(line=VIOLET, fill=LAV):
    f = re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{fill}"', FILL_G, count=1)
    l_ = re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{line}"', LINE_G, count=1)
    return (f if fill != "none" else "") + l_


def symbol_svg(line=VIOLET, fill=LAV, size=None, title="Happy Gaming World symbol"):
    wh = f' width="{size}" height="{size * SYM_VB[3] / SYM_VB[2]:.0f}"' if size else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, SYM_VB))}"{wh}>'
            f'<title>{title}</title>{symbol(line, fill)}</svg>')


# ---- wordmark: Host Grotesk 700, measured from the original (source px: x 139, baseline 55, size 20, lead 21)
def text_path(txt, size, x, y, track, weight=700):
    f = TTFont(os.path.join(FONTS, f"HG-{weight}.ttf"))
    gs, cm, s = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    cx = x
    for ch in txt:
        g = cm[ord(ch)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += f["hmtx"][g][0] * s + track * size
    return pen.getCommands(), cx - x - track * size


_, w0 = text_path("Gaming World", 20, 0, 0, 0)
TRACK = (125 - w0) / (11 * 20)            # fit line 2 to the original's measured width (125 px)
WM1, _ = text_path("Happy", 20, 139, 55, TRACK)
WM2, _ = text_path("Gaming World", 20, 139, 76, TRACK)


def horizontal_svg(line=VIOLET, fill=LAV, word=None, title="Happy Gaming World logo"):
    word = word or line
    # source-px space: symbol spans x 25..123, y 18..103; wordmark x 139..264
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="21 14 247 93"><title>{title}</title>'
            f'<g transform="scale(0.083333)">{symbol(line, fill)}</g>'
            f'<g fill="{word}"><path d="{WM1}"/><path d="{WM2}"/></g></svg>')


def stacked_svg(line=VIOLET, fill=LAV, word=None):
    word = word or line
    # symbol centred above, wordmark centred below (each line centred)
    d1, w1 = text_path("Happy", 20, 0, 0, TRACK)
    d2, w2 = text_path("Gaming World", 20, 0, 0, TRACK)
    sx = (125 - 98) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 137 160"><title>Happy Gaming World stacked</title>'
            f'<g transform="translate({sx - 25:.2f} {-18}) scale(0.083333)">{symbol(line, fill)}</g>'
            f'<g fill="{word}"><g transform="translate({(125 - w1) / 2:.2f} 118)"><path d="{d1}"/></g>'
            f'<g transform="translate({(125 - w2) / 2:.2f} 139)"><path d="{d2}"/></g></g></svg>')


VARIANTS = {
    "primary": dict(line=VIOLET, fill=LAV),            # the existing logo, unchanged
    "on-lime": dict(line=VIOLET, fill=LAV),
    "reversed": dict(line=WHITE, fill=VIOLET),         # on Happy Violet / Hyperspace
    "on-night": dict(line=LIME, fill=NIGHT, ),         # dark UI: lime line, wordmark white
    "mono-violet": dict(line=VIOLET, fill="none"),
    "mono-black": dict(line="#000000", fill="none"),
    "mono-white": dict(line=WHITE, fill="none"),
}
for name, v in VARIANTS.items():
    word = WHITE if name == "on-night" else None
    open(os.path.join(LOGO, f"hgw-horizontal-{name}.svg"), "w").write(horizontal_svg(word=word, **v) + "\n")
    open(os.path.join(LOGO, f"hgw-symbol-{name}.svg"), "w").write(symbol_svg(**v) + "\n")
open(os.path.join(LOGO, "hgw-stacked-primary.svg"), "w").write(stacked_svg() + "\n")


# ---- brand system board ----------------------------------------------------------------------------------
FONT = base64.b64encode(open(os.path.join(ROOT, "src", "HostGrotesk.woff2"), "rb").read()).decode()


def inline(svg, w=None, style=""):
    svg = svg.replace("<svg ", f'<svg style="{style}" ' + (f'width="{w}" ' if w else ""), 1)
    return re.sub(r"<title>.*?</title>", "", svg)


def dpad(c, s=40):
    """The logo's d-pad (four soft petals), as a standalone glyph."""
    petals = "".join(f'<rect x="-6" y="-20" width="12" height="15" rx="5" transform="rotate({a})"/>'
                     for a in (0, 90, 180, 270))
    return f'<svg viewBox="-22 -22 44 44" width="{s}" height="{s}"><g fill="{c}">{petals}</g></svg>'


def buttons(c, hole, s=40):
    """The logo's button cluster: a disc with four round keys."""
    keys = "".join(f'<circle cx="{x}" cy="{y}" r="4.6" fill="{hole}"/>' for x, y in ((0, -9), (9, 0), (0, 9), (-9, 0)))
    return f'<svg viewBox="-22 -22 44 44" width="{s}" height="{s}"><circle r="20" fill="{c}"/>{keys}</svg>'


G = {
    "Hyperspace": f"radial-gradient(120% 120% at 18% 8%, #7A4BFF 0%, {VIOLET} 48%, {DEEP} 100%)",
    "Volt Glow": f"radial-gradient(110% 90% at 50% 0%, #EEFF8A 0%, {LIME} 55%, #9ED51A 100%)",
    "Level Up": f"linear-gradient(135deg, {VIOLET} 0%, #8A2BFF 55%, #E05BFF 100%)",
    "Night Arcade": f"radial-gradient(90% 70% at 50% 0%, #2A1670 0%, {NIGHT} 70%)",
}
GDESC = {
    "Hyperspace": "Hero backgrounds, app icon tile, splash. Built around the logo violet.",
    "Volt Glow": "Campaign posters, store screenshots, promos.",
    "Level Up": "Accent only: progress, rewards, XP, badges.",
    "Night Arcade": "Dark UI canvas behind game artwork.",
}
PALETTE = [
    ("Happy Violet", VIOLET, "Existing logo colour. Primary.", WHITE, "Existing"),
    ("Lavender", LAV, "Existing logo fill. Light surfaces.", VIOLET, "Existing"),
    ("Volt Lime", LIME, "New energy accent. Surfaces + CTAs.", DEEP, "New"),
    ("Deep Violet", DEEP, "Extrusion shadows, depth, ink.", WHITE, "New"),
    ("Lilac", LILAC, "Tags, illustration tints.", DEEP, "New"),
    ("Mint", MINT, "Calm secondary surface.", DEEP, "New"),
    ("Night", NIGHT, "Dark mode base.", WHITE, "New"),
]

sw = "".join(f'<div class="sw" style="background:{h};color:{t}"><em>{tag}</em><b>{n}</b><span>{h}</span><i>{d}</i></div>'
             for n, h, d, t, tag in PALETTE)
gr = "".join(f'<div class="gr"><div class="gchip" style="background:{g}"></div><b>{n}</b><i>{GDESC[n]}</i></div>'
             for n, g in G.items())


def big_symbol(v, w, style=""):
    return inline(symbol_svg(**v), w, style)


def tile(bg, logo, label, dark=False):
    return (f'<div class="lt" style="background:{bg}">{logo}<span style="color:{"#fff" if dark else DEEP}">{label}</span></div>')


tiles = "".join([
    tile(LAV, inline(horizontal_svg(), 300), "Primary · on Lavender / white (unchanged)"),
    tile(G["Volt Glow"], inline(horizontal_svg(), 300), "On Volt Lime"),
    tile(G["Hyperspace"], inline(horizontal_svg(**VARIANTS["reversed"], word=WHITE), 300), "Reversed · on Hyperspace", True),
    tile(G["Night Arcade"], inline(horizontal_svg(**VARIANTS["on-night"], word=WHITE), 300), "Dark UI · lime line", True),
])

# posters: the pads cropped huge, like a character peeking in; extruded headline type
posters = [
    (G["Volt Glow"], VIOLET, "PRESS START<br>ON A GOOD<br>MOOD.", VARIANTS["primary"], "lavender"),
    (G["Hyperspace"], WHITE, "NO INSTALL.<br><span style='color:" + LIME + "'>JUST PLAY.</span>", dict(line=WHITE, fill=VIOLET), "violet"),
    (G["Night Arcade"], LIME, "ONE MORE<br>LEVEL.<br>PROMISE.", dict(line=LIME, fill="#1B1240"), "night"),
]
pst = ""
for bg, fg, txt, v, key in posters:
    lockup = horizontal_svg(line=fg if fg != WHITE else WHITE, fill=v["fill"] if key != "lavender" else LAV,
                            word=fg)
    pst += (f'<div class="poster" style="background:{bg}"><h3 style="color:{fg}">{txt}</h3>'
            f'{big_symbol(v, 400, "position:absolute;right:-90px;bottom:-60px;transform:rotate(-8deg)")}'
            f'<div class="plogo">{inline(lockup, 150)}</div></div>')

# UI: extrusion device on buttons + game tiles
ext = f"box-shadow:6px 6px 0 {DEEP}"
games = ["Puzzle Pop", "Turbo Kart", "Block Builder", "Party Duel", "Word Wiz", "Sky Glide"]
gcols = [G["Level Up"], G["Volt Glow"], "linear-gradient(160deg,#BDF4E6,#7FD9C4)", G["Hyperspace"],
         "linear-gradient(160deg,#B7A3FF,#7A4BFF)", "linear-gradient(160deg,#FFD36E,#FF8A3D)"]
gt = "".join(f'<div class="game"><div class="gart" style="background:{c}">{icon}</div><b>{n}</b></div>'
             for n, c, icon in zip(games, gcols, [dpad("#fff",64), buttons("#fff","#8A2BFF",64), dpad(DEEP,64), buttons(LIME,DEEP,64), dpad("#fff",64), buttons("#fff","#FF8A3D",64)]))

html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Happy Gaming World — brand system v1</title>
<style>
@font-face{{font-family:HG;src:url(data:font/woff2;base64,{FONT}) format('woff2');font-weight:300 800}}
*{{box-sizing:border-box;margin:0}}
body{{font-family:HG,sans-serif;background:{LAV};color:{NIGHT};width:1600px;padding:64px}}
h1{{font-weight:800;font-size:64px;letter-spacing:-.03em;line-height:.95}}
h2{{font-weight:700;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:{VIOLET};margin:60px 0 18px}}
.lead{{font-weight:450;font-size:20px;color:#4a4566;max-width:980px;margin-top:16px;line-height:1.45}}
.hero{{display:grid;grid-template-columns:1.2fr 1fr;gap:24px;margin-top:40px}}
.card{{border-radius:36px;padding:44px;position:relative;overflow:hidden;height:440px}}
.lts{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.lt{{border-radius:28px;height:220px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:20px}}
.lt span{{font-size:13px;font-weight:560;opacity:.85}}
.row{{display:grid;grid-template-columns:repeat(7,1fr);gap:12px}}
.sw{{border-radius:24px;padding:18px;height:210px;display:flex;flex-direction:column;gap:4px;border:1px solid #0001}}
.sw em{{font-style:normal;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.7}}
.sw b{{font-size:18px;font-weight:700}} .sw span{{font-size:14px;opacity:.85}}
.sw i{{font-style:normal;font-size:13px;margin-top:auto;opacity:.85;line-height:1.3}}
.grs{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.gchip{{height:170px;border-radius:28px;margin-bottom:12px}}
.gr b{{font-size:18px;font-weight:700;display:block}} .gr i{{font-style:normal;font-size:14px;color:#4a4566}}
.devs{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}
.dev{{background:#fff;border-radius:28px;padding:28px;min-height:380px;position:relative;overflow:hidden}}
.dev b{{font-size:20px;font-weight:700;display:block}} .dev p{{font-size:15px;color:#4a4566;line-height:1.45;margin-top:6px;max-width:400px}}
.posters{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}}
.poster{{height:640px;border-radius:32px;padding:40px;position:relative;overflow:hidden}}
.poster h3{{font-weight:800;font-size:68px;line-height:.9;letter-spacing:-.035em;position:relative;z-index:2}}
.plogo{{position:absolute;left:40px;top:300px;z-index:3}}
.ui{{background:{G["Night Arcade"]};border-radius:36px;padding:40px;color:#fff}}
.nav{{display:flex;align-items:center;gap:28px;font-weight:560;font-size:16px}}
.nav .sp{{flex:1}}
.btn{{font-weight:700;font-size:17px;padding:15px 26px;border-radius:999px;display:inline-block}}
.games{{display:grid;grid-template-columns:repeat(6,1fr);gap:18px;margin-top:30px}}
.game b{{display:block;font-weight:560;font-size:15px;margin-top:12px}}
.gart{{display:flex;align-items:center;justify-content:center;height:150px;border-radius:26px;box-shadow:6px 6px 0 #000a;border:2px solid #fff2}}
.chip{{font-weight:600;font-size:14px;padding:8px 14px;border-radius:999px;background:#2A1670;color:{LILAC}}}
.type{{display:grid;grid-template-columns:1.3fr 1fr;gap:24px}}
.spec{{background:#fff;border-radius:32px;padding:36px}}
.d1{{font-weight:800;font-size:92px;letter-spacing:-.04em;line-height:.88;color:{VIOLET};text-shadow:5px 5px 0 {LIME}}}
.d2{{font-weight:560;font-size:30px;letter-spacing:-.01em;margin-top:22px}}
.d3{{font-weight:430;font-size:18px;line-height:1.5;color:#4a4566;margin-top:10px}}
.tl{{font-size:15px;line-height:2;color:#4a4566}} .tl b{{color:{NIGHT}}}
.rules{{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}}
.rule{{background:#fff;border-radius:24px;padding:22px;font-size:15px;line-height:1.45;color:#4a4566}}
.rule b{{display:block;color:{NIGHT};font-size:17px;margin-bottom:6px}}
</style></head><body>
<h1>Happy Gaming World<br><span style="color:{VIOLET}">Brand system · v1</span></h1>
<p class="lead">The logo stays exactly as it is. Everything here grows out of it: its violet and lavender become the
core palette, its 3D extrusion becomes the signature graphic device, and its two pads become supergraphics and icons.
On top of that we add Volt Lime for energy and a strict set of gradients. Everything is set in Host Grotesk.</p>

<div class="hero">
  <div class="card" style="background:#fff;display:flex;align-items:center;justify-content:center">
    {inline(horizontal_svg(), 640)}
    <p style="position:absolute;left:44px;bottom:36px;color:#4a4566;font-size:15px">The existing logo, unchanged · primary</p>
  </div>
  <div class="card" style="background:{G["Volt Glow"]}">
    {big_symbol(VARIANTS["primary"], 470, "position:absolute;right:-70px;bottom:-150px;transform:rotate(-8deg)")}
    <p style="position:absolute;left:44px;top:40px;color:{VIOLET};font-weight:800;font-size:48px;line-height:.92;letter-spacing:-.03em">Your next<br>favourite game<br>is one tap away.</p>
  </div>
</div>

<h2>Logo on brand surfaces: same mark, four contexts</h2><div class="lts">{tiles}</div>

<h2>Colour: two inherited, five added</h2><div class="row">{sw}</div>
<h2>Gradients: four named ones, never improvised</h2><div class="grs">{gr}</div>

<h2>Graphic devices, all taken from the logo</h2>
<div class="devs">
 <div class="dev"><b>1 · The Extrusion</b><p>The logo's solid 3D offset becomes the house shadow: a hard Deep Violet offset (no blur)
 on buttons, cards, game tiles and display type. It is instantly recognisable and costs nothing to produce.</p>
 <div style="display:flex;gap:18px;margin-top:34px;align-items:center">
  <span class="btn" style="background:{VIOLET};color:#fff;{ext}">Start playing</span>
  <span class="btn" style="background:{LIME};color:{DEEP};{ext}">Surprise me</span></div>
 <div style="margin-top:30px;font-weight:800;font-size:54px;letter-spacing:-.03em;color:{VIOLET};text-shadow:5px 5px 0 {LIME}">LEVEL 7</div></div>
 <div class="dev" style="background:{VIOLET};color:#fff"><b>2 · The Pads, supersized</b><p style="color:#fffc">The two-pad symbol, cropped huge and tilted, peeks in from an edge. It gives every layout character and mascot-like energy without adding a new mascot. Max one crop per layout.</p>
 {big_symbol(dict(line=WHITE, fill=VIOLET), 300, "position:absolute;right:-50px;bottom:-70px;transform:rotate(-8deg)")}</div>
 <div class="dev"><b>3 · Controls as icons</b><p>The d-pad and the button cluster from inside the logo work as bullets, loaders, rating marks
 and pattern units.</p>
 <div style="display:flex;gap:14px;margin-top:30px;flex-wrap:wrap">{dpad(VIOLET,56)}{buttons(VIOLET,LAV,56)}{dpad(LIME,56)}{buttons(LIME,DEEP,56)}{dpad(DEEP,56)}{buttons(DEEP,"#fff",56)}</div>
 <div style="display:grid;grid-template-columns:repeat(10,1fr);gap:8px;margin-top:22px;opacity:.9">{"".join(dpad(LILAC,30) if i%2==0 else buttons(LILAC,"#fff",30) for i in range(20))}</div></div>
</div>

<h2>Campaign</h2><div class="posters">{pst}</div>

<h2>Product UI: dark mode</h2>
<div class="ui">
  <div class="nav">{inline(horizontal_svg(**VARIANTS["on-night"], word=WHITE), 170)}<span>Games</span><span>New</span><span>Multiplayer</span><span>Offline</span><span class="sp"></span>
  <span class="chip">Puzzle</span><span class="chip">Racing</span><span class="chip">2 Player</span>
  <span class="btn" style="background:{LIME};color:{DEEP};box-shadow:5px 5px 0 {VIOLET}">Sign in</span></div>
  <div style="font-weight:800;font-size:56px;letter-spacing:-.03em;margin-top:40px;line-height:.95">Trending today <span style="color:{LIME}">→</span></div>
  <div class="games">{gt}</div>
</div>

<h2>Typography: Host Grotesk only</h2>
<div class="type"><div class="spec">
  <div class="d1">PLAY<br>SOMETHING<br>NEW TODAY.</div>
  <div class="d2">3,000+ free games. No downloads, no waiting.</div>
  <div class="d3">Jump straight into puzzles, racers and party games on any device. Your progress follows you.</div>
</div><div class="spec tl">
  <b>Wordmark</b>: 700 · sentence case · two lines (existing; never retype it, use the files)<br>
  <b>Display</b>: 800 · caps · −3.5% tracking · 0.9 leading · optional Extrusion<br>
  <b>Headline</b>: 700 · sentence case · −2%<br>
  <b>Title / UI</b>: 560 · sentence case · −1%<br>
  <b>Body</b>: 430 · 1.5 leading<br>
  <b>Label</b>: 600 · caps · +14% tracking<br>
</div></div>

<h2>Rules that keep it senior, not childish</h2>
<div class="rules">
 <div class="rule"><b>The logo is fixed</b>Never redraw, recolour outside the approved variants, add gradients to it, or re-extrude it.</div>
 <div class="rule"><b>Two colours lead</b>Every layout is violet + lime, or violet + lavender/white. Lilac, mint and Level Up only support.</div>
 <div class="rule"><b>One loud thing</b>Either a giant headline or a giant pad crop. Never both fighting. Generous margins, strict grid.</div>
 <div class="rule"><b>Hard shadows only</b>The Extrusion is a solid offset in Deep Violet. No soft drop shadows, glows or bevels.</div>
 <div class="rule"><b>Contrast first</b>White on violet 9.2:1 · violet on lime 7.2:1 · lime text only on Night or Deep Violet.</div>
</div>
</body></html>"""
open(os.path.join(SYS, "brand-system.html"), "w").write(html)
print("ok", f"track={TRACK:.4f}")
