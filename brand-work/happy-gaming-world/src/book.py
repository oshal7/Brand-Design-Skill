#!/usr/bin/env python3
"""Happy Gaming World brand book: identity, typography, graphic language, applications (+ cover).

Run from src/:  python3 book.py  -> ../book/*.html
"""
import os
import re

from colorlib import contrast
from kit import (BASE_CSS, DEPTH, G, ICONS, INK, KEY, ROOT, TILT, VIOLET, VOLT, W, button_disc, cap_height, dpad,
                 icon, logo, page, sticker, sticker_art)
from palette import FUNCTIONAL

OUT = os.path.join(ROOT, "book")
os.makedirs(OUT, exist_ok=True)
SYM_VB = (300, 216, 1181, 1020)


def sym_crop(x, y, w, h, width, extra="", fill=False):
    s = open(os.path.join(ROOT, "logo", "hgw-symbol-primary.svg")).read()
    s = re.sub(r"<title>.*?</title>", "", s)
    s = re.sub(r'viewBox="[^"]+"', f'viewBox="{x} {y} {w} {h}"', s, count=1)
    size = 'width="100%" height="100%" preserveAspectRatio="xMidYMid slice" style="display:block"' if fill else f'width="{width}"'
    return s.replace("<svg ", f'<svg {size} ', 1).replace("</svg>", extra + "</svg>")


def ext_btn(label, bg, fg, sh, pressed=False, size=17):
    off = "2px 2px" if pressed else "6px 6px"
    tr = "transform:translate(4px,4px);" if pressed else ""
    return (f'<span style="display:inline-block;font-weight:700;font-size:{size}px;padding:15px 28px;border-radius:999px;background:{bg};'
            f'color:{fg};border:3px solid {sh};box-shadow:{off} 0 {sh};{tr}">{label}</span>')


def badge(text, style="volt", tilt=-6, size=34):
    svg = sticker([text], size=size, style=style, tilt=tilt, weight=800, track=0.0)
    vw = float(re.search(r'viewBox="\S+ \S+ (\S+)', svg).group(1))
    return svg.replace("<svg ", f'<svg width="{vw:.0f}" ', 1)


# ============================================ 00 COVER ======================================================
cover = f"""<!doctype html><html><head><meta charset="utf-8"><title>Happy Gaming World · Brand book</title><style>{BASE_CSS}
body{{padding:0}} .c{{height:1000px;background:{G['Hyperspace']};position:relative;overflow:hidden;padding:80px}}
.toc{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:56px 72px 80px}}
.toc a{{text-decoration:none;color:{INK[950]};background:#fff;border:1px solid {INK[200]};border-radius:24px;padding:24px;display:block}}
.toc b{{display:block;font-size:22px;letter-spacing:-.01em;margin-top:6px}} .toc span{{font-size:14px;color:{INK[600]}}}
</style></head><body><div class="c">
{logo("hgw-horizontal-reversed.svg", 300)}
<div style="position:absolute;left:80px;top:300px">{sticker(["BRAND", "B●●K"], size=210, style="white", width=780, stagger=0.35)}</div>
{logo("hgw-symbol-reversed.svg", 760, "position:absolute;right:-120px;bottom:-170px;transform:rotate(-9deg)")}
<div style="position:absolute;left:80px;bottom:60px;color:#fffc;font-size:18px">Identity · Colour · Gradients · Typography · Graphic language · Applications · v1.0</div>
</div><div class="toc">
<a href="01-identity.html"><span class="lbl">01</span><b>Identity</b><span>Logo DNA, lockups, clear space, misuse</span></a>
<a href="../guidelines/colour.html"><span class="lbl">02</span><b>Colour</b><span>Scales built from the logo, pairings</span></a>
<a href="../guidelines/gradients.html"><span class="lbl">03</span><b>Gradients</b><span>Six named gradients and their rules</span></a>
<a href="02-typography.html"><span class="lbl">04</span><b>Typography</b><span>Host Grotesk, sticker type, type scale</span></a>
<a href="03-graphic-language.html"><span class="lbl">05</span><b>Graphic language</b><span>Stickers, icons, frames, motion</span></a>
<a href="04-applications.html"><span class="lbl">06</span><b>Applications</b><span>App store, web, OOH, social, merch</span></a>
</div></body></html>"""
open(os.path.join(OUT, "00-cover.html"), "w").write(cover)

# ============================================ 01 IDENTITY ===================================================
ring = lambda cx, cy, r: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{VOLT[400]}" stroke-width="14" stroke-dasharray="34 22"/>'
arrow = (f'<defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{VOLT[300]}"/></marker></defs>'
         f'<line x1="1150" y1="1000" x2="1290" y2="1140" stroke="{VOLT[300]}" stroke-width="16" stroke-linecap="round" marker-end="url(#ah)"/>')
dna = [
    ("Keyline", "A heavy violet outline (about 4.5% of the symbol's height) wraps every form. It turns flat shapes into objects you could peel off.",
     sym_crop(300, 500, 456, 240, 0, fill=True)),
    ("Extrusion", "A solid, unblurred depth falls bottom-right at 45° (about 12% of the height). It is the brand's only shadow.",
     sym_crop(960, 940, 520, 274, 0, arrow, fill=True)),
    ("Lean", "Both pads lean back by about 9°, so the mark feels in motion, mid-play. Type stickers borrow a gentler 6°.",
     sym_crop(300, 216, 1181, 1020, 260, f'<line x1="330" y1="1150" x2="330" y2="300" stroke="{VOLT[400]}" stroke-width="12" stroke-dasharray="30 18"/><line x1="330" y1="1150" x2="480" y2="300" stroke="{VOLT[400]}" stroke-width="12"/>')),
    ("Squircles", "Corners are soft and generous (about 35% of a pad's width), never sharp and never perfectly round. Every container in the system follows this.",
     sym_crop(300, 790, 520, 274, 0, ring(500, 892, 104), fill=True)),
    ("Hooks", "The pads end in curled hooks, so the pair reads as 6 + 9, two players side by side. The hook is the mark's wink of humour.",
     sym_crop(430, 236, 500, 263, 0, fill=True)),
    ("Controls", "A d-pad and a button disc. The disc is round enough to stand in for the letter O, and both become icons and patterns.",
     sym_crop(430, 520, 800, 421, 0, fill=True)),
]
dna_html = "".join(
    f'<div class="card" style="padding:0"><div style="height:250px;background:{VIOLET[50]};display:flex;align-items:center;justify-content:center;overflow:hidden">{v}</div>'
    f'<div style="padding:20px 24px 26px"><div class="lbl">0{i + 1}</div><div style="font-weight:700;font-size:22px;margin-top:4px">{t}</div><div class="cap">{d}</div></div></div>'
    for i, (t, d, v) in enumerate(dna))

