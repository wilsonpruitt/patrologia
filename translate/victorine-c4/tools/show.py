# show.py copy odd out [fx0 fy0 fx1 fy1] [width] : crop (fractions of page) to out png at given width
import sys
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/'
cp,odd,out=sys.argv[1],sys.argv[2],sys.argv[3]
f=[float(x) for x in sys.argv[4:8]] if len(sys.argv)>=8 else [0,0,1,1]
w=int(sys.argv[8]) if len(sys.argv)>8 else 1400
im=Image.open(R+f'{cp}/c{int(odd):04d}.png' if not str(odd).endswith('r') else R+f'{cp}/c{odd}.png').convert('L'); W,H=im.size
c=im.crop((int(W*f[0]),int(H*f[1]),int(W*f[2]),int(H*f[3])))
c=c.resize((w,int(c.size[1]*w/c.size[0])),Image.LANCZOS); c.save(out); print(im.size,c.size)
