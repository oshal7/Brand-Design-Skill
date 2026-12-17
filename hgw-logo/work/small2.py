import numpy as np, cv2, json
from scipy import ndimage as ndi
from PIL import Image
import importlib.util
S=8
f=lambda n: np.array(Image.open(f'm_{n}.png'))>127
face=f('face')
def disk(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(r*S)+1,2*int(r*S)+1))
dil=lambda m,r: cv2.dilate(m.astype(np.uint8),disk(r)).astype(bool)
ero=lambda m,r: cv2.erode(m.astype(np.uint8),disk(r)).astype(bool)
ff=ndi.binary_fill_holes(face)
holes=ff&~face
lab,n=ndi.label(holes); sz=ndi.sum(holes,lab,range(1,n+1)); print(n,sorted((sz/S/S).astype(int)))
ctrl=np.zeros_like(holes)
for i in range(1,n+1):
    comp=lab==i
    ctrl|=ndi.binary_fill_holes(comp)
# merge d-pad arms into a solid plus: close
ctrl=ndi.binary_closing(ctrl,structure=disk(1.5).astype(bool))
face_s=ero(ff,3.5)&~dil(ctrl,1.0)
Image.fromarray((face_s*255).astype(np.uint8)).save('m_face_s2.png')
spec=importlib.util.spec_from_file_location('g','geom2.py')
