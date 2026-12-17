# small-size cut + wordmark line split
import numpy as np, cv2, potrace, json, re
from scipy import ndimage as ndi
from PIL import Image
S=8
f=lambda n: np.array(Image.open(f'm_{n}.png'))>127
face,ink,extr,sil0=[f(n) for n in ['face','ink','extr','sil']]
lab,n=ndi.label(extr); sizes=ndi.sum(extr,lab,range(1,n+1))
extr=np.isin(lab,1+np.where(sizes>sizes.max()*0.02)[0])
sil=ndi.binary_fill_holes(sil0|extr)
def disk(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def dil(m,r): return cv2.dilate(m.astype(np.uint8),disk(int(r*S))).astype(bool)
def ero(m,r): return cv2.erode(m.astype(np.uint8),disk(int(r*S))).astype(bool)
# small cut: outer line thicker by 3px, gap between pads thicker, inner detail holes enlarged slightly
ff=ndi.binary_fill_holes(face)
lab2,n2=ndi.label(ff); print('face parts',n2)
face_s=ero(ff,3)&face
holes=ff&~face            # d-pad, button ring etc (ink inside face)
face_s=face_s&~dil(holes,1.2)
# re-add button dots (face islands inside holes)
dots=face&~ndi.binary_fill_holes(face&~ndi.binary_fill_holes(holes))  # approximate
halo_s=ndi.binary_fill_holes(dil(sil,9))
halo=ndi.binary_fill_holes(dil(sil,7))
Image.fromarray((face_s*255).astype(np.uint8)).save('m_face_s.png')
def trace(m):
    p=potrace.Bitmap(~m).trace(turdsize=400,alphamax=1.0,opticurve=True,opttolerance=0.4); out=[]
    for c in p:
        s=c.start_point; seg=[f'M{s.x/S:.1f} {s.y/S:.1f}']
        for q in c.segments:
            seg.append(f'L{q.c.x/S:.1f} {q.c.y/S:.1f}L{q.end_point.x/S:.1f} {q.end_point.y/S:.1f}' if q.is_corner else f'C{q.c1.x/S:.1f} {q.c1.y/S:.1f} {q.c2.x/S:.1f} {q.c2.y/S:.1f} {q.end_point.x/S:.1f} {q.end_point.y/S:.1f}')
        out.append(''.join(seg)+'Z')
    return ''.join(out)
P=json.load(open('paths.json'))
P['face_s']=trace(face_s); P['halo_s']=trace(halo_s)
json.dump(P,open('paths.json','w'))
# wordmark split
W=json.load(open('word.json'))
subs=re.findall(r'M[^M]*',W['word'])
l1,l2=[],[]
for s in subs:
    nums=list(map(float,re.findall(r'-?\d+\.?\d*',s))); ys=nums[1::2]; xs=nums[0::2]
    (l1 if min(ys)<130 else l2).append(s)
def bb(ss):
    nums=[list(map(float,re.findall(r'-?\d+\.?\d*',s))) for s in ss]
    xs=[x for n in nums for x in n[0::2]]; ys=[y for n in nums for y in n[1::2]]
    return [min(xs),min(ys),max(xs),max(ys)]
W['l1']=''.join(l1); W['l2']=''.join(l2); W['bb1']=bb(l1); W['bb2']=bb(l2)
print(len(l1),len(l2),W['bb1'],W['bb2'])
json.dump(W,open('word.json','w'))
