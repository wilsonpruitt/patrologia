# usage: half.py <copy> <odd page> <k> [n=2] [scale=1.0] -> whole-width part k of n of the page at native 300 dpi (optionally scaled); prints path
import sys
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c1/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/c1/crops/'
c,p,k=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 2
sc=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
im=Image.open(R+f'{c}/c{p:04d}.png').convert('L'); W,H=im.size
y0=int(H*0.03); y1=int(H*0.97); h=(y1-y0)//n
a=max(0,y0+k*h-(40 if k else 0)); b=min(H,y0+(k+1)*h+(40 if k<n-1 else 0))
cr=im.crop((0,a,W,b))
if sc!=1.0: cr=cr.resize((int(cr.size[0]*sc),int(cr.size[1]*sc)),Image.LANCZOS)
o=OUT+f'{c}_{p}_h{k}.png'; cr.save(o); print(o,cr.size)