carry = [
    ("Keyline + Extrusion", "→ Sticker type, buttons, cards, badges, icons", sticker(["PLAY"], size=90, width=200)),
    ("Lean", "→ Headline stickers at −6°, badges at −6° to −10°", badge("NEW!", "volt", -8, 60)),
    ("Squircles", "→ Radius system: 12 / 20 / 28 / pill. Image frames at 35%", f'<div style="width:150px;height:110px;border-radius:38px;background:{G["Violet Glide"]};border:4px solid {VIOLET[900]};box-shadow:8px 8px 0 {VIOLET[900]}"></div>'),
    ("Hooks + pairs", "→ Two-up compositions: staggered lines, paired frames", sticker(["PLAYER", "TWO"], size=60, stagger=0.5, width=220, style="classic")),
    ("Controls", "→ Disc as O, d-pad as bullet, 12 sticker icons", sticker(["G●!"], size=90, width=170)),
]
carry_html = "".join(
    f'<div class="card" style="display:flex;flex-direction:column;justify-content:space-between;min-height:300px">'
    f'<div style="height:150px;display:flex;align-items:center;justify-content:center">{v}</div>'
    f'<div><div style="font-weight:700;font-size:19px">{t}</div><div class="cap" style="margin-top:4px">{d}</div></div></div>' for t, d, v in carry)

# clear space: unit x = button disc diameter (~260 units of 1181 wide symbol = 22% of symbol width)
cs_logo = logo("hgw-horizontal-primary.svg", 560)
X = round(560 * (98.4 / 247) * (265 / 1181))
clear = (f'<div class="grid" style="grid-template-columns:1.3fr 1fr;gap:16px">'
         f'<div class="card" style="display:flex;align-items:center;justify-content:center;height:440px;background:repeating-linear-gradient(45deg,{VIOLET[50]},{VIOLET[50]} 10px,#fff 10px,#fff 20px)">'
         f'<div style="position:relative;padding:{X}px;border:2px dashed {VIOLET[400]};background:#fff">{cs_logo}'
         f'<div style="position:absolute;left:0;top:0;width:{X}px;height:{X}px;background:{VOLT[300]}aa;display:flex;align-items:center;justify-content:center;font-weight:800;color:{VIOLET[900]}">x</div>'
         f'<div style="position:absolute;right:0;bottom:0;width:{X}px;height:{X}px;background:{VOLT[300]}aa;display:flex;align-items:center;justify-content:center;font-weight:800;color:{VIOLET[900]}">x</div></div></div>'
         f'<div class="card"><div style="font-weight:700;font-size:22px">Clear space</div><div class="cap" style="font-size:16px">'
         f'<b>x = the diameter of the button disc.</b> Keep at least x free on every side of every lockup. Nothing (type, edges, other logos) enters this zone.</div>'
         f'<div style="font-weight:700;font-size:22px;margin-top:30px">Minimum size</div>'
         f'<table style="margin-top:8px"><tr><th>Version</th><th>Digital</th><th>Print</th></tr>'
         f'<tr><td>Horizontal lockup</td><td>160 px wide</td><td>40 mm</td></tr><tr><td>Stacked lockup</td><td>96 px wide</td><td>25 mm</td></tr>'
         f'<tr><td>Symbol</td><td>24 px</td><td>8 mm</td></tr><tr><td>Symbol (favicon cut)</td><td>16 px</td><td>n/a</td></tr></table>'
         f'<div class="cap">Below 160 px, use the symbol alone. The wordmark gets too small to read.</div></div></div>')

lock = (f'<div class="grid" style="grid-template-columns:1.6fr 1fr 1fr;gap:16px">'
        f'<div class="card" style="height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px">{logo("hgw-horizontal-primary.svg", 440)}<span class="lbl">Horizontal · primary</span></div>'
        f'<div class="card" style="height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{logo("hgw-stacked-primary.svg", 170)}<span class="lbl">Stacked</span></div>'
        f'<div class="card" style="height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px">{logo("hgw-symbol-primary.svg", 170)}<span class="lbl">Symbol</span></div></div>')

bgs = [("Paper", INK[50], "hgw-horizontal-primary.svg", INK[600]), ("Volt", G["Volt Glow"], "hgw-horizontal-on-lime.svg", VIOLET[900]),
       ("Hyperspace", G["Hyperspace"], "hgw-horizontal-reversed.svg", "#fffc"), ("Night", G["Night Arcade"], "hgw-horizontal-on-night.svg", "#fffc"),
       ("One colour · violet", "#fff", "hgw-horizontal-mono-violet.svg", INK[600]), ("One colour · black", "#fff", "hgw-horizontal-mono-black.svg", INK[600]),
       ("One colour · white", VIOLET[700], "hgw-horizontal-mono-white.svg", "#fffc"), ("On photography", f"linear-gradient(135deg,#6b4c3b,#c98f5a 40%,#2d5a7b)", "hgw-horizontal-reversed.svg", "#fffc")]
bg_html = "".join(f'<div style="border-radius:24px;background:{b};height:190px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;border:1px solid {INK[200]}">'
                  f'{logo(f, 250)}<span style="font-size:13px;font-weight:600;color:{c}">{n}</span></div>' for n, b, f, c in bgs)

