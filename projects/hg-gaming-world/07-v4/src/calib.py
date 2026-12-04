import sys; sys.path.insert(0,'.')
from board_lib import *
MH = 132                                  # mark height px
u = MH / 1522.4                           # px per unit
H = 1000 * u
em = H / 1.77                             # cap + one line gap = block height H
def lockup(fam, w, extra="", txt="Happy<br>Gaming World", case=""):
    return f"""<div style="display:flex;align-items:center;gap:{0.30*H:.1f}px">{mark_svg(MH)}
      <div style="font-family:'{fam}';font-weight:{w};font-size:{em:.1f}px;line-height:1.05;letter-spacing:-.012em;{extra};{case}">{txt}</div></div>"""
faces = [("Hubot Sans", "font-stretch:100%"), ("Space Grotesk", ""), ("Geologica", "font-variation-settings:'SHRP' 0"), ("Rubik", "")]
body = "<h1>Weight calibration: which weight carries the mark?</h1><p class='lede'>Two-line lockup, text block as tall as one controller half (H). The mark is a hairline drawing with a heavy shadow; the wordmark should match the density of its face and controls, not of its shadow.</p>"
for fam, extra in faces:
    body += f"<h2>{fam}</h2><div class='card' style='display:grid;grid-template-columns:1fr 1fr;gap:34px 40px'>"
    for w in (400, 500, 600, 700):
        body += f"<div><div class='note' style='margin-bottom:8px'>{w}</div>{lockup(fam, w, extra)}</div>"
    body += "</div>"
open(sys.argv[1], "w").write(page(body, width=1500))
