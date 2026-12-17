import numpy as np, cv2, potrace, json
from PIL import Image
S=4
src=np.array(Image.open('4.png').convert('RGB')).astype(float)
x0,y0,x1,y1=950,400,1700,680
c=src[y0:y1,x0:x1]
up=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
m=up[...,1]<150  # violet G=58, misty 242
ys,xs=np.where(m); print(xs.min()/S+x0,ys.min()/S+y0,xs.max()/S+x0,ys.max()/S+y0)
p=potrace.Bitmap(~m).trace(turdsize=50,alphamax=1.0,opticurve=True,opttolerance=0.2); out=[]
for cc in p:
    s=cc.start_point; seg=[f'M{s.x/S:.2f} {s.y/S:.2f}']
    for q in cc.segments:
        seg.append(f'L{q.c.x/S:.2f} {q.c.y/S:.2f}L{q.end_point.x/S:.2f} {q.end_point.y/S:.2f}' if q.is_corner else f'C{q.c1.x/S:.2f} {q.c1.y/S:.2f} {q.c2.x/S:.2f} {q.c2.y/S:.2f} {q.end_point.x/S:.2f} {q.end_point.y/S:.2f}')
    out.append(''.join(seg)+'Z')
json.dump({'word':''.join(out),'off':[x0,y0]},open('word.json','w'))
# also symbol bbox in image 4 for scale ratio
m2=src[370:720,520:930][...,1]<150; ys,xs=np.where(m2); print('sym4',xs.min()+520,ys.min()+370,xs.max()+520,ys.max()+370)
