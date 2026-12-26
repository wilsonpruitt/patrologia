# crop.py <copy> <odd> <x0> <y0> <x1> <y1> [maxw] -> writes scratch crop (fractions 0-1), prints path
import sys,os
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/c3crops/'; os.makedirs(OUT,exist_ok=True)
c,p=sys.argv[1],int(sys.argv[2]); x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]]; mw=int(sys.argv[7]) if len(sys.argv)>7 else 1800
im=Image.open(R+f'{c}/c{p:04d}.png').convert('L'); W,H=im.size
cr=im.crop((int(W*x0),int(H*y0),int(W*x1),int(H*y1)))
if cr.size[0]>mw: cr=cr.resize((mw,int(cr.size[1]*mw/cr.size[0])),Image.LANCZOS)
o=OUT+f'{c}_{p}_{x0}_{y0}_{x1}_{y1}.png'; cr.save(o); print(o,cr.size)
