import sys,os,shutil; sys.path.insert(0,'/home/user/Brand-Design-Skill/hgw-logo/work')
from kitlib import *
OUT='/home/user/Brand-Design-Skill/hgw-logo/kit/svg'; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
VAR={ # name: (symbol kind, symbol colour arg, text colour)
 'fullcolour':   ('full',None,C['violet']),  # Misty White, White, Lime: violet name
 'on-violet':    ('full',None,FACE),     # Electric Violet: full colour, no keyline, white type
 'on-charcoal':  ('sticker',FACE,FACE),  # Charcoal / dark: white keyline, white type
 'mono-charcoal':('mono',INK,INK),
 'mono-white':   ('mono',FACE,FACE),
 'mono-violet':  ('mono',C['violet'],C['violet']),
}
def sym(v,small=False):
    k,c,_=VAR[v]; return symbol(k,small,c)
def pad_for(v,k): return (HALO+1.5)*k if VAR[v][0]=='sticker' else 1.5*k
def layout(kind,v,small=False):
    t=VAR[v][2]
    if kind=='symbol':
        h=237.2; g,w=place_sym(sym(v,small),0,0,h); p=pad_for(v,1.0); return g,(-p,-p,w+2*p,h+2*p)
    if kind=='horizontal':
        H=320; g,w=place_sym(sym(v,small),0,0,H); k=H/237.2
        x=w+55; a,w1=line(1,t,x,41); b,w2=line(2,t,x,41+LEAD)
        p=pad_for(v,k); return g+a+b,(-p,-p,x+max(w1,w2)+p+2,H+2*p)
    if kind=='oneline':
        H=200; k=H/237.2; y0=H/2-CAP/2
        g,w=place_sym(sym(v,small),0,0,H)
        x=w+48; a,w1=line(1,t,x,y0); b,w2=line(2,t,x+w1+SPACE,y0)
        p=pad_for(v,k); return g+a+b,(-p,-p,x+w1+SPACE+w2+p+2,H+2*p)
    if kind=='hgw':
        H=240; k=H/237.2; cap=118
        g,w=place_sym(sym(v,small),0,0,H); x=w+50
        a,wt=hgw(t,x,H/2-cap/2+4,cap)
        p=pad_for(v,k); return g+a,(-p,-p,x+wt+p+2,H+2*p)
    if kind=='wordmark':
        a,w1=line(1,t,0,0); b,w2=line(2,t,0,LEAD)
        return a+b,(-4,-4,max(w1,w2)+8,LEAD+CAP+DESC+10)
    if kind=='hgw-letters':
        a,wt=hgw(t,0,0,80); return a,(-3,-3,wt+6,86)
n=0
for kind in ['horizontal','oneline','hgw','symbol','wordmark','hgw-letters']:
    for v in VAR:
        if kind in('wordmark','hgw-letters') and v in ('fullcolour','on-violet','on-charcoal'):
            continue
        inner,vb=layout(kind,v)
        open(f'{OUT}/hgw-{kind}-{v}.svg','w').write(svgdoc(inner,vb)); n+=1
for v in ['fullcolour','on-charcoal','mono-charcoal','mono-white']:
    inner,vb=layout('symbol',v,True)
    open(f'{OUT}/hgw-symbol-small-{v}.svg','w').write(svgdoc(inner,vb)); n+=1
print(n)
