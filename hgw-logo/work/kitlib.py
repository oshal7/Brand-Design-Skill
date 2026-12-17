import json
D='/home/user/Brand-Design-Skill/hgw-logo/work/'
P=json.load(open(D+'paths.json')); W=json.load(open(D+'word.json'))
C=dict(violet='#683AFC',lime='#CAFF61',char='#262527',ink='#212121',white='#F2F2F2',pure='#FFFFFF')
INK,FACE=C['ink'],C['white']
# symbol in its own coords: silhouette bbox 21.1,17.1 – 298.9,254.3 ; halo adds 7
def symbol(kind='full',small=False,col=None):
    """kind: full | sticker | mono"""
    fk='face_s' if small else 'face'; hk='halo_s' if small else 'halo'
    if kind=='mono':
        return f'<path fill="{col}" fill-rule="evenodd" d="{P["sil"]}{P[fk]}"/>'
    s=''
    if kind=='sticker': s+=f'<path fill="{col or FACE}" d="{P[hk]}"/>'
    s+=f'<path fill="{INK}" d="{P["sil"]}"/><path fill="{FACE}" d="{P[fk]}"/>'
    return s
SYM_BB=(21.1,17.1,298.9,254.3); HALO=7
def svgdoc(inner,vb,title='Happy Gaming World',bg=None):
    x,y,w,h=vb
    b=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}"><title>{title}</title>{b}{inner}</svg>'
def place_sym(inner,x,y,h):
    """place symbol so its silhouette bbox top-left at x,y with silhouette height h"""
    k=h/(SYM_BB[3]-SYM_BB[1])
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f}) translate({-SYM_BB[0]} {-SYM_BB[1]})">{inner}</g>', k*(SYM_BB[2]-SYM_BB[0])
def line(n,col,x,y):
    """place wordmark line n (1|2) with its bbox left at x and its cap-top at y (word coords: cap tops l1 23.6, l2 156.25)"""
    bb=W['bb%d'%n]; top=23.6 if n==1 else 158.0
    return f'<path fill="{col}" transform="translate({x-bb[0]:.2f} {y-top:.2f})" d="{W["l%d"%n]}"/>', bb[2]-bb[0]
CAP=82.0; DESC=26.0; LEAD=134.5; SPACE=30.0
import re as _re
def _subs(d): return _re.findall(r'M[^M]*',d)
def _bb(s):
    n=list(map(float,_re.findall(r'-?\d+\.?\d*',s))); return min(n[0::2]),min(n[1::2]),max(n[0::2]),max(n[1::2])
_l1=sorted(_subs(W['l1']),key=lambda s:_bb(s)[0]); _l2=sorted(_subs(W['l2']),key=lambda s:_bb(s)[0])
_H=_l1[0]; _G=_l2[0]; _W=[s for s in _l2 if 430<_bb(s)[0]<440][0]
HGW_W=267.0; HGW_CAP=80.0
def hgw(col,x,y,cap=80.0):
    """HGW monogram from the wordmark's own H, G, W. x,y = left / cap-top; cap = cap height."""
    k=cap/80.0
    parts=[(_H,16,24,0),(_G,14,158,74),(_W,435,159,156)]
    d=''.join(f'<path transform="translate({x+ox*k:.2f} {y:.2f}) scale({k:.4f}) translate({-bx} {-by})" d="{s}"/>' for s,bx,by,ox in parts)
    return f'<g fill="{col}">{d}</g>', HGW_W*k
def sym2(cw,keyline=False,small=False):
    """cw: 'violet' | 'charcoal'. keyline adds the Misty White die-cut outline."""
    fk='face_s' if small else 'face'; hk='halo_s' if small else 'halo'
    ink=C['violet'] if cw=='violet' else INK
    s=f'<path fill="{FACE}" d="{P[hk]}"/>' if keyline else ''
    return s+f'<path fill="{ink}" d="{P["sil"]}"/><path fill="{FACE}" d="{P[fk]}"/>'
