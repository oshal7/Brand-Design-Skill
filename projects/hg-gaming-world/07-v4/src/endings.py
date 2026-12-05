"""Board: buttons kept exactly; iterations on how the h and g strokes end (hook and smile) and their corners."""
import sys; sys.path.insert(0, '.')
from font_mark import mk, mark_svg, lockup_svg, fit, HOST, HUB, C2
from board_lib import page
MODES = [("radial", "v4: radial cut"), ("horizontal", "Flat horizontal (Host G)"), ("vertical", "Flat vertical (Host e)"),
         ("round", "Round cap"), ("soft", "Square, soft corners"), ("flick", "Flick: straight tail (j, y)"),
         ("shear", "Shear: pointed from outside"), ("shear_in", "Shear: pointed from inside")]
SECTIONS = [
 ("A · How the h stroke ends", "The hook's free end only; smile as in v4.", [(lab, dict(hook_term=m)) for m, lab in MODES]),
 ("B · How the g stroke ends", "The smile's free end only; hook as in v4.", [(lab, dict(smile_term=m)) for m, lab in MODES]),
 ("C · Both ends the same", "One rule for both strokes, so the h and g read as one hand.", [(lab, dict(hook_term=m, smile_term=m)) for m, lab in MODES]),
 ("D · Mixed pairs", "The h is the more ‘engineered’ half (hook, D-pad), the g the friendlier half (smile, buttons): the endings can say that.", [
   ("Hook flat, smile round", dict(hook_term="horizontal", smile_term="round")),
   ("Hook flat, smile flick", dict(hook_term="horizontal", smile_term="flick")),
   ("Hook round, smile flick", dict(hook_term="round", smile_term="flick")),
   ("Hook soft, smile round", dict(hook_term="soft", smile_term="round")),
   ("Hook shear, smile flick", dict(hook_term="shear", smile_term="flick")),
   ("Hook flat, smile vertical (G + e)", dict(hook_term="horizontal", smile_term="vertical")),
   ("Short flick both (0.6)", dict(hook_term="flick", smile_term="flick", hook_k=0.6, smile_k=0.6)),
   ("Long flick on smile (1.4)", dict(smile_term="flick", smile_k=1.4))]),
 ("E · Corners and stroke weight", "Where the strokes meet the block edges, and how heavy they are. The fonts' inner corners have a small radius, never a hairline point.", [
   ("Stroke corners r 8", dict(soft_stroke=8)),
   ("Stroke corners r 12", dict(soft_stroke=12)),
   ("Stroke corners r 16", dict(soft_stroke=16)),
   ("Hook bar thinner (hook lower)", dict(hook_t=165)),
   ("Hook bar heavier (hook higher)", dict(hook_t=110)),
   ("Smile heavier (Host bar 55)", dict(smile_t=55)),
   ("Smile 55, round cap", dict(smile_t=55, smile_term="round")),
   ("Corners r 12 + round ends", dict(soft_stroke=12, hook_term="round", smile_term="round"))]),
]
FAMILIES = [
 ("v4 as is", {}),
 ("I · Round & soft", dict(hook_term="round", smile_term="round", soft_stroke=12)),
 ("II · Flat & honest", dict(hook_term="horizontal", smile_term="vertical", soft_stroke=8)),
 ("III · Flick", dict(hook_term="flick", smile_term="flick", hook_k=0.6, smile_k=0.8, soft_stroke=8)),
 ("IV · Engineer + friend", dict(hook_term="horizontal", smile_term="round", smile_t=55, soft_stroke=8)),
 ("V · Sharp", dict(hook_term="shear", smile_term="shear")),
]
if __name__ == "__main__":
    b = "<h1>Stroke endings: the h and the g</h1><p class=lede>Buttons and D-pad exactly as they are. Only the two black strokes change: the hook in the h and the smile in the g, how their free ends finish and how their corners are drawn, taken from how Host Grotesk and Hubot Sans finish their own strokes.</p>"
    for title, idea, items in SECTIONS:
        b += f"<h2 style='margin-bottom:4px'>{title}</h2><p class=note style='font-size:15px;margin:0 0 12px'>{idea}</p><div style='display:grid;grid-template-columns:repeat(4,1fr);gap:10px'>"
        for lab, o in items:
            b += f"<div class=card style='margin:0;padding:16px'><div style='height:250px;display:flex;align-items:center;justify-content:center'>{fit(mark_svg(o, 300), 250)}</div><div class=note style='margin-top:8px'>{lab}</div></div>"
        b += "</div>"
    b += "<h2 style='margin-bottom:4px'>Families in the lockup</h2><p class=note style='font-size:15px;margin:0 0 12px'>Host Grotesk 560 (two-line) and Hubot Sans 560 (HG World), and at 40 / 24 px.</p>"
    for title, o in FAMILIES:
        small = "".join(f"<span style='margin-right:24px'>{lockup_svg(o, HOST, ('HG World',), 500, h=hh)}</span>" for hh in (40, 24))
        b += f"""<div class=card style='display:grid;grid-template-columns:200px 0.9fr 1.4fr 1.1fr;gap:24px;align-items:center;padding:18px 26px'>
          <div class=lab>{title}</div><div style='display:flex;justify-content:center'>{fit(mark_svg(o, 260), 180)}</div>
          <div>{fit(lockup_svg(o, HOST, w=420), 130)}</div>
          <div><div>{fit(lockup_svg(o, HUB, ('HG World',), 500, w=300), 75)}</div><div style='margin-top:12px'>{small}</div></div></div>"""
    open(sys.argv[1], "w").write(page(b, width=1800))