hz = logo("hgw-horizontal-primary.svg", 260)
mis = [
    (f'<div style="transform:scaleX(1.45)">{logo("hgw-horizontal-primary.svg", 200)}</div>', "Don't stretch or squash it"),
    (logo("hgw-horizontal-primary.svg", 260).replace(VIOLET[700], "#E0457B").replace(VIOLET[100], "#FFE3EC"), "Don't recolour outside the approved versions"),
    (f'<div style="transform:rotate(14deg)">{hz}</div>', "Don't rotate it (the lean is already built in)"),
    (f'<div style="filter:drop-shadow(0 14px 16px #3E00DF88)">{hz}</div>', "Don't add soft shadows or glows"),
    (f'<div style="display:flex;align-items:center;gap:14px">{logo("hgw-symbol-primary.svg", 90)}<span style="font-family:Georgia,serif;font-size:30px;color:{VIOLET[700]};line-height:1">Happy<br>Gaming World</span></div>', "Don't retype the wordmark"),
    (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:14px">{logo("hgw-symbol-primary.svg", 90)}<span style="font-weight:700;font-size:27px;color:{VIOLET[700]};line-height:1">Happy<br>Gaming World</span></div>', "Don't rearrange the parts"),
    (f'<div style="background:{VIOLET[500]};padding:30px;border-radius:16px">{hz}</div>', "Don't place the primary on mid-violet: use reversed"),
    (logo("hgw-symbol-mono-black.svg", 150).replace("<svg ", f'<svg ', 1).replace('fill="#000000"', 'fill="url(#gmis)"').replace('fill="#000"', 'fill="url(#gmis)"')
     .replace("</svg>", f'<defs><linearGradient id="gmis" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VOLT[300]}"/><stop offset="1" stop-color="#E0457B"/></linearGradient></defs></svg>'), "Don't fill the logo with gradients"),
]
mis_html = "".join(f'<div><div style="position:relative;height:200px;border-radius:22px;background:#fff;border:1px solid {INK[200]};display:flex;align-items:center;justify-content:center;overflow:hidden">{v}<div class="x">✕</div></div>'
                   f'<div class="cap"><b>{t}</b></div></div>' for v, t in mis)

identity = page(
    "Happy Gaming World · Identity", "Brand book · 01 · Identity", "Logo DNA",
    "The logo is the source code of the brand. Everything else, from type and buttons to icons and posters, is written in its language: "
    "a heavy keyline, a solid 45° extrusion, a confident lean, soft squircles, a playful hook and two game controls.",
    f'<h2><small>01</small>Six traits of the mark</h2><p class="sub">Measured from the master artwork. These are the only ingredients the system uses.</p>'
    f'<div class="grid" style="grid-template-columns:repeat(3,1fr)">{dna_html}</div>'
    f'<h2><small>02</small>How the traits carry into the system</h2><div class="grid" style="grid-template-columns:repeat(5,1fr)">{carry_html}</div>'
    f'<h2><small>03</small>Lockups</h2><p class="sub">The horizontal lockup is the primary. Use stacked for square or tall formats, and the symbol alone for app icons, avatars and small sizes.</p>{lock}'
    f'<h2><small>04</small>Clear space & minimum size</h2>{clear}'
    f'<h2><small>05</small>Colour versions</h2><p class="sub">Only these versions exist. Pick by background, never by taste.</p>'
    f'<div class="grid" style="grid-template-columns:repeat(4,1fr)">{bg_html}</div>'
    f'<h2><small>06</small>Misuse</h2><div class="grid" style="grid-template-columns:repeat(4,1fr)">{mis_html}</div>', "01")
open(os.path.join(OUT, "01-identity.html"), "w").write(identity)

# ============================================ 02 TYPOGRAPHY =================================================
alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 !?&amp;@#%+×→"
spec = (f'<div class="card" style="padding:48px;display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center">'
        f'<div><div style="font-weight:800;font-size:200px;letter-spacing:-.05em;line-height:.85;color:{VIOLET[700]}">Aa</div>'
        f'<div style="font-weight:800;font-size:44px;letter-spacing:-.03em;margin-top:24px">Host Grotesk</div>'
        f'<div class="cap" style="font-size:16px;max-width:560px">One family, variable 300–800. A contemporary grotesk with softened terminals and open counters. '
        f'Its geometry echoes the logo\'s rounded pads, and it stays crisp at UI sizes. It is open source (SIL OFL), so it is free for logo, web, app and print use.</div></div>'
        f'<div style="font-weight:800;font-size:34px;line-height:1.25;letter-spacing:-.02em">{alpha}'
        f'<div style="font-weight:430;font-size:22px;line-height:1.5;letter-spacing:0;margin-top:18px;color:{INK[700]}">Regular 430 for reading. Medium 560 for interface. Bold 700 and ExtraBold 800 for voice.</div></div></div>')

weights = "".join(f'<div class="card" style="padding:22px"><div style="font-weight:{w};font-size:60px;letter-spacing:-.03em;line-height:1">Play</div>'
                  f'<div style="font-weight:700;margin-top:12px">{w} · {n}</div><div class="cap" style="margin-top:2px">{u}</div></div>'
                  for w, n, u in [(430, "Regular", "Body, long copy"), (560, "Medium", "UI, titles, buttons"), (700, "Bold", "Headlines, wordmark"), (800, "ExtraBold", "Display, sticker type")])

voices = [
    ("A · Sticker display", "The logo's construction applied to type. Use it for one to four words of pure voice: campaign lines, hero words, game-over screens.",
     f'<div style="background:{G["Volt Glow"]};border-radius:22px;padding:34px;height:300px;display:flex;align-items:center">{sticker(["LEVEL", "UNLOCKED"], size=110, width=440)}</div>',
     "800 · CAPS · −3.5% · 0.96 leading · keyline + extrusion · −6°"),
    ("B · Flat display", "Big, stacked, tight caps with one word in Volt. It carries the message when a sticker would be too much, or sits under a sticker word.",
     f'<div style="background:{G["Hyperspace"]};border-radius:22px;padding:34px;height:300px;display:flex;align-items:center"><div style="font-weight:800;font-size:58px;letter-spacing:-.045em;line-height:.88;color:#fff">3,000+<br>FREE GAMES.<br><span style="color:{VOLT[300]}">ZERO WAIT.</span></div></div>',
     "800 · CAPS · −4.5% · 0.88 leading · flat · one Volt word"),
    ("C · Text", "Sentence case for everything people read or tap: titles, UI, body. Calm, so the display type can shout.",
     f'<div style="background:#fff;border:1px solid {INK[200]};border-radius:22px;padding:34px;height:300px"><div style="font-weight:700;font-size:34px;letter-spacing:-.02em">Play together, anywhere</div>'
     f'<div style="font-weight:430;font-size:18px;line-height:1.5;color:{INK[700]};margin-top:12px;max-width:520px">Invite a friend with a link and jump into the same game in seconds. No downloads, no accounts needed to start.</div>'
     f'<div style="margin-top:22px">{ext_btn("Invite a friend", VIOLET[700], "#fff", VIOLET[900])}</div></div>',
     "700 title · 430 body · 560 UI · sentence case"),
]
voices_html = "".join(f'<div class="card" style="padding:0"><div style="padding:16px">{v}</div><div style="padding:6px 26px 26px"><div style="font-weight:800;font-size:22px">{t}</div>'
                      f'<div class="cap">{d}</div><div class="mono" style="margin-top:12px;color:{VIOLET[700]}">{s}</div></div></div>' for t, d, v, s in voices)

# sticker construction diagram
ch = cap_height(800) * 300
constr = (f'<div class="card" style="display:grid;grid-template-columns:1.25fr 1fr;gap:40px;align-items:center">'
          f'<div style="background:{VIOLET[50]};border-radius:22px;padding:30px;position:relative;height:440px;display:flex;align-items:center;justify-content:center">'
          f'{sticker(["PLAY"], size=300, tilt=0, width=640)}'
          f'<div style="position:absolute;left:44px;top:34px" class="lbl">Fill · Lavender (violet-100)</div>'
          f'<div style="position:absolute;right:40px;top:34px" class="lbl">Keyline · Violet 700</div>'
          f'<div style="position:absolute;right:40px;bottom:34px" class="lbl">Extrusion 45° · Violet 700</div></div>'
          f'<div><div style="font-weight:800;font-size:28px;letter-spacing:-.02em">Sticker type construction</div>'
          f'<table style="margin-top:14px"><tr><th>Property</th><th>Value</th><th>Source in the logo</th></tr>'
          f'<tr><td>Typeface</td><td>Host Grotesk 800, caps</td><td>Chunky pads</td></tr>'
          f'<tr><td>Keyline</td><td>{KEY * 100:.1f}% of cap height</td><td>Outline weight</td></tr>'
          f'<tr><td>Extrusion</td><td>{DEPTH * 100:.0f}% of cap height, 45°</td><td>3D depth</td></tr>'
          f'<tr><td>Lean</td><td>{TILT}° (0° allowed)</td><td>Pad lean (−9°)</td></tr>'
          f'<tr><td>Tracking / leading</td><td>−3.5% / 0.96</td><td>Tight pair</td></tr>'
          f'<tr><td>Line layering</td><td>Each line its own sticker; lower lines in front</td><td>Right pad overlaps left</td></tr></table>'
          f'<div class="cap">Three colourways only: <b>Classic</b> (lavender / violet, the logo\'s own), <b>White</b> (on violet) and <b>Volt</b> (Volt / Deep Violet, on violet or Night).</div></div></div>')

ways = "".join(f'<div style="border-radius:24px;background:{b};border:1px solid {INK[200]};height:230px;display:flex;align-items:center;justify-content:center">{sticker([t], size=110, style=s, width=290)}</div>'
               for b, t, s in [(INK[50], "CLASSIC", "classic"), (G["Volt Glow"], "CLASSIC", "classic"), (G["Hyperspace"], "WHITE", "white"), (G["Night Arcade"], "VOLT", "volt")])

scale = [("display-xxl", "Display XXL", 160, .88, 800, "-4.5%", "Caps", "Billboards, hero"),
         ("display-xl", "Display XL", 112, .88, 800, "-4.5%", "Caps", "Posters, store"),
         ("display-l", "Display L", 72, .9, 800, "-4%", "Caps", "Web hero, social"),
         ("headline", "Headline", 44, 1.0, 700, "-2.5%", "Sentence", "Sections"),
         ("title", "Title", 28, 1.15, 700, "-1.5%", "Sentence", "Cards, dialogs"),
         ("ui", "UI", 17, 1.3, 560, "-0.5%", "Sentence", "Buttons, nav, game titles"),
         ("body", "Body", 16, 1.5, 430, "0", "Sentence", "Reading"),
         ("label", "Label", 12, 1.2, 700, "+12%", "Caps", "Tags, overlines"),
         ("stat", "Stat", 48, 1.0, 800, "-3%", "Tabular", "Scores, XP, timers")]
rows = ""
for tok, n, sz, lh, wt, tr, case, use in scale:
    sample = {"Caps": "PLAY ON", "Sentence": "Play something new", "Tabular": "12,480 XP"}[case]
    shown = {"display-xxl": 96, "display-xl": 72, "display-l": 54}.get(tok, sz)
    st = f'font-weight:{wt};font-size:{shown}px;line-height:{lh};letter-spacing:{float(tr.strip("%").replace("+", "")) / 100 if tr != "0" else 0}em;'
    if case == "Tabular":
        st += "font-variant-numeric:tabular-nums;color:" + VIOLET[700] + ";"
    if tok == "label":
        st += "text-transform:uppercase;color:" + VIOLET[700] + ";"
    rows += (f'<tr><td><b>{n}</b><div class="mono" style="color:{INK[500]}">--hgw-type-{tok}</div></td><td class="mono">{sz}/{lh} · {wt} · {tr}</td>'
             f'<td style="color:{INK[600]}">{use}</td><td style="max-width:640px;overflow:hidden;white-space:nowrap"><span style="{st}">{sample}</span></td></tr>')
scale_html = f'<div class="card"><table><tr><th>Style</th><th>Size / leading · weight · tracking</th><th>Use</th><th>Sample</th></tr>{rows}</table></div>'

comp = [
    ("Stack & stagger", "Lines step right like the two pads. One idea per line, and three lines at most.",
     f'<div style="background:{G["Hyperspace"]};height:280px;border-radius:22px;display:flex;align-items:center;justify-content:center">{sticker(["NO", "INSTALL", "NEEDED"], size=80, style="white", stagger=0.3, width=262)}</div>'),
    ("The disc is the O", "Swap one O for the button disc, once per layout and only in sticker or flat display type.",
     f'<div style="background:{INK[50]};height:280px;border-radius:22px;display:flex;align-items:center;justify-content:center;border:1px solid {INK[200]}">{sticker(["G●", "FURTHER"], size=84, width=262, stagger=0.4, tilt=0)}</div>'),
    ("One word in Volt", "In flat display, highlight the single word that carries the promise. Never two.",
     f'<div style="background:{G["Night Arcade"]};height:280px;border-radius:22px;padding:34px;display:flex;align-items:center"><div style="font-weight:800;font-size:50px;letter-spacing:-.045em;line-height:.88;color:#fff">PLAY<br><span style="color:{VOLT[300]}">OFFLINE</span><br>ANYWHERE.</div></div>'),
    ("Type + pad", "The pad crop sits in the text block, taking a line slot or peeking under the last line. It never floats away.",
     f'<div style="background:{G["Volt Glow"]};height:280px;border-radius:22px;position:relative;overflow:hidden;padding:30px">{sticker(["READY?"], size=84, width=250, tilt=0)}'
     f'{logo("hgw-symbol-primary.svg", 250, "position:absolute;right:-30px;bottom:-60px;transform:rotate(-9deg)")}</div>'),
]
comp_html = "".join(f'<div class="card" style="padding:16px"><div>{v}</div><div style="padding:12px 10px 8px"><div style="font-weight:700;font-size:19px">{t}</div><div class="cap" style="margin-top:4px">{d}</div></div></div>' for t, d, v in comp)

stats = (f'<div class="grid" style="grid-template-columns:repeat(4,1fr)">'
         + "".join(f'<div style="background:{b};border-radius:24px;padding:26px;color:{c}"><div class="lbl" style="color:{lc}">{l}</div>'
                   f'<div style="font-weight:800;font-size:60px;letter-spacing:-.03em;font-variant-numeric:tabular-nums;margin-top:6px">{v}</div></div>'
                   for b, c, lc, l, v in [(G["Night Arcade"], VOLT[300], "#fffa", "Score", "12,480"), (G["Hyperspace"], "#fff", VOLT[300], "Level", "07"),
                                          ("#fff", VIOLET[700], INK[500], "Time", "02:45"), (G["Volt Glow"], VIOLET[900], VIOLET[700], "Streak", "12 days")])
         + "</div>")

tdonts = [
    (f'<div style="background:{G["Hyperspace"]};height:100%;padding:26px">{sticker(["Play your favourite", "games without", "any downloads"], size=40, style="white", width=330, weight=700, track=0)}</div>', "No sticker type for sentences", "Four words max. Use Flat display or Text for longer lines."),
    (f'<div style="height:100%;display:flex;align-items:center;justify-content:center;background:{INK[50]}"><div style="font-family:Impact,Arial Black,sans-serif;font-size:58px;color:{VIOLET[700]}">PLAY NOW</div></div>', "No other typefaces", "Host Grotesk only, including for campaigns and merch."),
    (f'<div style="height:100%;display:flex;align-items:center;justify-content:center;background:{INK[50]}">{sticker(["PLAY"], size=110, tilt=8, width=240)}</div>', "No forward lean", "Stickers lean back (−6°) like the pads, or sit straight."),
    (f'<div style="height:100%;display:flex;align-items:center;justify-content:center;background:{INK[50]};font-weight:800;font-size:74px;color:{VIOLET[100]};-webkit-text-stroke:3px {VIOLET[700]};letter-spacing:.1em">PLAY</div>', "No outline without depth, no wide tracking", "Keyline and extrusion always travel together, tracked tight."),
]
td_html = "".join(f'<div><div style="position:relative;height:220px;border-radius:22px;overflow:hidden;border:1px solid {INK[200]}">{v}<div class="x">✕</div></div><div class="cap"><b>{t}</b><br>{d}</div></div>' for v, t, d in tdonts)

sig = (f'<div class="card" style="display:grid;grid-template-columns:1.2fr 1fr;gap:36px;align-items:center;background:{G["Hyperspace"]};border:none">'
       f'<div style="padding:30px">{sticker(["HAPPY", "GAMING", "W●RLD"], size=130, style="white", stagger=0.3, width=600)}</div>'
       f'<div style="color:#fff"><span class="tag" style="background:{VOLT[300]};color:{VIOLET[900]}">Proposal · campaign signature</span>'
       f'<div style="font-weight:800;font-size:30px;letter-spacing:-.02em;margin-top:14px">The name, as a sticker</div>'
       f'<div style="font-size:16px;line-height:1.5;color:#fffd;margin-top:10px">For campaign endings, merch and social avatars at large sizes, the name can be set as sticker type, with the disc as the O in WORLD. '
       f'It does <b>not</b> replace the logo, which signs every piece. Approve or drop this as a team decision.</div></div></div>')

typo = page(
    "Happy Gaming World · Typography", "Brand book · 04 · Typography", "Typography",
    "One typeface, three voices. Host Grotesk carries everything. Its loudest voice, sticker type, is built with the logo's own "
    "construction, so a headline looks like it was peeled from the same sheet as the mark.",
    f'<h2><small>01</small>Host Grotesk</h2>{spec}<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px">{weights}</div>'
    f'<h2><small>02</small>Three voices</h2><p class="sub">Each layout uses at most two voices, and at most one sticker.</p><div class="grid" style="grid-template-columns:repeat(3,1fr)">{voices_html}</div>'
    f'<h2><small>03</small>Sticker type</h2>{constr}<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px">{ways}</div>'
    f'<h2><small>04</small>Type scale</h2><p class="sub">Tokens for design and code. Display sizes scale down about 30% per breakpoint and never go below Display L.</p>{scale_html}'
    f'<h2><small>05</small>Composing headlines</h2><div class="grid" style="grid-template-columns:repeat(4,1fr)">{comp_html}</div>'
    f'<h2><small>06</small>Numbers & stats</h2><p class="sub">Games are full of numbers. Set them in 800 with tabular figures so they don\'t jitter while they count.</p>{stats}'
    f'<h2><small>07</small>Campaign signature</h2>{sig}'
    f'<h2><small>08</small>Don\'ts</h2><div class="grid" style="grid-template-columns:repeat(4,1fr)">{td_html}</div>', "04")
open(os.path.join(OUT, "02-typography.html"), "w").write(typo)

# ============================================ 03 GRAPHIC LANGUAGE ===========================================
btns = (f'<div class="card" style="display:grid;grid-template-columns:1fr 1fr;gap:30px">'
        f'<div><div class="lbl">Buttons · light</div><div style="display:flex;gap:18px;flex-wrap:wrap;margin-top:20px;align-items:center">'
        f'{ext_btn("Play now", VIOLET[700], "#fff", VIOLET[900])}{ext_btn("Surprise me", VOLT[300], VIOLET[900], VIOLET[900])}{ext_btn("Details", "#fff", VIOLET[700], VIOLET[700])}</div>'
        f'<div style="display:flex;gap:30px;margin-top:30px;align-items:center">{ext_btn("Rest", VIOLET[700], "#fff", VIOLET[900])}{ext_btn("Pressed", VIOLET[700], "#fff", VIOLET[900], True)}'
        f'<span class="cap" style="margin:0;max-width:240px">Pressing pushes the button into its own extrusion (4 px at 45°, 80 ms). A real button.</span></div></div>'
        f'<div style="background:{G["Night Arcade"]};border-radius:22px;padding:28px"><div class="lbl" style="color:{VOLT[300]}">Buttons · dark</div>'
        f'<div style="display:flex;gap:18px;flex-wrap:wrap;margin-top:20px">{ext_btn("Play now", VOLT[300], VIOLET[900], VIOLET[700])}{ext_btn("Invite", "#fff", VIOLET[900], VIOLET[700])}</div>'
        f'<div style="display:flex;gap:12px;margin-top:28px;flex-wrap:wrap">'
        + "".join(f'<span style="font-weight:600;font-size:14px;padding:8px 14px;border-radius:999px;background:{VIOLET[900]};color:{VIOLET[200]};border:2px solid {VIOLET[700]}">{t}</span>' for t in ["Puzzle", "Racing", "2 Player", "Offline", "Arcade"])
        + '</div></div></div>')

badges = (f'<div class="card" style="display:flex;gap:34px;align-items:center;justify-content:space-around;height:220px;background:{VIOLET[50]}">'
          f'{badge("NEW", "volt", -8, 76)}{badge("HOT", "classic", -6, 76)}{badge("2P", "white", -10, 80)}{badge("OFFLINE", "violet", -6, 58)}{badge("TOP 10", "volt", -4, 62)}{badge("FREE", "classic", -9, 72)}</div>')


def tile(name, bg, ic, tag=None, tilt=0):
    t = f'<div style="position:absolute;left:-10px;top:-14px">{badge(tag, "volt", -8, 26)}</div>' if tag else ""
    return (f'<div style="position:relative;transform:rotate({tilt}deg)"><div style="height:200px;border-radius:30px;background:{bg};border:4px solid {VIOLET[900]};box-shadow:8px 8px 0 {VIOLET[900]};'
            f'display:flex;align-items:center;justify-content:center">{ic}</div>{t}<div style="font-weight:560;font-size:17px;margin-top:16px">{name}</div></div>')


tiles = (f'<div class="card" style="display:grid;grid-template-columns:repeat(5,1fr);gap:30px;padding:44px">'
         + tile("Puzzle Pop", G["Violet Glide"], icon("Star", 110, "volt"), "NEW")
         + tile("Turbo Kart", G["Volt Glow"], icon("New", 110, "classic"))
         + tile("Party Duel", G["Hyperspace"], icon("Multiplayer", 120, "white"), "2P", -3)
         + tile("Word Wiz", f"linear-gradient(160deg,{VIOLET[200]},{VIOLET[400]})", icon("Search", 110, "classic"))
         + tile("Sky Glide", G["Night Arcade"], icon("Play", 110, "volt"), "HOT")
         + f'</div><div class="cap">Game tiles: 30 px squircle radius, a 4 px Deep Violet keyline and an 8 px extrusion. On hover the tile leans −3° and lifts '
           f'(the extrusion grows to 12 px). Game artwork fills the tile edge to edge; badges overlap the top-left corner.</div>')

icons_html = (f'<div class="card"><div style="display:grid;grid-template-columns:repeat(12,1fr);gap:10px">'
              + "".join(f'<div style="text-align:center">{icon(n, 84)}<div style="font-size:12.5px;font-weight:560;margin-top:6px">{n}</div></div>' for n in ICONS)
              + f'</div><div style="display:grid;grid-template-columns:repeat(12,1fr);gap:10px;background:{G["Hyperspace"]};border-radius:20px;padding:18px 10px;margin-top:20px">'
              + "".join(f'<div style="text-align:center">{icon(n, 76, "volt")}</div>' for n in ICONS)
              + f'</div><div class="cap">48 px grid · 2.2 px keyline · 3.5 px extrusion at 45° · squircle joins. For icons under 24 px, drop the extrusion and keep the keyline. '
                f'Navigation icons in the product use the flat (keyline-only) cut; sticker icons are for marketing, empty states and rewards.</div></div>')

# pad frames for imagery
frames = (f'<div class="grid" style="grid-template-columns:1.2fr 1fr;gap:16px"><div class="card" style="height:420px;background:{G["Volt Glow"]};border:none">'
          f'<div style="position:absolute;left:70px;top:70px;width:250px;height:310px;border-radius:84px;transform:rotate(-9deg);background:linear-gradient(160deg,#8fd3ff,#3b7bd8 60%,#2a4fa0);border:6px solid {VIOLET[700]};box-shadow:16px 16px 0 {VIOLET[700]}"></div>'
          f'<div style="position:absolute;left:300px;top:40px;width:250px;height:310px;border-radius:84px;transform:rotate(-9deg);background:linear-gradient(160deg,#ffcf7a,#ff7a59 55%,#b83a6e);border:6px solid {VIOLET[700]};box-shadow:16px 16px 0 {VIOLET[700]}"></div>'
          f'<div style="position:absolute;right:40px;bottom:40px;color:{VIOLET[900]};font-size:14px;font-weight:600">Game art / photography</div></div>'
          f'<div class="card"><div style="font-weight:700;font-size:22px">Pad frames</div><div class="cap" style="font-size:16px">Imagery sits in frames cut from the logo\'s pads: '
          f'squircles at 35% radius, leaning −9°, with a keyline and extrusion. Use them in pairs (player one, player two), the second overlapping the first. '
          f'They hold game screenshots, player photography and UGC. Never use circles or sharp rectangles for brand imagery.</div>'
          f'<div style="font-weight:700;font-size:22px;margin-top:28px">Radius system</div><div style="display:flex;gap:16px;margin-top:14px;align-items:flex-end">'
          + "".join(f'<div style="text-align:center"><div style="width:84px;height:84px;border-radius:{r}px;background:{VIOLET[100]};border:3px solid {VIOLET[700]}"></div><div class="mono" style="margin-top:6px">{l}</div></div>'
                    for r, l in [(12, "12 · chips"), (20, "20 · inputs"), (28, "28 · cards"), (42, "35% · frames"), (999, "pill · buttons")])
          + '</div></div></div>')

pattern = "".join(
    (button_disc(30 + c * 60, 30 + r * 60, 16, VIOLET[300], VIOLET[100]) if (r + c) % 2 else dpad(30 + c * 60, 30 + r * 60, 17, VIOLET[300]))
    for r in range(6) for c in range(12))
bomb = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px">{v}</div>' for x, y, v in [
    (30, 20, badge("GG!", "volt", -10, 46)), (190, 70, icon("Star", 84, "classic", tilt=-8)), (330, 10, badge("WIN", "white", -4, 44)),
    (470, 80, icon("Heart", 80, "volt", tilt=6)), (40, 150, icon("Trophy", 90, "white", tilt=-6)), (220, 190, sticker(["G●!"], size=60, style="volt", width=170)),
    (420, 190, badge("2P", "classic", -12, 50)), (560, 20, icon("New", 74, "classic", tilt=-10))])
