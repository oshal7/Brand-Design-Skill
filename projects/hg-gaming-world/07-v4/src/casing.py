import sys; sys.path.insert(0,'.')
from lockup import lockup
from svgutil import geom_svg
from board_lib import page
def render(name, h=150, ink='#0B0B0F', face='#FFFFFF', text='#0B0B0F'):
    L=lockup(name); lay=[(g,c) for g,c in [(L['ink'],ink),(L['face'],face),(L['text'],text)] if g is not None]
    return geom_svg(lay, pad=0, h=h)
notes={"two-line":"Title case, 2 lines. The short line over the long one steps down to the right, like the g block's drop.",
"one-line":"Title case, 1 line. Headers, bars, narrow spaces.","three-line":"Title case, 3 lines. Compact and square: social avatars, shop signs, merch.",
"caps-one":"ALL CAPS, 1 line, tracked +4%.","caps-two":"ALL CAPS, 2 lines.","lower-two":"lowercase, 2 lines.","short":"HG World, the short name.","vertical":"Vertical: mark above the name."}
b="<h1>Casing & structure: how Happy Gaming World is shown</h1><p class=lede>One wordmark (HGW Sans 560 + grip corners), eight arrangements, all on the same rules: gap = half a block, text centred on the mark's optical centre.</p><div style='display:grid;grid-template-columns:1fr 1fr;gap:14px'>"
for n in ["two-line","three-line","one-line","short","caps-one","caps-two","lower-two","vertical"]:
    b+=f"<div class=card style='margin:0'><div class=lab>{n}</div><div class=note style='margin-bottom:18px'>{notes[n]}</div><div style='height:230px;display:flex;align-items:center'>{render(n, 120 if n in ('one-line','caps-one','short') else 150 if n!='vertical' else 210)}</div></div>"
open(sys.argv[1],"w").write(page(b+"</div>",width=1700))
