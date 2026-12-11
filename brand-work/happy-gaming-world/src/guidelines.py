#!/usr/bin/env python3
"""Colour guideline + gradient guideline pages (HTML) from palette.py tokens.

Run from src/:  python3 guidelines.py   -> ../guidelines/colour.html, ../guidelines/gradients.html
"""
import base64
import os
import re

from colorlib import contrast, hex2oklch, hex2rgb
from palette import CORE, FUNCTIONAL, GRADIENTS, INK, VIOLET, VOLT

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "guidelines")
os.makedirs(OUT, exist_ok=True)
FONT = base64.b64encode(open(os.path.join(HERE, "HostGrotesk.woff2"), "rb").read()).decode()
W = "#FFFFFF"


def logo(name, w, style=""):
    s = open(os.path.join(ROOT, "logo", name)).read()
    s = re.sub(r"<title>.*?</title>", "", s)
    return s.replace("<svg ", f'<svg width="{w}" style="{style}" ', 1)


def on(h):
    """Best text colour for a swatch."""
    return W if contrast(W, h) >= contrast(INK[950], h) else INK[950]


def grade(r):
    return "AAA" if r >= 7 else "AA" if r >= 4.5 else "AA Large" if r >= 3 else "Fail"


def rgb(h):
    return ", ".join(str(round(c * 255)) for c in hex2rgb(h))


def oklch(h):
    L, C, H = hex2oklch(h)
    return f"{L * 100:.0f}% {C:.3f} {H:.0f}"


CSS = f"""
@font-face{{font-family:HG;src:url(data:font/woff2;base64,{FONT}) format('woff2');font-weight:300 800}}
*{{box-sizing:border-box;margin:0}}
body{{font-family:HG,sans-serif;background:{INK[50]};color:{INK[950]};width:1600px;padding:72px 72px 96px}}
.top{{display:flex;justify-content:space-between;align-items:flex-start}}
.kicker{{font-weight:700;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:{VIOLET[700]}}}
h1{{font-weight:800;font-size:76px;letter-spacing:-.035em;line-height:.92;margin-top:14px}}
.lead{{font-weight:430;font-size:21px;color:{INK[600]};max-width:900px;margin-top:22px;line-height:1.45}}
h2{{font-weight:700;font-size:34px;letter-spacing:-.02em;margin:80px 0 8px;display:flex;gap:16px;align-items:baseline}}
h2 small{{font-weight:600;font-size:14px;letter-spacing:.14em;color:{VIOLET[700]};}}
.sub{{font-size:17px;color:{INK[600]};max-width:980px;line-height:1.5;margin-bottom:26px}}
.grid{{display:grid;gap:16px}}
.card{{background:#fff;border-radius:28px;padding:28px;border:1px solid {INK[200]}}}
.mono{{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}}
.tag{{display:inline-block;font-weight:700;font-size:11px;letter-spacing:.08em;padding:4px 8px;border-radius:6px}}
.x,.ok{{position:absolute;top:14px;right:14px;width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px;color:#fff}}
.x{{background:{FUNCTIONAL['error']}}} .ok{{background:{FUNCTIONAL['success']}}}
.cap{{font-size:14.5px;color:{INK[600]};line-height:1.45;margin-top:12px}} .cap b{{color:{INK[950]}}}
table{{border-collapse:collapse;width:100%;font-size:15px}}
th,td{{padding:14px 12px;text-align:left;border-bottom:1px solid {INK[200]}}}
th{{font-weight:600;color:{INK[600]};font-size:13px;letter-spacing:.06em;text-transform:uppercase}}
"""


def page(title, kicker, body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>'
            f'<div class="top"><div><div class="kicker">{kicker}</div>{body[0]}</div>'
            f'{logo("hgw-horizontal-primary.svg", 230)}</div>{body[1]}</body></html>')


