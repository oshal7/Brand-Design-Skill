"""Round 2: refine the shortlisted type-play directions; real-size checks."""
import sys; sys.path.insert(0, '.')
from explore import inst, lock, layers, fit_tracking, width_of
from svgutil import geom_svg
from board_lib import page
C2, C1 = 1000/2.42, 400
T = -0.012
H = lambda w, wd=100: inst("HubotSans", wght=w, wdth=wd)
MM = lambda w, wd=87.5: inst("MartianMono", wght=w, wdth=wd)
two = lambda a, b, p, q=None: [(a, p, T), (b, q or p, T)]

def voices(word, wp, sub, sp, cap=C2*1.25, scale=0.36, lead=1.62):
    """Big warm word + small caps line justified to its width."""
    w = width_of(word, wp, cap, T)
    tr = fit_tracking(sub, sp, cap*scale, w)
    return dict(lines=[(word, wp, T), (sub, sp, tr, scale, lead*0+0.36*0+lead*0.36+0.32*1)], cap=cap)
# baseline advance (in big caps) = descender clearance (~0.32) + small cap (0.36) + gap; tuned visually below
def voices2(word, wp, sub, sp, cap=C2*1.3, tr=0.12, adv=0.86):
    """Second line set at fixed tracking, scaled so it is exactly as wide as the big word."""
    w = width_of(word, wp, cap, T); scale = w / width_of(sub, sp, cap, tr)
    return dict(lines=[(word, wp, T), (sub, sp, tr, scale, adv)], cap=cap)

ROWS = [
 ("A · Built to size", "Condensed grotesk whose bowls share the block's 0.65 proportion. Upright and calm next to the tilted mark; reads engineered without shouting. Weight sits between the hairline and the depth.", [
   ("Hubot Sans 560, width 76", dict(lines=two("Happy", "Gaming World", H(560, 76)), cap=C2)),
   ("Barlow Semi Condensed SemiBold", dict(lines=two("Happy", "Gaming World", inst("BarlowSC-600")), cap=C2)),
   ("Instrument Sans 600, width 80", dict(lines=two("Happy", "Gaming World", inst("InstrumentSansW", wght=600, wdth=80)), cap=C2)),
   ("Saira 560, width 74", dict(lines=two("Happy", "Gaming World", inst("Saira", wght=560, wdth=74)), cap=C2))],
   ("Happy Gaming World", H(560, 76))),
 ("B · Two voices", "The brand promise in two registers: a warm, big “Happy” (the trusted advisor) over “GAMING WORLD” in small monospace capitals, tracked to the exact same width (the hardware specialist). Hierarchy, not decoration.", [
   ("Hubot 600 w76 + Martian Mono 500", voices2("Happy", H(600, 76), "GAMING WORLD", MM(500))),
   ("Bitter 600 + Martian Mono 500", voices2("Happy", inst("Bitter", wght=600), "GAMING WORLD", MM(500))),
   ("Familjen 600 + Chivo Mono 500", voices2("Happy", inst("FamiljenGrotesk", wght=600), "GAMING WORLD", inst("ChivoMono", wght=500))),
   ("Hubot 600 w76, same face, caps 560", voices2("Happy", H(600, 76), "GAMING WORLD", H(560, 100)))],
   ([("Happy", H(600, 76), T, 1), ("GAMING WORLD", MM(500), 0.1, 0.6)], None)),
 ("C · Sturdy slab", "Square serifs read built-to-last and honest, and nobody in gaming retail uses them: instant distinction. Warmer than a grotesk without becoming casual.", [
   ("Bitter 560", dict(lines=two("Happy", "Gaming World", inst("Bitter", wght=560)), cap=C2)),
   ("Bitter 640", dict(lines=two("Happy", "Gaming World", inst("Bitter", wght=640)), cap=C2)),
   ("Zilla Slab SemiBold", dict(lines=two("Happy", "Gaming World", inst("ZillaSlab-SemiBold")), cap=C2)),
   ("Rokkitt 640", dict(lines=two("Happy", "Gaming World", inst("Rokkitt", wght=640)), cap=C2))],
   ("Happy Gaming World", inst("Bitter", wght=600))),
 ("D · Spec plate", "All-monospace capitals, like a serial plate on good hardware. Most ‘specialist’, least ‘friendly’; the mark has to supply all the warmth.", [
   ("Martian Mono 500, width 87.5", dict(lines=[(w, MM(500), 0.0) for w in ("HAPPY", "GAMING", "WORLD")], cap=1250/3.84)),
   ("Martian Mono 600, width 75", dict(lines=[(w, MM(600, 75), 0.0) for w in ("HAPPY", "GAMING", "WORLD")], cap=1250/3.84)),
   ("Martian Mono 500, two lines", dict(lines=[("HAPPY", MM(500), 0.0), ("GAMING WORLD", MM(500), 0.0)], cap=C2*0.9)),
   ("Chivo Mono 560, two lines", dict(lines=[("HAPPY", inst("ChivoMono", wght=560), 0.0), ("GAMING WORLD", inst("ChivoMono", wght=560), 0.0)], cap=C2*0.9))],
   ("HAPPY GAMING WORLD", MM(500))),
 ("E · Face & depth", "The mark’s own contrast, hairline face against heavy depth, carried into weight: one word light, one heavy, in the condensed cut so it stays compact.", [
   ("Hubot w76: Happy 300 / Gaming World 720", dict(lines=two("Happy", "Gaming World", H(300, 76), H(720, 76)), cap=C2)),
   ("Hubot w76: Happy 720 / Gaming World 300", dict(lines=two("Happy", "Gaming World", H(720, 76), H(300, 76)), cap=C2)),
   ("Bitter: Happy 700 / Gaming World 300", dict(lines=two("Happy", "Gaming World", inst("Bitter", wght=700), inst("Bitter", wght=300)), cap=C2)),
   ("Short form: HG 760 / World 300", dict(lines=[([("HG", H(760, 76), T, 1), ("World", H(300, 76), T, 1)], None, 0.28)], cap=C1)) ],
   None),
]