patt = (f'<div class="grid" style="grid-template-columns:1fr 1fr;gap:16px">'
        f'<div class="card" style="padding:0;height:330px;background:{VIOLET[100]}"><svg viewBox="0 0 720 360" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">{pattern}</svg>'
        f'<div style="position:absolute;left:20px;bottom:18px;background:#fff;padding:7px 12px;border-radius:999px" class="lbl">Controls pattern · tone on tone only</div></div>'
        f'<div class="card" style="padding:0;height:330px;background:{G["Hyperspace"]}">{bomb}'
        f'<div style="position:absolute;left:24px;bottom:20px;color:#fff" class="lbl">Sticker bomb · social & merch only</div></div></div>')

motion = [("Press", "Buttons sink into their extrusion: 80 ms, ease-out."),
          ("Pop", "Stickers enter at 85% and −12°, overshoot to 104%, then settle at −6°. 320 ms, spring."),
          ("Lean", "Tiles and frames tilt −3° on hover or focus and the extrusion grows. Nothing floats or glows."),
          ("Count", "Stats count up with tabular figures and a small 'tick' scale on the last digit.")]
mot = "".join(f'<div class="card"><div class="lbl">Motion 0{i + 1}</div><div style="font-weight:800;font-size:30px;letter-spacing:-.02em;margin-top:6px">{t}</div><div class="cap">{d}</div></div>' for i, (t, d) in enumerate(motion))

