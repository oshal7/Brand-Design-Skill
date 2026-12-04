import sys; sys.path.insert(0,'.')
from explore import inst, lock, layers
from svgutil import geom_svg
from board_lib import page
C2, C1, C3 = 1000/2.42, 400, 1250/3.84
def two(a, b, p, q=None, tr=-0.012): return [(a, p, tr), (b, q or p, tr)]
H = lambda w, wd=100: inst("HubotSans", wght=w, wdth=wd)
M = lambda w, wd=100: inst("MonaSans", wght=w, wdth=wd)
CONCEPTS = [
 ("1 · Quiet partner", "The mark does all the talking; the type steps back. No tricks, just a refined grotesk spaced with care. The control group.", [
   ("Mona Sans 540", dict(lines=two("Happy", "Gaming World", M(540)), cap=C2)),
   ("Host Grotesk 560", dict(lines=two("Happy", "Gaming World", inst("HostGrotesk", wght=560)), cap=C2)),
   ("Familjen Grotesk 560: ink traps echo the slits", dict(lines=two("Happy", "Gaming World", inst("FamiljenGrotesk", wght=560)), cap=C2))]),
 ("2 · Little blocks", "Every bowl in the name is drawn in the block's own proportion (W:H = 0.65), so the letters are small versions of the mark's two halves.", [
   ("Hubot Sans, width 76, 600", dict(lines=two("Happy", "Gaming World", H(600, 76)), cap=C2)),
   ("Mona Sans, width 77, 600", dict(lines=two("Happy", "Gaming World", M(600, 77)), cap=C2)),
   ("Saira, width 72, 600", dict(lines=two("Happy", "Gaming World", inst("Saira", wght=600, wdth=72)), cap=C2))]),
 ("3 · Same plane", "The name sits on the mark's tilted plane: rotated the same 12°, so mark and name are one object instead of two things side by side.", [
   ("Two lines, Hubot 560", dict(lines=two("Happy", "Gaming World", H(560)), cap=C2, mode="plane")),
   ("One line, Hubot 560", dict(lines=[("Happy Gaming World", H(560), -0.012)], cap=C1, mode="plane")),
   ("Three lines, Mona 600", dict(lines=[("Happy", M(600), -0.012), ("Gaming", M(600), -0.012), ("World", M(600), -0.012)], cap=C3, mode="plane"))]),
 ("4 · Face & depth", "The mark is a hairline face with a heavy depth. The name uses the same contrast: one word light, one word heavy.", [
   ("Happy 250 / Gaming World 720 (Hubot)", dict(lines=two("Happy", "Gaming World", H(250), H(720)), cap=C2)),
   ("Happy 760 / Gaming World 260 (Hubot)", dict(lines=two("Happy", "Gaming World", H(760), H(260)), cap=C2)),
   ("Happy 760 / Gaming World 280 (Archivo, wide)", dict(lines=two("Happy", "Gaming World", inst("Archivo", wght=760, wdth=110), inst("Archivo", wght=280, wdth=110)), cap=C2))]),
 ("5 · Same material", "The name is made like the mark: hairline outline, white face, and the same extrusion, so they share one material. Display use only.", [
   ("Hubot 760, width 110", dict(lines=two("Happy", "Gaming World", H(760, 110)), cap=C2, mode="depth")),
   ("Caps, Archivo 760, width 112", dict(lines=two("HAPPY", "GAMING WORLD", inst("Archivo", wght=760, wdth=112), tr=0.02), cap=C2, mode="depth")),
   ("HG World, Hubot 780", dict(lines=[("HG World", H(780, 105), -0.01)], cap=440, mode="depth"))]),
 ("6 · Spec plate", "The hardware-specialist side: the name set like a serial plate or spec label, in monospace capitals. Play in the mark, precision in the type.", [
   ("Martian Mono 500, width 87.5", dict(lines=[("HAPPY", inst("MartianMono", wght=500, wdth=87.5), 0.0), ("GAMING", inst("MartianMono", wght=500, wdth=87.5), 0.0), ("WORLD", inst("MartianMono", wght=500, wdth=87.5), 0.0)], cap=C3)),
   ("IBM Plex Mono SemiBold", dict(lines=two("HAPPY", "GAMING WORLD", inst("IBMPlexMono-SemiBold"), tr=0.02), cap=C2)),
   ("Chivo Mono 560", dict(lines=[("HAPPY GAMING WORLD", inst("ChivoMono", wght=560), 0.02)], cap=C1))]),
 ("7 · Sturdy slab", "Blocks become serifs: a slab reads dependable and built-to-last, like good hardware, and the square serifs echo the block ends.", [
   ("Rokkitt 600", dict(lines=two("Happy", "Gaming World", inst("Rokkitt", wght=600)), cap=C2)),
   ("Bitter 600", dict(lines=two("Happy", "Gaming World", inst("Bitter", wght=600)), cap=C2)),
   ("Zilla Slab SemiBold", dict(lines=two("Happy", "Gaming World", inst("ZillaSlab-SemiBold")), cap=C2))]),
 ("8 · Wide & stable", "Extended letters feel engineered and planted, like console hardware or a car badge: the calm base the tilted mark can play against.", [
   ("Hubot 560, width 125", dict(lines=two("Happy", "Gaming World", H(560, 125)), cap=C2)),
   ("Caps, Archivo 560, width 125", dict(lines=[("HAPPY GAMING WORLD", inst("Archivo", wght=560, wdth=125), 0.02)], cap=C1)),
   ("Anybody 540, width 130", dict(lines=two("Happy", "Gaming World", inst("Anybody", wght=540, wdth=130)), cap=C2))]),
 ("9 · Sharp humanist", "Warm, open letters (the trusted advisor) whose terminals are cut sharp and angled, like the mark's slits.", [
   ("Geologica 560, sharpness 100", dict(lines=two("Happy", "Gaming World", inst("Geologica", wght=560, SHRP=100, CRSV=0, slnt=0)), cap=C2)),
   ("Commissioner 560", dict(lines=two("Happy", "Gaming World", inst("Commissioner", wght=560, FLAR=0, VOLM=0, slnt=0)), cap=C2)),
   ("Red Hat Display 560", dict(lines=two("Happy", "Gaming World", inst("RedHatDisplay", wght=560)), cap=C2))]),
]
if __name__ == "__main__":
    b = "<h1>Type play: nine ways the name can relate to the mark</h1><p class=lede>Same mark, same scale, same spacing rules. Each concept is a different relationship between mark and name, shown in three executions. Black and white only.</p>"
    for title, idea, exs in CONCEPTS:
        b += f"<h2 style='margin-bottom:4px'>{title}</h2><p class=note style='font-size:15px;margin:0 0 12px;max-width:1300px'>{idea}</p><div style='display:grid;grid-template-columns:repeat(3,1fr);gap:12px'>"
        for lab, kw in exs:
            L = lock(**kw)
            b += f"<div class=card style='margin:0;padding:22px'><div class=note style='margin-bottom:14px'>{lab}</div><div style='height:200px;display:flex;align-items:center'>{geom_svg(layers(L), pad=0, w=500).replace('<svg ', '<svg style=\"max-height:200px;max-width:100%\" ', 1)}</div></div>"
        b += "</div>"
    open(sys.argv[1], "w").write(page(b, width=1800))
