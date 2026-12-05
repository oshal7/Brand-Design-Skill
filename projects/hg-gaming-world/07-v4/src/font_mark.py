"""Board: tuning the mark to the type (Host Grotesk 560, Hubot Sans 560). Single-property iterations, then families."""
import sys; sys.path.insert(0, '.')
from mark5 import parts
from explore import inst, lock
from svgutil import geom_svg
from board_lib import page
T = -0.012; C2 = 1000 / 2.42
HOST = inst("HostGrotesk", wght=560); HUB = inst("HubotSans", wght=560, wdth=100)
INK, FACE = "#0B0B0F", "#FFFFFF"
def mlayers(q, ink=INK, face=FACE): return [(q["depth"], ink), (q["line"], ink), (q["face"], face), (q["ctrl"], ink)]
_cache = {}
def mk(o):
    k = repr(sorted(o.items()))
    if k not in _cache: _cache[k] = parts(**o)
    return _cache[k]
def mark_svg(o, w=230): return geom_svg(mlayers(mk(o)), pad=4, w=w)
TXT = {}
def text(font, lines, cap):
    k = (font, tuple(lines), cap)
    if k not in TXT: TXT[k] = lock(lines=[(t, font, T) for t in lines], cap=cap)["text"]
    return TXT[k]
def lockup_svg(o, font, lines=("Happy", "Gaming World"), cap=C2, h=None, w=None):
    return geom_svg(mlayers(mk(o)) + [(text(font, lines, cap), INK)], pad=0, h=h, w=w)
fit = lambda s, h: s.replace('<svg ', f'<svg style="max-height:{h}px;max-width:100%" ', 1)