gl = page(
    "Happy Gaming World · Graphic language", "Brand book · 05 · Graphic language", "Graphic language",
    "Everything is a sticker. Buttons, tiles, badges, icons and frames all use the logo's keyline and 45° extrusion, "
    "so the whole product feels like one physical sticker sheet, from a favicon up to a billboard.",
    f'<h2><small>01</small>Interface stickers</h2>{btns}'
    f'<h2><small>02</small>Badges</h2><p class="sub">Short sticker type labels for status and rewards, always leaning back. One badge per tile.</p>{badges}'
    f'<h2><small>03</small>Game tiles</h2>{tiles}'
    f'<h2><small>04</small>Icons</h2><p class="sub">Twelve core icons drawn with the logo\'s construction. Extend the set on the same grid.</p>{icons_html}'
    f'<h2><small>05</small>Frames & radius</h2>{frames}'
    f'<h2><small>06</small>Pattern & sticker bomb</h2>{patt}'
    f'<h2><small>07</small>Motion</h2><div class="grid" style="grid-template-columns:repeat(4,1fr)">{mot}</div>', "05")
open(os.path.join(OUT, "03-graphic-language.html"), "w").write(gl)

# ============================================ 04 APPLICATIONS ===============================================


def phone(inner, bg):
    return (f'<div style="width:270px;height:560px;border-radius:44px;background:#111;padding:10px;box-shadow:0 30px 60px #0003">'
            f'<div style="width:100%;height:100%;border-radius:36px;background:{bg};overflow:hidden;position:relative">'
            f'<div style="position:absolute;left:50%;top:10px;width:80px;height:22px;margin-left:-40px;border-radius:20px;background:#111;z-index:9"></div>{inner}</div></div>')