def card(lab, svg, h=170):
    return f"<div class=card style='margin:0;padding:20px'><div class=note style='margin-bottom:12px'>{lab}</div><div style='height:{h}px;display:flex;align-items:center'>{svg}</div></div>"
def fit(svg, h): return svg.replace('<svg ', f'<svg style="max-height:{h}px;max-width:100%" ', 1)

if __name__ == "__main__":
    b = "<h1>Type play, round 2: five directions refined</h1><p class=lede>Grip corners are gone. Every lockup keeps the mark untouched and changes only the relationship of the name to it. Black only; the bottom strip in each row is the one-line lockup at real header sizes (56, 32, 20 px).</p>"
    for title, idea, exs, one in ROWS:
        b += f"<h2 style='margin-bottom:4px'>{title}</h2><p class=note style='font-size:15px;margin:0 0 12px;max-width:1400px'>{idea}</p><div style='display:grid;grid-template-columns:repeat(4,1fr);gap:12px'>"
        for lab, kw in exs:
            b += card(lab, fit(geom_svg(layers(lock(**kw)), pad=0, w=400), 170))
        b += "</div>"
        if one:
            L = layers(lock(lines=[(one[0], one[1], 0.28 if isinstance(one[0], list) else (T if one[0][1].islower() else 0.02))], cap=C1))
            sm = "".join(f"<div style='margin-right:56px'>{geom_svg(L, pad=0, h=h)}</div>" for h in (56, 32, 20))
            b += f"<div class=card style='margin:12px 0 0;padding:18px 20px;display:flex;align-items:center'>{sm}</div>"
    open(sys.argv[1], "w").write(page(b, width=1800))
