import sys; sys.path.insert(0,'.')
from mk import *
bgs=[('Electric Violet',C['violet'],C['white']),('Lime',C['lime'],C['ink']),('Charcoal',C['char'],C['white']),('Misty White',C['white'],C['ink'])]
rows=[
 ('Current: white face · charcoal line · charcoal depth', lambda bg:mark(C['white'],C['ink'],C['ink'])),
 ('A · Die-cut sticker (fixed colours + white keyline on dark grounds)', lambda bg:mark(C['white'],C['ink'],C['ink'],C['white'] if bg in (C['violet'],C['char']) else None)),
 ('B · Violet depth (brand colour lives in the mark)', lambda bg:mark(C['white'],C['ink'],C['violet'] if bg!=C['violet'] else C['ink'], None)),
 ('D · Signature depth: violet, swaps to lime on violet', lambda bg:mark(C['white'],C['ink'],C['lime'] if bg==C['violet'] else C['violet'])),
 ('E · Signature plate: depth + keyline in one colour', lambda bg:mark(C['white'],C['ink'],C['lime'] if bg==C['violet'] else C['violet'],(C['lime'] if bg==C['violet'] else C['violet']) if bg in (C['violet'],C['char']) else None)),
]
cw,ch,pad,lab=300,260,0,0
W=4*360+300; H=len(rows)*330+60
out=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#ffffff"/>']
font='font-family="Helvetica,Arial,sans-serif"'
for j,(n,c,_) in enumerate(bgs):
    out.append(f'<text x="{300+j*360+170}" y="36" {font} font-size="20" text-anchor="middle" fill="#222">{n}</text>')
for i,(name,fn) in enumerate(rows):
    y=60+i*330
    words=name.split(' · ',1)
    out.append(f'<foreignObject x="10" y="{y+20}" width="270" height="280"><div xmlns="http://www.w3.org/1999/xhtml" style="font:600 18px Helvetica,Arial;color:#222">{name}</div></foreignObject>')
    for j,(n,bg,_) in enumerate(bgs):
        x=300+j*360
        out.append(f'<rect x="{x}" y="{y}" width="340" height="310" fill="{bg}"/>')
        out.append(f'<svg x="{x+40}" y="{y+45}" width="260" height="225" viewBox="{VB}">{fn(bg)}</svg>')
out.append('</svg>')
open('matrix2.svg','w').write(''.join(out))
