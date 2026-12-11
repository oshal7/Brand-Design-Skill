#!/usr/bin/env python3
"""Colour, gradient & style direction board for Happy Gaming World (concept A · Pip).

Writes direction/style-board.html (self-contained, font embedded). Screenshot it with Playwright for a PNG.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "direction")
os.makedirs(OUT, exist_ok=True)
FONT = base64.b64encode(open(os.path.join(HERE, "HostGrotesk.woff2"), "rb").read()).decode()

BODY = ("M84 52 H172 C208 52 236 80 236 116 C236 150 236 176 230 196 C224 218 206 228 190 226 "
        "C174 224 164 210 156 194 C150 184 142 180 128 180 C114 180 106 184 100 194 C92 210 82 224 66 226 "
        "C50 228 32 218 26 196 C20 176 20 150 20 116 C20 80 48 52 84 52 Z")
CABLE = "M128 60 C128 38 128 28 140 20 C152 12 168 16 170 30 C172 42 160 48 152 42"

_uid = [0]


def pip(mood="happy", shaded=True, body="#5B2EFF", plate="#FFFFFF", eye="#2A0E8F", size=200, hi="#8E6BFF", lo="#3415C4"):
    """Pip in colour. `shaded` = soft-3D gradient rendering (hero/illustration use only, never the logo)."""
    _uid[0] += 1
    u = _uid[0]
    defs = ""
    fill = body
    pfill = plate
    if shaded:
        defs = (f'<defs><radialGradient id="b{u}" cx="35%" cy="28%" r="80%">'
                f'<stop offset="0" stop-color="{hi}"/><stop offset=".55" stop-color="{body}"/>'
                f'<stop offset="1" stop-color="{lo}"/></radialGradient>'
                f'<radialGradient id="p{u}" cx="40%" cy="30%" r="75%">'
                f'<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E6E0FF"/></radialGradient></defs>')
        fill, pfill = f"url(#b{u})", f"url(#p{u})"
    eyes = {
        "happy": (f'<rect x="68" y="120" width="52" height="18" rx="6"/><rect x="85" y="103" width="18" height="52" rx="6"/>'
                  f'<circle cx="164" cy="129" r="21"/>'),
        "wink": (f'<rect x="68" y="120" width="52" height="18" rx="6"/><rect x="85" y="103" width="18" height="52" rx="6"/>'
                 f'<path d="M146 136 Q164 116 182 136" fill="none" stroke="{eye}" stroke-width="12" stroke-linecap="round"/>'),
        "joy": (f'<path d="M70 138 Q94 112 118 138" fill="none" stroke="{eye}" stroke-width="12" stroke-linecap="round"/>'
                f'<path d="M146 138 Q164 112 182 138" fill="none" stroke="{eye}" stroke-width="12" stroke-linecap="round"/>'),
        "focus": (f'<rect x="66" y="124" width="54" height="16" rx="8"/><rect x="140" y="124" width="50" height="16" rx="8"/>'
                  f'<path d="M64 108 L118 118" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>'
                  f'<path d="M192 108 L140 118" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>'),
        "wow": (f'<circle cx="94" cy="129" r="20"/><circle cx="164" cy="129" r="20"/>'
                f'<circle cx="100" cy="122" r="6" fill="#fff"/><circle cx="170" cy="122" r="6" fill="#fff"/>'),
    }[mood]
    return (f'<svg viewBox="0 0 256 256" width="{size}" height="{size}">{defs}'
            f'<path d="{CABLE}" fill="none" stroke="{body}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="{BODY}" fill="{fill}"/>'
            f'<rect x="48" y="80" width="160" height="96" rx="48" fill="{pfill}"/>'
            f'<g fill="{eye}">{eyes}</g></svg>')


PALETTE = [
    ("Joy Violet", "#5B2EFF", "Primary. Logo, CTAs, headlines on lime.", "#FFFFFF"),
    ("Deep Violet", "#2A0E8F", "Ink on light; shadows; Pip's eyes.", "#FFFFFF"),
    ("Volt Lime", "#C6F432", "Signature surface. Never as text on white.", "#1A0B5C"),
    ("Lilac", "#B9A6FF", "Soft tint for cards, tags, illustration.", "#1A0B5C"),
    ("Mint", "#BDF4E6", "Calm secondary surface (onboarding, help).", "#1A0B5C"),
    ("Night", "#0F0B24", "Dark mode base; game tiles sit on it.", "#FFFFFF"),
    ("Cloud", "#F6F4FF", "Light mode base. Violet-tinted white.", "#1A0B5C"),
]

GRADIENTS = [
    ("Hyperspace", "radial-gradient(120% 120% at 20% 10%, #8E6BFF 0%, #5B2EFF 45%, #2A0E8F 100%)",
     "Hero backgrounds, app icon tile, splash."),
    ("Volt Glow", "radial-gradient(110% 90% at 50% 0%, #EEFF8A 0%, #C6F432 55%, #9FD61C 100%)",
     "Campaign posters, store screenshots."),
    ("Level Up", "linear-gradient(135deg, #5B2EFF 0%, #8B3DFF 55%, #D35BFF 100%)",
     "Accents only: progress, rewards, XP bars."),
    ("Night Arcade", "radial-gradient(90% 70% at 50% 0%, #2B1A73 0%, #0F0B24 70%)",
     "Dark UI canvas behind game artwork."),
]

LIME = dict(body="#C6F432", hi="#EEFF8A", lo="#8FC414")

posters = [
    ("radial-gradient(110% 90% at 50% 0%, #EEFF8A 0%, #C6F432 55%, #9FD61C 100%)", "#5B2EFF",
     "PRESS START<br>ON A GOOD<br>MOOD.", "happy"),
    ("radial-gradient(120% 120% at 20% 10%, #8E6BFF 0%, #5B2EFF 45%, #2A0E8F 100%)", "#FFFFFF",
     "NO INSTALL.<br><span style='color:#C6F432'>JUST PLAY.</span>", "wow"),
    ("#0F0B24", "#C6F432", "ONE MORE<br>LEVEL.<br>PROMISE.", "focus"),
]

sw = "".join(
    f'<div class="sw" style="background:{h};color:{t}"><b>{n}</b><span>{h}</span><i>{d}</i></div>'
    for n, h, d, t in PALETTE)
gr = "".join(
    f'<div class="gr"><div class="gchip" style="background:{g}"></div><b>{n}</b><i>{d}</i></div>'
    for n, g, d in GRADIENTS)
moods = "".join(f'<div class="mood">{pip(m, size=150)}<span>{m}</span></div>'
                for m in ["happy", "wink", "joy", "focus", "wow"])
pst = "".join(
    f'<div class="poster" style="background:{bg}"><h3 style="color:{fg}">{txt}</h3>'
    f'<div class="pm">{pip(m, size=190, **(LIME if fg == "#FFFFFF" else {}))}</div>'
    f'<div class="plogo" style="color:{fg}">{pip(shaded=False, body=fg if fg != "#FFFFFF" else "#FFFFFF", plate="#5B2EFF" if fg == "#FFFFFF" else "#FFFFFF", eye=fg if fg != "#FFFFFF" else "#FFFFFF", size=34)}'
    f'<span>HAPPY<br>GAMING<br>WORLD</span></div></div>'
    for bg, fg, txt, m in posters)

html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Happy Gaming World — style direction</title>
<style>
@font-face{{font-family:HG;src:url(data:font/woff2;base64,{FONT}) format('woff2');font-weight:300 800}}
*{{box-sizing:border-box;margin:0}}
body{{font-family:HG,sans-serif;background:#F6F4FF;color:#0F0B24;width:1600px;padding:64px}}
h1{{font-weight:800;font-size:64px;letter-spacing:-.03em;line-height:.95}}
h2{{font-weight:700;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:#5B2EFF;margin:56px 0 18px}}
.lead{{font-weight:450;font-size:20px;color:#4a4566;max-width:900px;margin-top:16px;line-height:1.4}}
.hero{{display:grid;grid-template-columns:1.25fr 1fr;gap:24px;margin-top:40px}}
.card{{border-radius:36px;padding:40px;position:relative;overflow:hidden}}
.lock{{display:flex;align-items:center;gap:22px}}
.lock span{{font-weight:800;font-size:44px;line-height:.92;letter-spacing:-.02em}}
.row{{display:grid;grid-template-columns:repeat(7,1fr);gap:12px}}
.sw{{border-radius:24px;padding:18px;height:200px;display:flex;flex-direction:column;gap:4px;border:1px solid #0001}}
.sw b{{font-size:18px;font-weight:700}} .sw span{{font-size:14px;opacity:.85;font-feature-settings:'tnum'}}
.sw i{{font-style:normal;font-size:13px;margin-top:auto;opacity:.85;line-height:1.3}}
.grs{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.gchip{{height:170px;border-radius:28px;margin-bottom:12px}}
.gr b{{font-size:18px;font-weight:700;display:block}} .gr i{{font-style:normal;font-size:14px;color:#4a4566}}
.moods{{display:flex;gap:16px}}
.mood{{background:#C6F432;border-radius:28px;padding:18px 18px 12px;display:flex;flex-direction:column;align-items:center}}
.mood span{{font-weight:600;font-size:14px;color:#2A0E8F;text-transform:uppercase;letter-spacing:.1em}}
.posters{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}}
.poster{{height:620px;border-radius:32px;padding:40px;position:relative;overflow:hidden}}
.poster h3{{font-weight:800;font-size:68px;line-height:.9;letter-spacing:-.035em}}
.pm{{position:absolute;right:30px;bottom:70px}}
.plogo{{position:absolute;left:40px;bottom:34px;display:flex;align-items:center;gap:8px}}
.plogo span{{font-weight:800;font-size:11px;line-height:.95}}
.type{{display:grid;grid-template-columns:1.3fr 1fr;gap:24px}}
.spec{{background:#fff;border-radius:32px;padding:36px}}
.d1{{font-weight:800;font-size:96px;letter-spacing:-.04em;line-height:.88;color:#5B2EFF}}
.d2{{font-weight:560;font-size:30px;letter-spacing:-.01em;margin-top:18px}}
.d3{{font-weight:430;font-size:18px;line-height:1.5;color:#4a4566;margin-top:10px}}
.tl{{font-size:15px;line-height:2;color:#4a4566}} .tl b{{color:#0F0B24}}
.ui{{display:flex;gap:12px;margin-top:22px;align-items:center}}
.btn{{font-weight:700;font-size:18px;padding:16px 28px;border-radius:999px}}
.chip{{font-weight:600;font-size:14px;padding:8px 14px;border-radius:999px;background:#E9E3FF;color:#2A0E8F}}
.rules{{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}}
.rule{{background:#fff;border-radius:24px;padding:22px;font-size:15px;line-height:1.45;color:#4a4566}}
.rule b{{display:block;color:#0F0B24;font-size:17px;margin-bottom:6px}}
</style></head><body>
<h1>Happy Gaming World<br><span style="color:#5B2EFF">Style direction · v1</span></h1>
<p class="lead">Built on concept A (Pip). Two-colour core — Joy Violet on Volt Lime — with a disciplined gradient
system and one typeface, Host Grotesk. Playful in character, precise in execution.</p>

<div class="hero">
  <div class="card" style="background:radial-gradient(120% 120% at 20% 10%, #8E6BFF 0%, #5B2EFF 45%, #2A0E8F 100%);height:420px">
    <div class="lock" style="color:#fff">{pip(shaded=False, body="#FFFFFF", plate="#5B2EFF", eye="#FFFFFF", size=150)}
      <span>HAPPY<br>GAMING<br>WORLD</span></div>
    <p style="position:absolute;left:40px;bottom:36px;color:#fff;opacity:.8;font-size:15px">Primary lockup · reversed on Hyperspace</p>
  </div>
  <div class="card" style="background:radial-gradient(110% 90% at 50% 0%, #EEFF8A 0%, #C6F432 55%, #9FD61C 100%);height:420px;display:flex;align-items:center;justify-content:center">
    {pip(size=300)}
    <p style="position:absolute;left:40px;bottom:36px;color:#2A0E8F;font-size:15px">Pip · soft-3D hero rendering on Volt Glow</p>
  </div>
</div>

<h2>Colour</h2><div class="row">{sw}</div>
<h2>Gradients — four, named, never improvised</h2><div class="grs">{gr}</div>
<h2>Pip's expressions — the controls change, the silhouette never does</h2><div class="moods">{moods}</div>
<h2>Campaign</h2><div class="posters">{pst}</div>
<h2>Typography — Host Grotesk only</h2>
<div class="type"><div class="spec">
  <div class="d1">PLAY<br>SOMETHING<br>NEW TODAY.</div>
  <div class="d2">3,000+ free games. No downloads, no waiting.</div>
  <div class="d3">Jump straight into puzzles, racers and party games on any device — your progress follows you.</div>
  <div class="ui"><span class="btn" style="background:#5B2EFF;color:#fff">Start playing</span>
  <span class="btn" style="background:#C6F432;color:#1A0B5C">Surprise me</span>
  <span class="chip">Puzzle</span><span class="chip">Racing</span><span class="chip">2 Player</span></div>
</div><div class="spec tl">
  <b>Display</b> — 800 · caps · −3.5% tracking · 0.9 leading<br>
  <b>Headline</b> — 700 · sentence case · −2%<br>
  <b>Title / UI</b> — 560 · sentence case · −1%<br>
  <b>Body</b> — 430 · 1.5 leading<br>
  <b>Label</b> — 600 · caps · +14% tracking<br><br>
  Wordmark is set in 800 caps, stacked three lines, outlined to paths — never retyped.
</div></div>

<h2>Rules that keep it senior, not childish</h2>
<div class="rules">
 <div class="rule"><b>Flat logo, dimensional mascot</b>The logo is always flat (1 or 2 colours). Gradient/3D shading lives only in illustration and hero art.</div>
 <div class="rule"><b>Two colours lead</b>Every layout is violet + lime, or violet + white. Lilac, mint and Level Up are supporting, never leading.</div>
 <div class="rule"><b>One loud thing per layout</b>Either a giant headline or a giant Pip — not both fighting. Generous margins, strict grid.</div>
 <div class="rule"><b>Pip on violet turns lime</b>Pip is violet by default; on Joy Violet or Hyperspace it switches to Volt Lime so it never disappears.</div>
 <div class="rule"><b>Contrast first</b>Violet on lime 5.0:1 · white on violet 6.4:1 · lime text only on Night or Deep Violet.</div>
</div>
</body></html>"""

with open(os.path.join(OUT, "style-board.html"), "w") as fh:
    fh.write(html)
print("wrote", os.path.join(OUT, "style-board.html"))