# ============================================== COLOUR ======================================================
ROLE = {
    "Happy Violet": "Logo line · primary brand colour · CTAs · headlines",
    "Lavender": "Logo fill · light brand surface · tints",
    "Volt": "The one accent: energy, highlights, campaign surfaces",
    "Deep Violet": "Extrusion shadow · depth · dark brand surface",
    "Night": "Dark-mode canvas · body text on light",
    "Paper": "Light-mode canvas",
}
core = "".join(
    f'<div style="border-radius:28px;overflow:hidden;border:1px solid {INK[200]};background:#fff">'
    f'<div style="background:{h};height:230px;padding:22px;color:{on(h)};display:flex;flex-direction:column;justify-content:space-between">'
    f'<span class="tag" style="background:{on(h)}22;color:{on(h)};align-self:flex-start">{t.upper()}</span>'
    f'<div style="font-weight:800;font-size:30px;letter-spacing:-.02em">{n}</div></div>'
    f'<div style="padding:18px 20px 22px;font-size:14px;line-height:1.7;color:{INK[700]}">'
    f'<b style="color:{INK[950]};font-size:16px">{h}</b><br><span class="mono">RGB {rgb(h)}<br>OKLCH {oklch(h)}</span>'
    f'<div style="margin-top:10px;line-height:1.4">{ROLE[n]}</div></div></div>'
    for n, (t, h) in CORE.items())


def ramp_row(name, ramp, anchors=None):
    anchors = anchors or {}
    cells = ""
    for s, h in ramp.items():
        cw, ci = contrast(W, h), contrast(INK[950], h)
        badge = f"W {cw:.1f}" if cw >= ci else f"Ink {ci:.1f}"
        a = anchors.get(s, "")
        cells += (f'<div><div style="background:{h};height:118px;border-radius:16px;padding:12px;color:{on(h)};'
                  f'display:flex;flex-direction:column;justify-content:space-between;{"outline:3px solid " + VOLT[300] + ";outline-offset:3px;" if a else ""}">'
                  f'<b style="font-size:17px">{s}</b><span class="mono" style="opacity:.9">{badge}</span></div>'
                  f'<div class="mono" style="margin-top:8px;color:{INK[700]}">{h}</div>'
                  f'<div style="font-size:12px;font-weight:700;color:{VIOLET[700]};height:16px">{a}</div></div>')
    return (f'<div style="display:grid;grid-template-columns:110px repeat(11,1fr);gap:10px;align-items:start;margin-bottom:18px">'
            f'<div style="font-weight:700;font-size:20px;padding-top:44px">{name}</div>{cells}</div>')


ramps = (ramp_row("Violet", VIOLET, {100: "LOGO FILL", 700: "LOGO LINE", 900: "DEEP"})
         + ramp_row("Volt", VOLT, {300: "VOLT"}) + ramp_row("Ink", INK, {50: "PAPER", 950: "NIGHT"}))

# anchor diagram: the ramp drawn between the logo's two colours
anchor = (f'<div class="card" style="display:grid;grid-template-columns:260px 1fr;gap:36px;align-items:center">'
          f'<div>{logo("hgw-symbol-primary.svg", 230)}</div><div>'
          f'<div style="display:flex;height:84px;border-radius:20px;overflow:hidden">'
          + "".join(f'<div style="flex:1;background:{h}"></div>' for h in VIOLET.values()) +
          f'</div><div style="display:grid;grid-template-columns:repeat(11,1fr);margin-top:10px;font-size:13px;color:{INK[600]}">'
          + "".join(f'<div style="text-align:center;{"font-weight:800;color:" + VIOLET[700] if s in (100, 700) else ""}">{s}</div>' for s in VIOLET) +
          f'</div><p class="cap" style="font-size:16px"><b>The palette comes from the logo.</b> Its two colours are fixed steps of the '
          f'Violet ramp: lavender fill = <b>100</b>, violet line = <b>700</b>. Every other step is interpolated between them in OKLCH. '
          f'Tints ease toward the lavender\'s hue and shades hold the logo\'s, so no step can drift pinker or bluer than the mark.</p></div></div>')


