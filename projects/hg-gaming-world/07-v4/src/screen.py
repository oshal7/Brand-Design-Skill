import sys; sys.path.insert(0,'.')
from board_lib import *
rows = list(FACES.keys())
body = "<h1>Type screening: 28 faces beside the v4 mark</h1><p class='lede'>All at Medium (500), x-heights equalised, so you compare letter shape, not size or weight. Mark = the v4 rebuild, one colour, tilted 12°.</p>"
body += "<div style='display:grid;grid-template-columns:1fr 1fr;gap:14px'>"
m = mark_svg(92)
for i, f in enumerate(rows, 1):
    body += f"""<div class="card" style="margin:0;padding:22px 26px"><div class="lab">{i:02d} · {f}</div>
    <div style="display:flex;align-items:center;gap:26px;margin-top:12px">{m}
      <div style="font-family:'{f}';font-weight:500;font-size-adjust:.53;font-size:44px;line-height:1.08;letter-spacing:-.01em">Happy<br>Gaming World</div></div>
    <div style="font-family:'{f}';font-weight:500;font-size-adjust:.53;font-size:24px;margin-top:14px;letter-spacing:.02em">HAPPY GAMING WORLD <span style="opacity:.55;letter-spacing:0">· HG World · ₹44,990 · g y R a</span></div></div>"""
open(sys.argv[1], "w").write(page(body + "</div>", width=1800))
