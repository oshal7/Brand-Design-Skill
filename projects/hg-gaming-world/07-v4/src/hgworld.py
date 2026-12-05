"""HG World: short-name lockups, mark level and upright beside the name. No tilted or rising type."""
import sys; sys.path.insert(0, '.')
from explore import inst, lock, layers, width_of
from svgutil import geom_svg
from board_lib import page
T = -0.012; PHI = (1 + 5 ** .5) / 2
C = 500                        # cap = H/2 unless the row is about size
C2 = 1000 / 2.42
H = lambda w, wd=100: inst("HubotSans", wght=w, wdth=wd)
MM = lambda w, wd=87.5: inst("MartianMono", wght=w, wdth=wd)
BI = lambda w: inst("Bitter", wght=w)
one = lambda p, t="HG World", tr=T, cap=C: dict(lines=[(t, p, tr)], cap=cap)
seg = lambda *s, cap=C, sp=0.28: dict(lines=[([x for x in s], None, sp)], cap=cap)   # mixed faces on one line

def stack(top, tp, sub, sp, cap=C2 * 1.3, tr=0.12, adv=None):
    """Big word over a smaller line scaled to the same width."""
    w = width_of(top, tp, cap, T); sc = w / width_of(sub, sp, cap, tr)
    return dict(lines=[(top, tp, T), (sub, sp, tr, sc, adv if adv else 0.24 + sc * 1.0 + 0.2)], cap=cap)

ROWS = [
 ("1 · One face, title case", "“HG World” set straight in a single face, the cleanest form. Same faces as the full-name directions so the short and long forms stay one family.", [
   ("Hubot Sans 600, width 76 (A)", one(H(600, 76))),
   ("Hubot Sans 560", one(H(560))),
   ("Barlow Semi Condensed SemiBold", one(inst("BarlowSC-600"))),
   ("Instrument Sans 600, width 80", one(inst("InstrumentSansW", wght=600, wdth=80))),
   ("Familjen Grotesk 600", one(inst("FamiljenGrotesk", wght=600))),
   ("Bitter 600 (C)", one(BI(600))),
   ("Zilla Slab SemiBold", one(inst("ZillaSlab-SemiBold"))),
   ("Saira 580, width 80", one(inst("Saira", wght=580, wdth=80)))]),
 ("2 · Capitals", "HG is already an acronym, so all caps keeps it consistent: one height, a plaque-like block that sits square beside the two blocks.", [
   ("Hubot Sans 600, width 76", one(H(600, 76), "HG WORLD", 0.02)),
   ("Hubot Sans 560, width 100", one(H(560), "HG WORLD", 0.03)),
   ("Martian Mono 500 (D), word space tightened", seg(("HG", MM(500), 0.0, 1), ("WORLD", MM(500), 0.0, 1), sp=0.32)),
   ("Bitter 600", one(BI(600), "HG WORLD", 0.03))]),
 ("3 · HG strong, World light", "The mark's own contrast (heavy depth, hairline face) in weight: HG carries the identity, World is the setting around it. Reads as one word, no space needed.", [
   ("Hubot w76: HG 760 + World 300", seg(("HG", H(760, 76), T, 1), ("World", H(300, 76), T, 1))),
   ("Hubot w76: HG 760 + World 300, closed up", seg(("HG", H(760, 76), T, 1), ("World", H(300, 76), T, 1), sp=0.06)),
   ("Hubot: HG 720 + World 320", seg(("HG", H(720), T, 1), ("World", H(320), T, 1), sp=0.06)),
   ("Bitter: HG 700 + World 300", seg(("HG", BI(700), T, 1), ("World", BI(300), T, 1), sp=0.08))]),
 ("4 · Two voices", "HG as the model code, World as the name: the hardware specialist and the friendly word side by side, or stacked with one width.", [
   ("Martian Mono HG + Hubot w76 World", seg(("HG", MM(600), 0.0, 1), ("World", H(600, 76), T, 1), sp=0.22)),
   ("Hubot w76 HG + Martian Mono WORLD", seg(("HG", H(700, 76), T, 1), ("WORLD", MM(500), 0.1, 0.62), sp=0.2)),
   ("Stacked: HG over WORLD, one width", stack("HG", H(700, 76), "WORLD", MM(500), cap=560)),
   ("Stacked: Bitter HG over mono WORLD", stack("HG", BI(700), "WORLD", MM(500), cap=560))]),
 ("5 · Stacked short form", "HG on top of World, aligned left, so the type block is square and as tall as the mark: for app icons' neighbours, social avatars, packaging.", [
   ("Hubot Sans 600, width 76", dict(lines=[("HG", H(600, 76), T), ("World", H(600, 76), T)], cap=C2)),
   ("Hubot w76: HG 760 / World 400", dict(lines=[("HG", H(760, 76), T), ("World", H(400, 76), T)], cap=C2)),
   ("Bitter 600", dict(lines=[("HG", BI(600), T), ("World", BI(600), T)], cap=C2)),
   ("Martian Mono 500, caps", dict(lines=[("HG", MM(500), 0.0), ("WORLD", MM(500), 0.0)], cap=C2))]),
 ("6 · Size relation to the mark", "How big HG World sits next to the blocks, from proportions of the mark itself. Hubot 600 width 76 throughout.", [
   ("Cap = R = H/φ² (0.38 H): quiet", one(H(600, 76), cap=1000 / PHI ** 2)),
   ("Cap = H/2: balanced (recommended)", one(H(600, 76), cap=500)),
   ("Cap = H/φ (0.62 H): name-led", one(H(620, 76), cap=1000 / PHI)),
   ("Cap = H/φ, caps", one(H(620, 76), "HG WORLD", 0.02, cap=1000 / PHI))]),
]
SMALL = [("1 · Hubot w76 600", one(H(600, 76))), ("3 · HG 760 + World 300", seg(("HG", H(760, 76), T, 1), ("World", H(300, 76), T, 1), sp=0.06))
         , ("1 · Bitter 600", one(BI(600))), ("2 · Martian Mono caps", seg(("HG", MM(500), 0.0, 1), ("WORLD", MM(500), 0.0, 1), sp=0.32))]

