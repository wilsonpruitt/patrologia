import sys
from PIL import Image
# usage: crop.py copy odd part(1..3) [out]  parts = thirds with overlap, full width, native 300dpi
cp,odd,part=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c2/{cp}/c{odd:04d}.png').convert('L'); W,H=im.size
n=int(sys.argv[4]) if len(sys.argv)>4 else 2
h=H/n; y0=int(max(0,(part-1)*h-40)); y1=int(min(H,part*h+40))
out=f'/private/tmp/claude-501/s/826141793762/scratchpad/vicC2/v_{cp}_{odd}_{part}.png'
im.crop((0,y0,W,y1)).save(out); print(out)
