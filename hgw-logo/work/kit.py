import sys,os,shutil; sys.path.insert(0,'/home/user/Brand-Design-Skill/hgw-logo/work')
from kitlib import *
V=C['violet']
OUT='/home/user/Brand-Design-Skill/hgw-logo/kit/svg'; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
# name: (symbol builder(small)->svg, keyline?, text colour)
VAR={
 'violet':          (lambda sm: sym2('violet',False,sm),  False, V),     # Misty White, White, Lime
 'violet-reverse':  (lambda sm: sym2('violet',True,sm),   True,  FACE),  # Electric Violet
 'charcoal':        (lambda sm: sym2('charcoal',False,sm),False, INK),   # Misty White, White, Lime (play), Violet (play, symbol only)
 'charcoal-reverse':(lambda sm: sym2('charcoal',True,sm), True,  FACE),  # Charcoal / dark imagery
 'mono-charcoal':   (lambda sm: symbol('mono',sm,INK),    False, INK),
 'mono-white':      (lambda sm: symbol('mono',sm,FACE),   False, FACE),
 'mono-violet':     (lambda sm: symbol('mono',sm,V),      False, V),
}
def pad(v,k): return (HALO+1.5)*k if VAR[v][1] else 1.5*k
def layout(kind,v,small=False):
    sb,_,t=VAR[v]; s=sb(small)
    if kind=='symbol':
        h=237.2; g,w=place_sym(s,0,0,h); p=pad(v,1.0); return g,(-p,-p,w+2*p,h+2*p)
    if kind=='horizontal':
        H=320; g,w=place_sym(s,0,0,H); k=H/237.2; x=w+55
        a,w1=line(1,t,x,41); b,w2=line(2,t,x,41+LEAD); p=pad(v,k)
        return g+a+b,(-p,-p,x+max(w1,w2)+p+2,H+2*p)
    if kind=='oneline':
        H=200; k=H/237.2; y0=H/2-CAP/2; g,w=place_sym(s,0,0,H); x=w+48
        a,w1=line(1,t,x,y0); b,w2=line(2,t,x+w1+SPACE,y0); p=pad(v,k)
        return g+a+b,(-p,-p,x+w1+SPACE+w2+p+2,H+2*p)
    if kind=='hgw':
        H=240; k=H/237.2; cap=118; g,w=place_sym(s,0,0,H); x=w+50
        a,wt=hgw(t,x,H/2-cap/2+4,cap); p=pad(v,k); return g+a,(-p,-p,x+wt+p+2,H+2*p)
    if kind=='wordmark':
        a,w1=line(1,t,0,0); b,w2=line(2,t,0,LEAD); return a+b,(-4,-4,max(w1,w2)+8,LEAD+CAP+DESC+10)
    if kind=='hgw-letters':
        a,wt=hgw(t,0,0,80); return a,(-3,-3,wt+6,86)
TXT={'violet':'violet','charcoal':'charcoal','mono-white':'white'}
n=0
for kind in ['horizontal','oneline','hgw','symbol']:
    for v in VAR:
        inner,vb=layout(kind,v); open(f'{OUT}/hgw-{kind}-{v}.svg','w').write(svgdoc(inner,vb)); n+=1
    if kind=='symbol':
        for v in VAR:
            inner,vb=layout(kind,v,True); open(f'{OUT}/hgw-symbol-small-{v}.svg','w').write(svgdoc(inner,vb)); n+=1
for kind in ['wordmark','hgw-letters']:
    for v,nm in TXT.items():
        inner,vb=layout(kind,v); open(f'{OUT}/hgw-{kind}-{nm}.svg','w').write(svgdoc(inner,vb)); n+=1
print(n)
