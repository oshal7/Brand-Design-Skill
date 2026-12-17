import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
src=np.array(Image.open('2.png').convert('RGB')).astype(float)[220:490,240:560]
S=8
up=cv2.resize(src,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
R,G,B=up[...,0],up[...,1],up[...,2]
white=(B>170)
dark=(R<120)&(G<120)&(B<120)
# outline thickness: row through left pad
row=(src.shape[0]//2)
r=src[row]; d=(r.max(1)<120); w=(r[:,2]>170)
print('row darkruns', [ (i) for i in range(1,len(d)) if d[i]!=d[i-1]][:8])
np.save('white.npy',white); np.save('dark.npy',dark)