# Host Grotesk 560 / Hubot Sans 560 measured at the two-line lockup (cap = H/2.42)
HOST_STEM, HUB_STEM, HOST_BAR, HUB_BAR = 69, 75, 55, 63
SINGLE = [
 ("A · Buttons", "Both faces draw their i-dot and full stop as a square the width of a stem. The round buttons are the one element neither font has.", [
   ("v4: round dots", {}),
   ("Square dots (the i-dot)", dict(dot_shape="square")),
   ("Squircle dots", dict(dot_shape="squircle", dot_n=4)),
   ("Diamond dots (point to the centre)", dict(dot_shape="diamond")),
   ("Square dots, ring n 2.8 (Hubot counter)", dict(dot_shape="square", ring_n=2.8)),
   ("Squircle dots, ring n 2.8", dict(dot_shape="squircle", dot_n=4, ring_n=2.8))]),
 ("B · Terminals", "Every curved stroke in both faces (C, G, a, e, s, ?) ends on a flat horizontal or vertical cut, never an angled one. The hook and smile are the mark's two curved strokes.", [
   ("v4: radial cuts (31.7°, 45°)", {}),
   ("Both horizontal (G, C)", dict(hook_term="horizontal", smile_term="horizontal")),
   ("Both vertical", dict(hook_term="vertical", smile_term="vertical")),
   ("Hook horizontal, smile vertical (G + e)", dict(hook_term="horizontal", smile_term="vertical")),
   ("Hook vertical, smile horizontal", dict(hook_term="vertical", smile_term="horizontal")),
   ("Hook horizontal only", dict(hook_term="horizontal"))]),
 ("C · Curves", "Host Grotesk's bowls are near-circular (superellipse n ≈ 2.1); Hubot Sans's are rounded squares (n ≈ 2.4 outside, 2.8 inside). The same exponent can drive the grip corners and the arcs.", [
   ("v4: circles (n 2, = Host)", {}),
   ("Grip corners n 2.4", dict(corner_n=2.4)),
   ("Arcs n 2.4", dict(arc_n=2.4)),
   ("Corners + arcs n 2.4 (Hubot bowl)", dict(corner_n=2.4, arc_n=2.4)),
   ("Corners + arcs n 2.8 (Hubot counter)", dict(corner_n=2.8, arc_n=2.8)),
   ("Smile only squared, n 3 (Hubot j/y tail)", dict(smile_n=3.0))]),
 ("D · D-pad", "The D-pad is already the most typographic part: straight stems, square ends. Its arms can take the font's stem and its joins the font's ink traps.", [
   ("v4: plus with X slits", {}),
   ("Plain plus", dict(dpad="plain")),
   ("Ink traps (Hubot joins)", dict(dpad="notch")),
   ("Four arrows, square ends", dict(dpad="split")),
   ("Arm = 2 Hubot stems (150)", dict(dpad_arm=2 * HUB_STEM)),
   ("Arm 2 stems, corners r 10", dict(dpad_arm=2 * HUB_STEM, dpad_r=10))]),
 ("E · Weights", "The mark's thin strokes against the type's stems: the smile, the outline. At the primary lockup the Host stem is 69 and its horizontal bar 55 (H = 1000).", [
   ("v4: smile 40, outline 20", {}),
   ("Smile = Host bar (55)", dict(smile_t=HOST_BAR)),
   ("Smile = Host stem (69)", dict(smile_t=HOST_STEM)),
   ("Smile = Hubot bar (63)", dict(smile_t=HUB_BAR)),
   ("Outline 24 (sturdier small sizes)", dict(o=24)),
   ("Outline 17 (finer, more premium)", dict(o=17))]),
]
CORE = dict(dot_shape="square", hook_term="horizontal", smile_term="vertical")
FAMILIES = [
 ("0 · v4 as is", "Reference.", {}, None),
 ("1 · Shared core", "Only what both faces share: square i-dot buttons, flat terminals (hook horizontal like G, smile vertical like e). Works with either font.", CORE, None),
 ("2 · Host, light", "Core + smile at the Host bar weight, so the smile reads like a stroke of the wordmark.", dict(CORE, smile_t=HOST_BAR), HOST),
 ("3 · Host, full", "Light + plain plus at 2 Host stems: the D-pad becomes a typographic plus sign.", dict(CORE, smile_t=HOST_BAR, dpad="plain", dpad_arm=2 * HOST_STEM), HOST),
 ("4 · Hubot, light", "Core + the ring as a Hubot counter (n 2.8). Square buttons inside a rounded square, exactly Hubot's o.", dict(CORE, ring_n=2.8), HUB),
 ("5 · Hubot, full", "Light + grip corners and arcs at Hubot's bowl (n 2.4), ink-trap D-pad, smile at the Hubot bar.", dict(CORE, ring_n=2.8, corner_n=2.4, arc_n=2.4, dpad="notch", smile_t=HUB_BAR), HUB),
 ("6 · Hubot, squared", "Pushed to Hubot's counter everywhere (n 2.8), squared smile, arrows D-pad. Shown to find the limit.", dict(CORE, ring_n=2.8, corner_n=2.8, arc_n=2.8, smile_n=3.0, dpad="split", smile_t=HUB_BAR), HUB),
 ("7 · Hybrid", "Host's round curves for the blocks (the friendly, trusted side) + Hubot's square detail inside (precise hardware side): square dots in a rounded-square ring.", dict(CORE, ring_n=2.8, smile_t=HOST_BAR), HOST),
]
DNA = """<div class=card style='display:grid;grid-template-columns:repeat(4,1fr);gap:22px;font:400 14px/1.5 Inter'>
<div><b>Square dots</b><br>Both faces: i-dot and full stop are squares one stem wide (fill 1.00). The mark's buttons are round.</div>
<div><b>Flat terminals</b><br>C, G, a, e, s, ? all end on horizontal or vertical cuts. The mark's hook and smile end on 31.7° / 45° radial cuts.</div>
<div><b>Bowls</b><br>Host Grotesk: n ≈ 2.1 (circular, friendly). Hubot Sans: n ≈ 2.4 outer, 2.8 counter (rounded square, engineered).</div>
<div><b>Stems & contrast</b><br>Host stem 0.166 cap, bar 0.134 (contrast 0.81). Hubot 0.182 / 0.152 (0.83). Tails (j, y, t, J) turn square with a tight corner; Hubot adds ink-trap notches at joins.</div></div>"""

