import numpy as np, cv2, potrace, json
from scipy import ndimage as ndi
from PIL import Image
S=8
f=lambda n: np.array(Image.open(f'm_{n}.png'))>127
face,ink,extr,sil=[f(n) for n in ['face','ink','extr','sil']]
lab,n=ndi.label(extr); sizes=ndi.sum(extr,lab,range(1,n+1))
extr=np.isin(lab,1+np.where(sizes>3000*S)[0]) if False else np.isin(lab,1+np.where(sizes>sizes.max()*0.02)[0])
sil=ndi.binary_fill_holes(sil|extr)
body=ndi.binary_fill_holes(ink|face)
# halo (die-cut keyline) radii in source px
def dil(m,r):
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r*S+1,2*r*S+1)); return cv2.dilate(m.astype(np.uint8),k).astype(bool)
halo=ndi.binary_fill_holes(dil(sil,7))
def trace(m):
    p=potrace.Bitmap(~m).trace(turdsize=400,alphamax=1.0,opticurve=True,opttolerance=0.3); out=[]
    for c in p:
        s=c.start_point; seg=[f'M{s.x/S:.2f} {s.y/S:.2f}']
        for q in c.segments:
            seg.append(f'L{q.c.x/S:.2f} {q.c.y/S:.2f}L{q.end_point.x/S:.2f} {q.end_point.y/S:.2f}' if q.is_corner else f'C{q.c1.x/S:.2f} {q.c1.y/S:.2f} {q.c2.x/S:.2f} {q.c2.y/S:.2f} {q.end_point.x/S:.2f} {q.end_point.y/S:.2f}')
        out.append(''.join(seg)+'Z')
    return ''.join(out)
json.dump({k:trace(v) for k,v in dict(face=face,body=body,sil=sil,halo=halo).items()},open('paths.json','w'))
ys,xs=np.where(halo); print(xs.min()/S,ys.min()/S,xs.max()/S,ys.max()/S)
