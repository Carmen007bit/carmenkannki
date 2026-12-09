# Usage: composite.py frames masks bg.png outdir
import sys,glob,os,numpy as np
from PIL import Image, ImageFilter
fr,mk,bgp,out=sys.argv[1:5]; os.makedirs(out,exist_ok=True)
fs=sorted(glob.glob(fr+'/*.png')); N=len(fs)
have=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(mk+'/*.png'))
bg=np.asarray(Image.open(bgp).convert('RGB')).astype(np.float32)
def m(i): return np.asarray(Image.open(f'{mk}/{i:04d}.png').convert('L')).astype(np.float32)/255
for i in range(N):
    lo=max(h for h in have if h<=i); hi=min(h for h in have if h>=i)
    a=m(lo) if lo==hi else (m(lo)*(hi-i)+m(hi)*(i-lo))/(hi-lo)
    A=Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    a=np.asarray(A).astype(np.float32)/255
    # weicher Schatten auf der Wand
    sh=np.asarray(A.filter(ImageFilter.GaussianBlur(28)).transform(A.size,Image.AFFINE,(1,0,-28,0,1,-10))).astype(np.float32)/255
    b=bg*(1-0.16*sh[...,None])
    f=np.asarray(Image.open(fs[i]).convert('RGB')).astype(np.float32)
    o=f*a[...,None]+b*(1-a[...,None])
    Image.fromarray(o.clip(0,255).astype(np.uint8)).save(f'{out}/{i:04d}.png')
print('composited',N)