def bar(title, parts):
    segs = "".join(f'<div style="flex:{p};background:{h};color:{on(h)};display:flex;align-items:flex-end;padding:12px;font-weight:700;font-size:14px;'
                   f'border-right:1px solid #0001">{n} {p}%</div>' for n, h, p in parts)
    return f'<div><div style="font-weight:700;font-size:18px;margin-bottom:10px">{title}</div><div style="display:flex;height:110px;border-radius:18px;overflow:hidden;border:1px solid {INK[200]}">{segs}</div></div>'


prop = (f'<div class="grid" style="grid-template-columns:1fr 1fr;gap:28px">'
        + bar("Product UI (light)", [("Paper", INK[50], 55), ("Lavender", VIOLET[100], 15), ("Violet", VIOLET[700], 18), ("Night", INK[950], 7), ("Volt", VOLT[300], 5)])
        + bar("Campaign / marketing", [("Volt", VOLT[300], 45), ("Violet", VIOLET[700], 35), ("Deep", VIOLET[900], 10), ("White", W, 10)])
        + "</div>")

PAIRS = [(VIOLET[700], W, "Happy Violet on white"), (W, VIOLET[700], "White on Happy Violet"),
         (VIOLET[700], VOLT[300], "Violet on Volt"), (VOLT[300], VIOLET[700], "Volt on Violet"),
         (VIOLET[900], VOLT[300], "Deep Violet on Volt"), (VOLT[300], INK[950], "Volt on Night"),
         (VIOLET[700], VIOLET[100], "Violet on Lavender"), (INK[950], INK[50], "Night on Paper"),
         (W, VIOLET[500], "White on Violet 500"), (VOLT[300], W, "Volt on white")]
pairs = "".join(
    f'<div style="position:relative;background:{bg};border-radius:22px;padding:22px;height:170px;border:1px solid {INK[200]};display:flex;flex-direction:column;justify-content:space-between">'
    f'<div class="{"ok" if contrast(fg, bg) >= 3 else "x"}">{"✓" if contrast(fg, bg) >= 3 else "✕"}</div>'
    f'<div style="color:{fg};font-weight:800;font-size:40px;letter-spacing:-.02em">Play</div>'
    f'<div style="color:{fg};font-size:13px;font-weight:600">{lab}<br>{contrast(fg, bg):.1f}:1 · {grade(contrast(fg, bg))}</div></div>'
    for fg, bg, lab in PAIRS)

func = "".join(
    f'<div style="border-radius:20px;overflow:hidden;border:1px solid {INK[200]}"><div style="background:{FUNCTIONAL[k + "-bg"]};padding:18px;color:{FUNCTIONAL[k]};font-weight:700;font-size:18px">'
    f'<span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:{FUNCTIONAL[k]};margin-right:8px"></span>{k.title()}</div>'
    f'<div style="background:#fff;padding:12px 18px" class="mono">{FUNCTIONAL[k]} / {FUNCTIONAL[k + "-bg"]}</div></div>'
    for k in ("success", "warning", "error", "info"))

donts_c = [
    (f'<div style="background:{W};height:100%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:44px;color:{VOLT[300]}">Play now</div>',
     "No Volt text on white or light surfaces", "1.2:1. Volt is a surface or a highlight, never text on light."),
    (f'<div style="background:linear-gradient(90deg,#8A2BFF,#E05BFF);height:100%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:40px;color:#fff">Pink drift</div>',
     "No off-ramp purples", "Magenta or pink purples fight the logo's blue-violet. Pick a Violet step instead."),
    (f'<div style="display:flex;height:100%"><div style="flex:1;background:{VIOLET[700]}"></div><div style="flex:1;background:{VOLT[300]}"></div><div style="flex:1;background:#FF8A3D"></div><div style="flex:1;background:#BDF4E6"></div></div>',
     "No extra brand hues", "Orange, mint and the like belong to game artwork only, never to brand surfaces."),
    (f'<div style="background:{VIOLET[500]};height:100%;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:18px;color:{VOLT[300]};padding:20px;text-align:center">Small body text in Volt on mid-violet is hard to read</div>',
     "No Volt body text on Violet 400–500", "Small text needs 4.5:1. Use white, or move to Violet 700+."),
]
dc = "".join(f'<div><div style="position:relative;height:190px;border-radius:22px;overflow:hidden;border:1px solid {INK[200]}">{v}<div class="x">✕</div></div>'
             f'<div class="cap"><b>{t}</b><br>{d}</div></div>' for v, t, d in donts_c)

