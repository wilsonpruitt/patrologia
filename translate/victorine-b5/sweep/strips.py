# usage: strips.py <copy> <odd page> <part 0-1>  -> scratch/strips/<copy>_<page>_<part>.png (a half of the page, whole width, 1400 px wide)
import sys,os
from PIL import Image
ROOT='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b5/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicB14-setup/strips/'
os.makedirs(OUT,exist_ok=True)
c,p,k=sys.argv[1],sys.argv[2],int(sys.argv[3])
im=Image.open(ROOT+f'{c}/c{p}.png').convert('L'); W,H=im.size
y0=int(H*0.015); y1=int(H*0.985); h=(y1-y0)//2
a=y0+k*h-(30 if k else 0); b=y0+(k+1)*h+(30 if k<1 else 0)
cr=im.crop((0,a,W,b)); cr=cr.resize((1400,int(cr.height*1400/W)),Image.LANCZOS)
o=OUT+f'{c}_{p}_{k}.png'; cr.save(o); print(o)
