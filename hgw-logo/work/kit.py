import sys,os; sys.path.insert(0,'/home/user/Brand-Design-Skill/hgw-logo/work')
from kitlib import *
OUT='/home/user/Brand-Design-Skill/hgw-logo/kit/svg'; os.makedirs(OUT,exist_ok=True)
VAR={ # name: (symbol kind, symbol colour arg, text colour)
 'fullcolour':   ('full',None,INK),
 'on-violet':    ('sticker',FACE,FACE),
 'on-charcoal':  ('sticker',FACE,FACE),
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
        h=237.2; g,w=place_sym(sym(v,small),0,0,h); k=1.0
        p=pad_for(v,k); return g,(-p,-p,w+2*p,h+2*p)
    if kind=='horizontal':
        H=320; g,w=place_sym(sym(v,small),0,0,H); k=H/237.2
        x=w+55; a,w1=line(1,t,x,41); b,w2=line(2,t,x,41+LEAD)
        p=pad_for(v,k); right=x+max(w1,w2)
        return g+a+b,(-p,-p,right+p+2,H+2*p)
    if kind=='stacked':
        H=300; _,w=place_sym('',0,0,H); k=H/237.2
        _,w1=line(1,t,0,0); _,w2=line(2,t,0,0); TW=max(w1,w2,w)
        g,_=place_sym(sym(v,small),(TW-w)/2,0,H)
        y=H+80; a,_=line(1,t,(TW-w1)/2,y); b,_=line(2,t,(TW-w2)/2,y+LEAD)
        p=pad_for(v,k); return g+a+b,(-p,-p,TW+2*p,y+LEAD+CAP+DESC+p+4)
    if kind=='oneline':
        H=200; k=H/237.2; y0=H/2-CAP/2
        g,w=place_sym(sym(v,small),0,0,H)
        x=w+48; a,w1=line(1,t,x,y0); b,w2=line(2,t,x+w1+SPACE,y0)
        p=pad_for(v,k); return g+a+b,(-p,-p,x+w1+SPACE+w2+p+2,H+2*p)
    if kind=='wordmark':
        a,w1=line(1,t,0,0); b,w2=line(2,t,0,LEAD)
        return a+b,(-4,-4,max(w1,w2)+8,LEAD+CAP+DESC+10)
files=[]
for kind in ['symbol','horizontal','stacked','oneline','wordmark']:
    for v in VAR:
        if kind=='wordmark' and v in ('on-charcoal','fullcolour'): continue
        inner,vb=layout(kind,v)
        name=f'hgw-{kind}-{v if not (kind=="wordmark" and v=="on-violet") else "white"}.svg'
        open(f'{OUT}/{name}','w').write(svgdoc(inner,vb)); files.append(name)
for v in ['fullcolour','on-violet','on-charcoal','mono-charcoal','mono-white']:
    inner,vb=layout('symbol',v,True)
    open(f'{OUT}/hgw-symbol-small-{v}.svg','w').write(svgdoc(inner,vb)); files.append(f'hgw-symbol-small-{v}.svg')
print(len(files))