colour_body = (
    f'<h1>Colour</h1><p class="lead">Two colours from the logo, one accent and a set of violet-tinted neutrals, organised as '
    f'tonal scales so every screen, poster and gradient pulls from the same 33 values. Nothing is picked by eye.</p>',
    f'<h2><small>01</small>Built from the logo</h2>{anchor}'
    f'<h2><small>02</small>Core colours</h2><p class="sub">Six named colours carry the brand. Each one is a fixed step on a scale, so designers and developers use the same value.</p>'
    f'<div class="grid" style="grid-template-columns:repeat(6,1fr)">{core}</div>'
    f'<h2><small>03</small>Tonal scales</h2><p class="sub">Each step lists its best text colour and contrast ratio (W = white, Ink = Night). '
    f'Outlined steps are the named core colours.</p><div class="card">{ramps}</div>'
    f'<h2><small>04</small>Proportion</h2><p class="sub">Violet is the brand. Volt is the spark. In product UI, Volt stays under about 5% of the '
    f'screen so it keeps its punch. Campaigns flip the ratio and use Volt as the surface.</p>{prop}'
    f'<h2><small>05</small>Approved text pairings</h2><p class="sub">WCAG 2.1: 4.5:1 for body text, 3:1 for large text (24 px+, or 19 px bold).</p>'
    f'<div class="grid" style="grid-template-columns:repeat(5,1fr)">{pairs}</div>'
    f'<h2><small>06</small>Functional colours</h2><p class="sub">For UI states only: success, warning, error and info. They never appear on brand or marketing surfaces.</p>'
    f'<div class="grid" style="grid-template-columns:repeat(4,1fr)">{func}</div>'
    f'<h2><small>07</small>Don\'ts</h2><div class="grid" style="grid-template-columns:repeat(4,1fr)">{dc}</div>')
open(os.path.join(OUT, "colour.html"), "w").write(page("Happy Gaming World · Colour", "Brand guidelines · Colour · v2", colour_body))

# ============================================== GRADIENTS ===================================================
G = {g["name"]: g for g in GRADIENTS}


def gcss(n):
    return G[n]["css"]