def store(bg, head, sub_html, hh=170):
    return (f'<div style="width:350px;height:640px;border-radius:30px;background:{bg};position:relative;overflow:hidden;padding:28px 20px">'
            f'<div style="display:flex;justify-content:center;height:{hh}px;align-items:center">{head}</div><div style="position:absolute;left:40px;top:{hh + 44}px">{sub_html}</div></div>')


def mini_ui(bg="Night Arcade"):
    tiles_ = "".join(f'<div style="height:96px;border-radius:22px;background:{b};border:3px solid {VIOLET[900]};box-shadow:4px 4px 0 {VIOLET[900]};display:flex;align-items:center;justify-content:center">{icon(n, 54, s)}</div>'
                     for b, n, s in [(G["Violet Glide"], "Star", "volt"), (G["Volt Glow"], "New", "classic"), (G["Hyperspace"], "Multiplayer", "white"),
                                     (f"linear-gradient(160deg,{VIOLET[200]},{VIOLET[400]})", "Search", "classic"), (G["Volt Glow"], "Trophy", "classic"), (G["Violet Glide"], "Heart", "volt")])
    return (f'<div style="padding:44px 14px 14px;height:100%;background:{G[bg]}">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">{logo("hgw-horizontal-on-night.svg", 110)}{icon("Profile", 30, "volt")}</div>'
            f'<div style="color:#fff;font-weight:800;font-size:24px;letter-spacing:-.02em;margin:16px 0 10px">Trending <span style="color:{VOLT[300]}">today</span></div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">{tiles_}</div></div>')


