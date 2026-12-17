import sys,os,json; sys.path.insert(0,'.')
from kitlib import *
O='/home/user/Brand-Design-Skill/hgw-logo/kit/icons'; os.makedirs(O,exist_ok=True)
def tile(bg,small,name,r=224):
    # 1024 tile, symbol width ~ 72%
    inner=symbol('sticker' if bg in (C['violet'],C['char']) else 'full',small,FACE)
    sw=SYM_BB[2]-SYM_BB[0]; sh=SYM_BB[3]-SYM_BB[1]; k=1024*0.66/sw
    x=(1024-sw*k)/2; y=(1024-sh*k)/2-1024*0.015
    g=f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f}) translate({-SYM_BB[0]} {-SYM_BB[1]})">{inner}</g>'
    rect=f'<rect width="1024" height="1024" rx="{r}" fill="{bg}"/>' if r is not None else f'<rect width="1024" height="1024" fill="{bg}"/>'
    open(f'{O}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><title>Happy Gaming World</title>{rect}{g}</svg>')
tile(C['violet'],False,'app-icon-violet')
tile(C['violet'],True,'app-icon-violet-small')
tile(C['char'],False,'app-icon-charcoal')
tile(C['lime'],False,'app-icon-lime')
tile(C['violet'],False,'social-avatar-violet',r=None)
tile(C['violet'],True,'maskable-violet',r=None)
# favicon: small-cut sticker, tight square
sw=SYM_BB[2]-SYM_BB[0]; sh=SYM_BB[3]-SYM_BB[1]; p=HALO+3; side=sw+2*p
inner=symbol('sticker',True,FACE)
open(f'{O}/favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{SYM_BB[0]-p:.1f} {SYM_BB[1]-p-(sw-sh)/2:.1f} {side:.1f} {side:.1f}"><title>Happy Gaming World</title>{inner}</svg>')
