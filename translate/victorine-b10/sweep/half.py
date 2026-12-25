# usage: half.py <copy> <odd page> <0|1|2>  -> whole-width third of the page (k=0,1,2) with overlap, at native 300 dpi; prints path
import sys
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b10/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicB19/crops/'
c,p,k=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 2
im=Image.open(R+f'{c}/c{p:04d}.png').convert('L'); W,H=im.size
y0=int(H*0.03); y1=int(H*0.97); h=(y1-y0)//n
a=max(0,y0+k*h-(40 if k else 0)); b=min(H,y0+(k+1)*h+(40 if k<n-1 else 0))
o=OUT+f'{c}_{p}_h{k}.png'; im.crop((0,a,W,b)).save(o); print(o)
