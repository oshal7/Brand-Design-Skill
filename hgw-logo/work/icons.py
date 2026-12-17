import sys,os; sys.path.insert(0,'.')
from kitlib import *
O='/home/user/Brand-Design-Skill/hgw-logo/kit/icons'; import shutil; shutil.rmtree(O,ignore_errors=True); os.makedirs(O)
def tile(bg,inner,name,r=224,scale=0.66):
    sw=SYM_BB[2]-SYM_BB[0]; sh=SYM_BB[3]-SYM_BB[1]; k=1024*scale/sw
    x=(1024-sw*k)/2; y=(1024-sh*k)/2-1024*0.015
    g=f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f}) translate({-SYM_BB[0]} {-SYM_BB[1]})">{inner}</g>'
    rect=f'<rect width="1024" height="1024" rx="{r}" fill="{bg}"/>' if r is not None else f'<rect width="1024" height="1024" fill="{bg}"/>'
    open(f'{O}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><title>Happy Gaming World</title>{rect}{g}</svg>')
V,L,CH=C['violet'],C['lime'],C['char']
tile(V,sym2('charcoal'),'app-icon-violet')                 # primary app icon (Play)
tile(V,sym2('charcoal',small=True),'app-icon-violet-small')
tile(L,sym2('charcoal'),'app-icon-lime')
tile(CH,sym2('charcoal',True),'app-icon-charcoal')
tile(V,sym2('violet',True),'app-icon-violet-brand')
tile(V,sym2('charcoal'),'social-avatar-violet',r=None)
tile(L,sym2('charcoal'),'social-avatar-lime',r=None)
tile(V,sym2('charcoal',small=True),'maskable-violet',r=None,scale=0.56)
sw=SYM_BB[2]-SYM_BB[0]; sh=SYM_BB[3]-SYM_BB[1]; p=HALO+3; side=sw+2*p
open(f'{O}/favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{SYM_BB[0]-p:.1f} {SYM_BB[1]-p-(sw-sh)/2:.1f} {side:.1f} {side:.1f}"><title>Happy Gaming World</title>{sym2("charcoal",True,True)}</svg>')
open(f'{O}/site.webmanifest','w').write('''{
  "name": "Happy Gaming World",
  "short_name": "HGW",
  "icons": [
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "theme_color": "#683AFC",
  "background_color": "#683AFC",
  "display": "standalone"
}
''')
open(f'{O}/head-snippet.html','w').write('<link rel="icon" href="/favicon.ico" sizes="any">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n<meta name="theme-color" content="#683AFC">\n')