principles = [
    ("One scale, neighbouring steps",
     "A gradient uses 2–3 steps from a single scale, no more than four steps apart. It reads as light falling on one colour, not as two colours.",
     f'<div style="height:100%;background:{gcss("Hyperspace")}"></div>'),
    ("Light from the top-left",
     "Every gradient's light point sits top-left, or straight above. The logo's extrusion falls bottom-right, so the light and the depth always agree.",
     f'<div style="height:100%;background:{gcss("Hyperspace")};display:flex;align-items:center;justify-content:center">'
     f'<div style="position:absolute;left:18px;top:14px;color:#fff;font-weight:700;font-size:13px">☀ light</div>'
     f'{logo("hgw-symbol-reversed.svg", 130)}<div style="position:absolute;right:18px;bottom:14px;color:#fff;font-weight:700;font-size:13px">depth ↘</div></div>'),
    ("Never blend Violet into Volt",
     "Opposite hues meet in grey mud. Violet and Volt sit side by side as flat colours, or one sits on top of the other, but they never blend.",
     f'<div style="height:50%;background:linear-gradient(90deg,{VIOLET[700]},{VOLT[300]})"></div>'
     f'<div style="height:50%;display:flex"><div style="flex:1;background:{VIOLET[700]}"></div><div style="flex:1;background:{VOLT[300]}"></div></div>'),
    ("Contrast at the worst stop",
     "Text must pass against the lightest (or darkest) stop it could sit on, not against the average. Each gradient below lists its minimum contrast.",
     f'<div style="height:100%;background:{gcss("Hyperspace")};display:flex;align-items:flex-start;padding:22px">'
     f'<div style="color:#fff;font-weight:800;font-size:30px;line-height:1">Play<br><span style="font-size:13px;font-weight:600">4.7:1 at Violet 500</span></div></div>'),
    ("One gradient per view, flat logo",
     "Each screen or layout gets one gradient surface. Logos, icons, small type and buttons stay flat: gradients are atmosphere, not decoration.",
     f'<div style="height:100%;background:{gcss("Violet Glide")};display:flex;align-items:center;justify-content:center;gap:14px">'
     f'{logo("hgw-symbol-reversed.svg", 90)}<span style="background:{VOLT[300]};color:{VIOLET[900]};font-weight:700;padding:10px 18px;border-radius:99px;box-shadow:4px 4px 0 {VIOLET[900]}">Play</span></div>'),
]
pr = "".join(f'<div class="card" style="padding:0;overflow:hidden"><div style="height:200px;position:relative">{v}</div>'
             f'<div style="padding:20px 22px 24px"><div style="font-weight:700;font-size:13px;color:{VIOLET[700]}">0{i + 1}</div>'
             f'<div style="font-weight:700;font-size:19px;margin-top:4px">{t}</div><div class="cap" style="margin-top:6px">{d}</div></div></div>'
             for i, (t, d, v) in enumerate(principles))


def stop_chips(g):
    return "".join(f'<div style="display:flex;align-items:center;gap:8px;font-size:13px;margin-top:6px">'
                   f'<span style="width:22px;height:22px;border-radius:6px;background:{h};border:1px solid #0002"></span>'
                   f'<b>{t}</b><span class="mono" style="color:{INK[600]}">{h} · {p}%</span></div>' for t, h, p in g["stops"])


lib = ""
for g in GRADIENTS:
    txt = "".join(f'<span style="color:{t};font-weight:800;font-size:26px;margin-right:16px">Aa</span>' for t in g["text"])
    mc = " · ".join(f'{"White" if t == W else [k for k, v in {**{f"violet-{s}": h for s, h in VIOLET.items()}, **{f"volt-{s}": h for s, h in VOLT.items()}, **{f"ink-{s}": h for s, h in INK.items()}}.items() if v == t][0]} '
                    f'{r}:1 ({grade(r)})' for t, r in g["min_contrast"].items())
    lib += (f'<div class="card" style="padding:0;overflow:hidden;display:grid;grid-template-columns:1fr 1fr">'
            f'<div style="background:{g["css"]};min-height:300px;padding:24px;display:flex;flex-direction:column;justify-content:space-between">'
            f'<span class="tag" style="background:#fff3;color:{g["text"][0]};align-self:flex-start;backdrop-filter:blur(4px)">{g["role"].upper()}</span><div>{txt}</div></div>'
            f'<div style="padding:24px 26px"><div style="font-weight:800;font-size:26px;letter-spacing:-.02em">{g["name"]}</div>'
            f'<div class="mono" style="color:{VIOLET[700]};margin-top:2px">--hgw-{g["token"]}</div>'
            f'<div class="cap" style="margin-top:10px">{g["use"]}</div>'
            f'<div style="margin-top:12px">{stop_chips(g)}</div>'
            f'<div style="font-size:13px;margin-top:12px;color:{INK[700]}"><b>{g["kind"].title()}</b> · {g["geom"]}</div>'
            f'<div style="font-size:13px;margin-top:6px;color:{INK[700]}"><b>Min. text contrast:</b> {mc}</div></div></div>')