stores = "".join([
    store(G["Volt Glow"], sticker(["PLAY", "3,000+", "GAMES"], size=90, width=220, stagger=0.2), phone(mini_ui(), "#000"), hh=200),
    store(G["Hyperspace"], sticker(["NO", "INSTALL"], size=110, style="white", width=240, stagger=0.3), phone(f'<div style="height:100%;background:{G["Volt Glow"]};display:flex;align-items:center;justify-content:center">{sticker(["G●!"], size=120, width=200, tilt=0)}</div>', "#000")),
    store(G["Night Arcade"], sticker(["PLAY", "OFFLINE"], size=100, style="volt", width=240, stagger=0.3), phone(f'<div style="padding:60px 16px;height:100%;background:{G["Night Arcade"]}">' + "".join(
        f'<div style="display:flex;align-items:center;gap:12px;padding:12px;border-radius:18px;border:2px solid {VIOLET[700]};margin-bottom:10px;background:{VIOLET[950]}">{icon(n, 40, "volt")}<span style="color:#fff;font-weight:560;font-size:15px;flex:1">{t}</span>{icon("Offline", 26, "classic")}</div>'
        for n, t in [("Star", "Puzzle Pop"), ("New", "Turbo Kart"), ("Trophy", "Block Builder"), ("Search", "Word Wiz")]) + "</div>", "#000")),
    store(G["Lavender Mist"], sticker(["PLAY", "TOGETHER"], size=96, width=250, stagger=0.2), phone(f'<div style="height:100%;background:{G["Hyperspace"]};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{icon("Multiplayer", 140, "white")}<div style="color:#fff;font-weight:800;font-size:26px">Room 4F2K</div>{ext_btn("Invite", VOLT[300], VIOLET[900], VIOLET[900], size=15)}</div>', "#000")),
])

billboard = (f'<div style="height:560px;border-radius:30px;background:#8aa4b8;padding:40px;display:flex;align-items:flex-end;justify-content:center;background:linear-gradient(180deg,#a7c4dc,#d8e6f0 60%,#7d8a94 60%,#5b6670)">'
             f'<div style="width:1200px;height:470px;background:{G["Volt Glow"]};border:14px solid #2b2b33;position:relative;overflow:hidden">'
             f'<div style="position:absolute;left:60px;top:22px">{sticker(["WORK?", "SCH●●L?", "ONE MORE", "LEVEL."], size=96, width=470, stagger=0.15)}</div>'
             f'{logo("hgw-symbol-primary.svg", 560, "position:absolute;right:-30px;bottom:-140px;transform:rotate(-9deg)")}'
             f'<div style="position:absolute;right:30px;top:30px">{logo("hgw-horizontal-on-lime.svg", 230)}</div></div></div>')


def social(bg, inner):
    return f'<div style="height:420px;border-radius:26px;background:{bg};position:relative;overflow:hidden">{inner}</div>'


