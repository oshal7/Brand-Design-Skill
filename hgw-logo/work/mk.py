import json
P=json.load(open('/home/user/Brand-Design-Skill/hgw-logo/work/paths.json'))
C=dict(violet='#683AFC',lime='#CAFF61',char='#262527',ink='#212121',white='#F2F2F2',deep='#3B1CA8')
VB='10 6 300 260'
def mark(face,ink,depth,halo=None):
    s=''
    if halo: s+=f'<path fill="{halo}" d="{P["halo"]}"/>'
    s+=f'<path fill="{depth}" d="{P["sil"]}"/><path fill="{ink}" d="{P["body"]}"/><path fill="{face}" d="{P["face"]}"/>'
    return s
def svg(inner,bg=None,vb=VB):
    x,y,w,h=map(float,vb.split())
    b=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{b}{inner}</svg>'
W=json.load(open('/home/user/Brand-Design-Skill/hgw-logo/work/word.json'))
K=1.346
def mono(col):
    return f'<path fill="{col}" fill-rule="evenodd" d="{P["sil"]}{P["face"]}"/>'
def sym_in_lockup(inner):
    return f'<g transform="translate(535 383) scale({K}) translate(-21.1 -17.1)">{inner}</g>'
def word(col):
    return f'<path fill="{col}" transform="translate({W["off"][0]} {W["off"][1]})" d="{W["word"]}"/>'
LVB='515 360 1180 365'   # lockup viewBox incl. halo room
SVB='10 6 300 260'