if __name__ == "__main__":
    b = "<h1>The mark, tuned to the type</h1><p class=lede>Host Grotesk 560 and Hubot Sans 560 measured, then each property applied to the mark one at a time, then combined into families. The idea, the two blocks, the tilt, the depth and every proportion stay as they are; only details change.</p>"
    b += "<h2>Font DNA (measured)</h2>" + DNA
    for title, idea, items in SINGLE:
        b += f"<h2 style='margin-bottom:4px'>{title}</h2><p class=note style='font-size:15px;margin:0 0 12px;max-width:1500px'>{idea}</p><div style='display:grid;grid-template-columns:repeat(6,1fr);gap:10px'>"
        for lab, o in items:
            b += f"<div class=card style='margin:0;padding:16px'><div style='height:200px;display:flex;align-items:center;justify-content:center'>{fit(mark_svg(o), 200)}</div><div class=note style='margin-top:8px'>{lab}</div></div>"
        b += "</div>"
    b += "<h2 style='margin-bottom:4px'>Families: combined, in the lockup</h2><p class=note style='font-size:15px;margin:0 0 12px'>Each family with its face (two-line and HG World), and at 40 px / 24 px.</p>"
    for title, idea, o, font in FAMILIES:
        fonts = [font] if font else [HOST, HUB]
        locks = "".join(f"<div style='height:150px;display:flex;align-items:center'>{fit(lockup_svg(o, f, w=420), 140)}</div>" for f in fonts[:1])
        hg = fit(lockup_svg(o, fonts[-1], ("HG World",), 500, w=300), 80)
        small = "".join(f"<span style='margin-right:28px'>{lockup_svg(o, fonts[0], ('HG World',), 500, h=hh)}</span>" for hh in (40, 24))
        fname = "Host Grotesk" if fonts[0] == HOST else "Hubot Sans"
        b += f"""<div class=card style='display:grid;grid-template-columns:260px 1.1fr 1.5fr 1fr;gap:24px;align-items:center;padding:20px 26px'>
          <div><div class=lab>{title}</div><div class=note style='margin-top:6px'>{idea}</div><div class=note style='margin-top:6px;color:#0B0B0F'>{fname}{' / Hubot Sans' if not font else ''}</div></div>
          <div style='display:flex;justify-content:center'>{fit(mark_svg(o, 260), 190)}</div><div>{locks}</div>
          <div><div style='height:90px;display:flex;align-items:center'>{hg}</div><div style='margin-top:10px'>{small}</div></div></div>"""
    # what changed: Hybrid vs v4
    from explore import tline
    from shapely.ops import unary_union
    o7 = FAMILIES[-1][2]; a, z = mk({}), mk(o7)
    darkA = unary_union([a["depth"], a["line"], a["ctrl"]]).difference(a["face"].difference(a["ctrl"])); darkZ = unary_union([z["depth"], z["line"], z["ctrl"]]).difference(z["face"].difference(z["ctrl"]))
    darkA = unary_union([a["depth"], a["line"]]).difference(a["face"]).union(a["ctrl"]); darkZ = unary_union([z["depth"], z["line"]]).difference(z["face"]).union(z["ctrl"])
    added, removed = darkZ.difference(darkA), darkA.difference(darkZ)
    ov = geom_svg([(unary_union([a["depth"], a["line"], a["face"]]), "#FFFFFF"), (darkA.intersection(darkZ), "#C9C9D2"), (added, "#FF5A1F"), (removed, "#2A7FFF")], pad=4, w=300)
    glyph = lambda f, t: geom_svg([(tline(f, t, 1000), INK)], pad=20, h=120)
    b += "<h2 style='margin-bottom:4px'>What changes, and where it comes from (family 7, Hybrid)</h2><p class=note style='font-size:15px;margin:0 0 12px'>Overlay: grey = unchanged ink, orange = ink added, blue = ink removed. Everything else in the mark is identical to v4.</p>"
    b += f"""<div class=card style='display:grid;grid-template-columns:1fr 1fr 1fr 1.6fr;gap:20px;align-items:center'>
      <div style='text-align:center'>{fit(mark_svg({}, 300), 230)}<div class=note>v4</div></div>
      <div style='text-align:center'>{fit(mark_svg(o7, 300), 230)}<div class=note>Hybrid</div></div>
      <div style='text-align:center'>{fit(ov, 230)}<div class=note>Overlay</div></div>
      <div style='display:grid;grid-template-columns:repeat(4,1fr);gap:10px;text-align:center'>
        <div>{glyph(HOST, "G")}<div class=note>Host G: flat terminal → hook cut horizontal</div></div>
        <div>{glyph(HOST, "e")}<div class=note>Host e: flat end → smile cut vertical, at bar weight</div></div>
        <div>{glyph(HOST, "i")}<div class=note>i-dot square → buttons</div></div>
        <div>{glyph(HUB, "o")}<div class=note>Hubot o counter (n 2.8) → ring</div></div></div></div>"""
    open(sys.argv[1], "w").write(page(b, width=1800))