socials = (f'<div class="grid" style="grid-template-columns:repeat(3,1fr)">'
           + social(G["Hyperspace"], f'<div style="position:absolute;left:30px;top:34px">{sticker(["NEW", "DROP!"], size=110, style="volt", width=340, stagger=0.3)}</div>'
                    f'<div style="position:absolute;left:30px;bottom:30px;color:#fff;font-weight:700;font-size:22px">12 fresh games<br><span style="color:{VOLT[300]}">this week</span></div>'
                    f'{logo("hgw-symbol-reversed.svg", 260, "position:absolute;right:-40px;bottom:-50px;transform:rotate(-9deg)")}')
           + social(G["Volt Glow"], f'<div style="position:absolute;left:34px;top:34px;font-weight:800;font-size:58px;letter-spacing:-.045em;line-height:.88;color:{VIOLET[700]}">TAG THE<br>FRIEND WHO<br>ALWAYS<br>SAYS<br></div>'
                    f'<div style="position:absolute;left:30px;top:250px">{sticker(["“1 MORE”"], size=74, width=320)}</div>')
           + social(G["Night Arcade"], f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">'
                    f'<div class="lbl" style="color:{VOLT[300]}">Weekly leaderboard</div><div style="font-weight:800;font-size:96px;letter-spacing:-.04em;color:#fff;font-variant-numeric:tabular-nums">48,920</div>'
                    f'{badge("TOP 1%", "volt", -6, 46)}</div>')
           + '</div>')

web = (f'<div style="border-radius:22px;overflow:hidden;border:1px solid {INK[300]};background:#fff;box-shadow:0 30px 60px #0002">'
       f'<div style="height:40px;background:{INK[100]};display:flex;align-items:center;gap:8px;padding:0 16px">'
       + "".join(f'<span style="width:12px;height:12px;border-radius:50%;background:{c}"></span>' for c in ("#ff5f57", "#febc2e", "#28c840"))
       + f'<span style="margin-left:20px;background:#fff;border-radius:8px;padding:4px 14px;font-size:13px;color:{INK[600]}">happygamingworld.com</span></div>'
       f'<div style="background:{G["Hyperspace"]};height:560px;position:relative;overflow:hidden;padding:30px 50px">'
       f'<div style="display:flex;align-items:center;gap:30px;color:#fff;font-weight:560;font-size:16px">{logo("hgw-horizontal-reversed.svg", 190)}<span style="flex:1"></span><span>Games</span><span>New</span><span>Multiplayer</span><span>Offline</span>'
       f'{ext_btn("Sign in", VOLT[300], VIOLET[900], VIOLET[900], size=15)}</div>'
       f'<div style="position:absolute;left:50px;top:105px">{sticker(["YOUR NEXT", "FAVOURITE", "GAME."], size=100, style="white", width=500, stagger=0.15)}</div>'
       f'<div style="position:absolute;left:56px;bottom:56px;display:flex;gap:18px;align-items:center">{ext_btn("Start playing", VOLT[300], VIOLET[900], VIOLET[900])}<span style="color:#fffd;font-size:16px">3,000+ free games. No downloads.</span></div>'
       f'<div style="position:absolute;right:120px;top:120px;width:250px;height:310px;border-radius:84px;transform:rotate(-9deg);background:linear-gradient(160deg,#8fd3ff,#3b7bd8 60%,#2a4fa0);border:6px solid {VIOLET[900]};box-shadow:16px 16px 0 {VIOLET[900]}"></div>'
       f'<div style="position:absolute;right:-20px;top:190px;width:250px;height:310px;border-radius:84px;transform:rotate(-9deg);background:linear-gradient(160deg,#ffcf7a,#ff7a59 55%,#b83a6e);border:6px solid {VIOLET[900]};box-shadow:16px 16px 0 {VIOLET[900]}"></div>'
       f'<div style="position:absolute;right:250px;top:96px">{badge("NEW", "volt", -8, 44)}</div></div></div>')

appicon = (f'<div class="grid" style="grid-template-columns:1fr 1.2fr 1fr;gap:16px">'
           f'<div class="card" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;height:360px">'
           f'<div style="display:flex;gap:26px;align-items:flex-end">'
           + "".join(f'<div style="width:{s}px;height:{s}px;border-radius:{s * .23}px;background:{G["Volt Glow"]};display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px #0002">{logo("hgw-symbol-primary.svg", s * .78)}</div>' for s in (140, 88, 56))
           + f'</div><div class="cap" style="text-align:center">App icon · symbol on Volt Glow, 78% of the tile</div></div>'
           f'<div class="card" style="height:360px;background:{G["Night Arcade"]};display:flex;align-items:center;justify-content:center">'
           f'<div style="display:grid;grid-template-columns:repeat(4,72px);gap:22px 26px">'
           + "".join(f'<div style="text-align:center"><div style="width:72px;height:72px;border-radius:17px;background:{b};display:flex;align-items:center;justify-content:center">{v}</div><div style="color:#fff;font-size:11px;margin-top:5px">{n}</div></div>'
                     for b, v, n in [("#2e7d32", "", "Phone"), ("#1e88e5", "", "Mail"), (G["Volt Glow"], logo("hgw-symbol-primary.svg", 56), "Happy Gaming"), ("#fbc02d", "", "Notes"),
                                     ("#e53935", "", "Music"), ("#455a64", "", "Settings"), ("#8e24aa", "", "Podcasts"), ("#00897b", "", "Maps")])
           + f'</div></div><div class="card" style="height:360px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;background:{VIOLET[50]}">'
           f'<div style="position:relative;width:240px;height:210px">'
           f'<div style="position:absolute;inset:0;border-radius:40px 40px 60px 60px;background:{VIOLET[700]}"></div>'
           f'<div style="position:absolute;left:70px;top:40px">{logo("hgw-symbol-mono-white.svg", 100)}</div>'
           f'<div style="position:absolute;left:-14px;bottom:-6px;width:268px;height:40px;border-radius:20px;background:{VIOLET[800]}"></div></div>'
           f'<div class="cap" style="text-align:center">Cap · one-colour white symbol embroidered on Happy Violet</div></div></div>')

apps = page(
    "Happy Gaming World · Applications", "Brand book · 06 · Applications", "In the world",
    "The system at work: the same keyline, extrusion, lean, colours and type, from a 56 px app icon to a 12-metre billboard. "
    "Placeholder art stands in for real game screenshots.",
    f'<h2><small>01</small>App store screenshots</h2><div style="display:flex;justify-content:space-between">{stores}</div>'
    f'<h2><small>02</small>Out of home</h2>{billboard}'
    f'<h2><small>03</small>Website hero</h2>{web}'
    f'<h2><small>04</small>Social</h2>{socials}'
    f'<h2><small>05</small>App icon & merch</h2>{appicon}', "06")
open(os.path.join(OUT, "04-applications.html"), "w").write(apps)
print("ok")