# anatomy of Hyperspace
hs = G["Hyperspace"]
anat = (f'<div class="card" style="display:grid;grid-template-columns:1.25fr 1fr;gap:40px;align-items:center">'
        f'<div style="position:relative;height:420px;border-radius:24px;background:{hs["css"]};overflow:hidden">'
        f'<div style="position:absolute;left:15%;top:10%;width:18px;height:18px;margin:-9px;border-radius:50%;background:#fff;box-shadow:0 0 0 6px #fff5"></div>'
        f'<div style="position:absolute;left:calc(15% + 18px);top:calc(10% - 10px);color:#fff;font-weight:700;font-size:14px">Light point · 15% / 10%</div>'
        f'<div style="position:absolute;left:15%;top:10%;width:120%;height:120%;margin:-60% 0 0 -60%;border:2px dashed #fff6;border-radius:50%"></div>'
        f'<div style="position:absolute;left:15%;top:10%;width:60%;height:60%;margin:-30% 0 0 -30%;border:2px dashed #fff8;border-radius:50%"></div>'
        f'<div style="position:absolute;right:24px;bottom:22px;color:#fff;font-weight:700;font-size:14px;text-align:right">Shade falls toward<br>bottom-right · Violet 900</div></div>'
        f'<div><div style="font-weight:800;font-size:28px;letter-spacing:-.02em">Anatomy: Hyperspace</div>'
        f'<div class="cap" style="font-size:16px">A radial gradient sized 120% of the frame, centred top-left. Three stops from the Violet scale:</div>'
        f'<div style="display:flex;height:56px;border-radius:14px;overflow:hidden;margin-top:18px;background:linear-gradient(90deg,{VIOLET[500]} 0%,{VIOLET[700]} 50%,{VIOLET[900]} 100%)"></div>'
        f'<div style="display:flex;justify-content:space-between;font-size:13px;margin-top:8px"><span><b>0%</b> Violet 500<br>glow</span><span style="text-align:center"><b>50%</b> Violet 700<br>logo violet = body</span><span style="text-align:right"><b>100%</b> Violet 900<br>shade</span></div>'
        f'<div class="cap" style="font-size:15px;margin-top:18px">The logo violet always sits at the middle stop, so the surface reads as <b>Happy Violet</b> '
        f'and the glow and shade read as light. This rule applies to every gradient: the named core colour holds the middle (or the largest area).</div></div></div>')

ROLES = ["Hero / splash", "Cards & banners", "Posters / OOH", "Light sections", "Dark UI canvas", "Progress / XP", "Buttons", "Logo / icons", "Body text"]
MATRIX = {
    "Hyperspace": "✓ · ○ · · · — — —".split(),
    "Violet Glide": "○ ✓ · · · · — — —".split(),
    "Volt Glow": "· · ✓ · · · — — —".split(),
    "Lavender Mist": "· ○ · ✓ · · — — —".split(),
    "Night Arcade": "○ · ○ · ✓ · — — —".split(),
    "Charge": "· · · · · ✓ — — —".split(),
}


def cell(v):
    m = {"✓": (FUNCTIONAL["success"], "Primary"), "○": (VIOLET[400], "Allowed"), "·": (INK[300], ""), "—": (FUNCTIONAL["error"], "Never")}
    c, lab = m[v]
    return f'<td style="color:{c};font-weight:700">{v} <span style="font-size:12px;font-weight:600">{lab}</span></td>'


matrix = ('<div class="card"><table><tr><th>Gradient</th>' + "".join(f"<th>{r}</th>" for r in ROLES) + "</tr>"
          + "".join(f'<tr><td><span style="display:inline-block;width:26px;height:26px;border-radius:8px;vertical-align:middle;margin-right:10px;background:{gcss(n)}"></span><b>{n}</b></td>'
                    + "".join(cell(v) for v in row) + "</tr>" for n, row in MATRIX.items()) + "</table></div>")