def card(lab, svg, h=150):
    return f"<div class=card style='margin:0;padding:20px'><div class=note style='margin-bottom:12px'>{lab}</div><div style='height:{h}px;display:flex;align-items:center;justify-content:center'>{svg}</div></div>"
fit = lambda s, h: s.replace('<svg ', f'<svg style="max-height:{h}px;max-width:100%" ', 1)

if __name__ == "__main__":
    b = "<h1>HG World: the short name beside the mark</h1><p class=lede>Mark unchanged, always level, name upright beside it: no rising or tilted type. Gap = W/2, name centred on the mark's optical centre. Black only.</p>"
    for title, idea, exs in ROWS:
        b += f"<h2 style='margin-bottom:4px'>{title}</h2><p class=note style='font-size:15px;margin:0 0 12px;max-width:1400px'>{idea}</p><div style='display:grid;grid-template-columns:repeat(4,1fr);gap:12px'>"
        for lab, kw in exs: b += card(lab, fit(geom_svg(layers(lock(**kw)), pad=0, w=380), 150))
        b += "</div>"
    b += "<h2 style='margin-bottom:4px'>7 · Real sizes</h2><p class=note style='font-size:15px;margin:0 0 12px'>56, 32 and 20 px tall, as in a site header, an app bar and a favicon-row.</p>"
    for lab, kw in SMALL:
        L = layers(lock(**kw))
        b += f"<div class=card style='margin:0 0 8px;padding:16px 20px;display:flex;align-items:center'><div class=note style='width:220px'>{lab}</div>" + "".join(f"<div style='margin-right:64px'>{geom_svg(L, pad=0, h=h)}</div>" for h in (56, 32, 20)) + "</div>"
    # on dark: mark in two-colour on dark (ink white, face dark)
    b += "<h2 style='margin-bottom:12px'>8 · On dark</h2><div style='display:grid;grid-template-columns:repeat(3,1fr);gap:12px'>"
    for lab, kw in SMALL[:3]:
        b += f"<div class=card style='margin:0;padding:28px;background:#0B0B0F'>{fit(geom_svg(layers(lock(**kw), ink='#FFFFFF', face='#0B0B0F', text='#FFFFFF'), pad=0, w=380), 120)}</div>"
    b += "</div>"
    open(sys.argv[1], "w").write(page(b, width=1800))
