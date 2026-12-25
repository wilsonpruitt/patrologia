# usage: strips.py <copy> <odd page> <part 0-2>  -> scratch/strips/<copy>_<page>_<part>.png (a third of the page, whole width)
import sys
from PIL import Image
ROOT='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicB7-setup/strips/'
import os; os.makedirs(OUT,exist_ok=True)
c,p,k=sys.argv[1],sys.argv[2],int(sys.argv[3])
im=Image.open(ROOT+f'{c}/c{p}.png').convert('L'); W,H=im.size
y0=int(H*0.02); y1=int(H*0.98); h=(y1-y0)//3
a=y0+k*h-(40 if k else 0); b=y0+(k+1)*h+(40 if k<2 else 0)
o=OUT+f'{c}_{p}_{k}.png'; im.crop((0,a,W,b)).save(o); print(o)
