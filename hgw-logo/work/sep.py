import numpy as np, cv2, potrace
from scipy import ndimage as ndi
from PIL import Image
S=8
white=np.load('white.npy'); dark=np.load('dark.npy')
face=ndi.binary_opening(white,iterations=2)
filled=ndi.binary_fill_holes(face|dark)  # silhouette
sil=filled
r=int(9.5*S)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
near=cv2.dilate(face.astype(np.uint8),k).astype(bool)
facefill=ndi.binary_fill_holes(face)
ink=dark&(near|facefill)
ink=ndi.binary_closing(ink,iterations=3)&sil
extr=sil&~ink&~face
extr=ndi.binary_opening(extr,iterations=6)
for n,m in [('face',face),('ink',ink),('extr',extr),('sil',sil)]:
    Image.fromarray((m*255).astype(np.uint8)).save(f'm_{n}.png')
def trace(m):
    bm=potrace.Bitmap(m)
    p=bm.trace(turdsize=200,alphamax=1.0,opticurve=True,opttolerance=0.3)
    out=[]
    for c in p:
        s=c.start_point; seg=[f'M{s.x/S:.2f},{s.y/S:.2f}']
        for q in c.segments:
            if q.is_corner: seg.append(f'L{q.c.x/S:.2f},{q.c.y/S:.2f}L{q.end_point.x/S:.2f},{q.end_point.y/S:.2f}')
            else: seg.append(f'C{q.c1.x/S:.2f},{q.c1.y/S:.2f} {q.c2.x/S:.2f},{q.c2.y/S:.2f} {q.end_point.x/S:.2f},{q.end_point.y/S:.2f}')
        out.append(''.join(seg)+'Z')
    return ''.join(out)
import json
json.dump({n:trace(m) for n,m in [('face',face),('ink',ink),('extr',extr),('sil',sil)]},open('paths.json','w'))
ys,xs=np.where(sil); print('bbox',xs.min()/S,ys.min()/S,xs.max()/S,ys.max()/S)