# applied examples
ex = (f'<div class="grid" style="grid-template-columns:1.4fr 1fr 1fr;gap:16px">'
      f'<div style="border-radius:28px;background:{gcss("Hyperspace")};height:360px;padding:40px;position:relative;overflow:hidden">'
      f'{logo("hgw-horizontal-reversed.svg", 200)}<div style="color:#fff;font-weight:800;font-size:56px;letter-spacing:-.03em;line-height:.92;margin-top:44px">Your next<br>favourite game.</div>'
      f'<span style="display:inline-block;margin-top:26px;background:{VOLT[300]};color:{VIOLET[900]};font-weight:700;font-size:17px;padding:14px 26px;border-radius:99px;box-shadow:5px 5px 0 {VIOLET[900]}">Start playing</span>'
      f'<div style="position:absolute;right:30px;top:30px;color:#fffa;font-size:12px">Hero · Hyperspace</div></div>'
      f'<div style="border-radius:28px;background:{gcss("Volt Glow")};height:360px;padding:34px;position:relative;overflow:hidden">'
      f'<div style="color:{VIOLET[700]};font-weight:800;font-size:46px;letter-spacing:-.035em;line-height:.9">NO INSTALL.<br>JUST PLAY.</div>'
      f'{logo("hgw-symbol-primary.svg", 230, "position:absolute;right:-40px;bottom:-40px;transform:rotate(-8deg)")}'
      f'<div style="position:absolute;left:34px;bottom:16px;color:{VIOLET[900]};font-size:12px">Poster · Volt Glow</div></div>'
      f'<div style="border-radius:28px;background:{gcss("Night Arcade")};height:360px;padding:30px;position:relative">'
      f'<div style="color:#fff;font-weight:700;font-size:22px">Daily streak</div><div style="color:{VOLT[300]};font-weight:800;font-size:64px;letter-spacing:-.03em;margin-top:8px">12 days</div>'
      f'<div style="height:16px;border-radius:99px;background:{INK[800]};margin-top:22px;overflow:hidden"><div style="width:72%;height:100%;border-radius:99px;background:{gcss("Charge")}"></div></div>'
      f'<div style="color:{INK[300]};font-size:14px;margin-top:10px">3 more games to level up</div>'
      f'<div style="position:absolute;left:30px;bottom:16px;color:#fff9;font-size:12px">Dark UI · Night Arcade + Charge</div></div>'
      f'</div><div class="grid" style="grid-template-columns:1fr 1.4fr;gap:16px;margin-top:16px">'
      f'<div style="border-radius:28px;background:{gcss("Violet Glide")};height:200px;padding:30px;display:flex;align-items:center;gap:24px;box-shadow:6px 6px 0 {VIOLET[900]}">'
      f'{logo("hgw-symbol-reversed.svg", 120)}<div><div style="color:#fff;font-weight:700;font-size:26px">New this week</div><div style="color:{VIOLET[200]};font-size:15px;margin-top:4px">12 fresh games · updated daily</div></div></div>'
      f'<div style="border-radius:28px;background:{gcss("Lavender Mist")};height:200px;padding:30px;border:1px solid {INK[200]}">'
      f'<div style="color:{VIOLET[700]};font-weight:800;font-size:34px;letter-spacing:-.02em">Play anywhere</div><div style="color:{INK[700]};font-size:16px;margin-top:8px;max-width:520px">Your progress syncs across phone, tablet and laptop. No downloads, no waiting.</div>'
      f'<div style="color:{INK[500]};font-size:12px;margin-top:20px">Light section · Lavender Mist</div></div></div>')

donts_g = [
    (f"linear-gradient(90deg,{VIOLET[700]},{VOLT[300]})", "", "Violet → Volt blend", "Opposite hues blend into grey mud."),
    ("linear-gradient(135deg,#3E00DF,#E05BFF,#FF8A3D)", "", "Off-palette stops", "Magenta and orange are not on any brand scale."),
    (gcss("Hyperspace"), "logo", "Gradient on the logo", "The logo is always flat. Use the approved colour versions."),
    (gcss("Lavender Mist"), f'<span style="color:#fff;font-weight:800;font-size:40px">Play</span>', "White text on light stops", "1.1–1.4:1. Text must pass at the worst stop."),
    (gcss("Violet Glide"), f'<span style="background:{VOLT[300]};color:{VIOLET[900]};font-weight:700;padding:12px 22px;border-radius:99px;box-shadow:0 14px 30px {VOLT[300]}aa">Play</span>', "Soft glows & blurry shadows", "Depth is the hard Extrusion offset, never a glow."),
    (f"linear-gradient(180deg,{VIOLET[100]},{VIOLET[900]})", "", "Stops too far apart", "100 → 900 is a jump, not light. Stay within four steps."),
]


