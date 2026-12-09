import sys,os,glob
from rembg import new_session, remove
from PIL import Image
src,dst,step=sys.argv[1],sys.argv[2],int(sys.argv[3]); maxn=int(sys.argv[4]) if len(sys.argv)>4 else 10**9; done_n=0
fs=sorted(glob.glob(src+'/*.png')); s=new_session('birefnet-portrait')
idx=list(range(0,len(fs),step))
if idx[-1]!=len(fs)-1: idx.append(len(fs)-1)
for n,i in enumerate(idx):
    out=f"{dst}/{i:04d}.png"
    if os.path.exists(out): continue
    remove(Image.open(fs[i]).convert('RGB'),session=s,only_mask=True).save(out)
    done_n+=1
    if done_n>=maxn: print('BATCH',flush=True); sys.exit(0)
    print(n+1,'/',len(idx),flush=True)
print('DONE')