def dg(bg, inner):
    if inner == "logo":
        inner = f'<div style="width:150px;height:130px;background:{gcss("Level Up") if "Level Up" in G else "linear-gradient(135deg,#655BFF,#B5DE05)"};'\
                f'-webkit-mask:url(\'data:image/svg+xml;base64,{base64.b64encode(open(os.path.join(ROOT, "logo", "hgw-symbol-mono-black.svg"), "rb").read()).decode()}\') center/contain no-repeat"></div>'
        bg = INK[50]
    return inner


dgx = "".join(f'<div><div style="position:relative;height:200px;border-radius:22px;overflow:hidden;border:1px solid {INK[200]};background:{INK[50] if i == "logo" else b};'
              f'display:flex;align-items:center;justify-content:center">{dg(b, i)}<div class="x">✕</div></div><div class="cap"><b>{t}</b><br>{d}</div></div>'
              for b, i, t, d in donts_g)

prod = (f'<div class="grid" style="grid-template-columns:1fr 1fr;gap:16px">'
        f'<div class="card"><div style="font-weight:700;font-size:19px">Code</div><pre class="mono" style="margin-top:12px;line-height:1.6;white-space:pre-wrap;color:{INK[800]}">'
        f'/* tokens/tokens.css */\n.hero {{ background: var(--hgw-gradient-hyperspace); }}\n\n/* Interpolate in OKLCH where supported: no grey dip mid-way */\nbackground: linear-gradient(in oklch 160deg,\n  {VIOLET[600]} 0%, {VIOLET[800]} 100%);</pre></div>'
        f'<div class="card"><div style="font-weight:700;font-size:19px">Production</div><div class="cap" style="font-size:15px;line-height:1.6">'
        f'<b>Figma:</b> use the gradient styles named in this page. Stops come from the colour variables, never typed hex values.<br>'
        f'<b>Banding:</b> for surfaces over 1000 px and for print, add 2–3% monochrome noise and export 16-bit PNG or PDF.<br>'
        f'<b>Print:</b> gradients are proofed on press. Volt sits at the edge of standard CMYK, so proof it, or specify a spot or fluorescent ink for campaign print.<br>'
        f'<b>Motion:</b> gradients may drift slowly (light point moves ≤10%, 6–10 s loop). Colours never cycle.</div></div></div>')

grad_body = (
    f'<h1>Gradients</h1><p class="lead">Gradients are light, not colour. Each one is a brand colour lit from the top-left, built from '
    f'neighbouring steps of a single scale. There are six named gradients, each with one job. Everything else stays flat.</p>',
    f'<h2><small>01</small>Five principles</h2><div class="grid" style="grid-template-columns:repeat(5,1fr)">{pr}</div>'
    f'<h2><small>02</small>The gradient library</h2><p class="sub">These six are the only gradients. Each has a token, exact stops, a job, '
    f'and the text colours allowed on it, with contrast measured at the worst stop.</p><div class="grid" style="grid-template-columns:1fr 1fr">{lib}</div>'
    f'<h2><small>03</small>Anatomy</h2>{anat}'
    f'<h2><small>04</small>Where each gradient goes</h2>{matrix}'
    f'<h2><small>05</small>In use</h2>{ex}'
    f'<h2><small>06</small>Don\'ts</h2><div class="grid" style="grid-template-columns:repeat(3,1fr)">{dgx}</div>'
    f'<h2><small>07</small>Build & production</h2>{prod}')
open(os.path.join(OUT, "gradients.html"), "w").write(page("Happy Gaming World · Gradients", "Brand guidelines · Gradients · v1", grad_body))
print("ok")
