import sys
from PIL import Image
# zoom.py copy odd cx cy [w h scale]  centre in page pixels, saves enlarged crop
cp,odd,cx,cy=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
w=int(sys.argv[5]) if len(sys.argv)>5 else 700; h=int(sys.argv[6]) if len(sys.argv)>6 else 120; s=float(sys.argv[7]) if len(sys.argv)>7 else 2
im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c2/{cp}/c{odd:04d}.png').convert('L')
c=im.crop((max(0,cx-w//2),max(0,cy-h//2),cx+w//2,cy+h//2)); c=c.resize((int(c.size[0]*s),int(c.size[1]*s)),Image.LANCZOS)
out=f'/private/tmp/claude-501/s/826141793762/scratchpad/vicC2/z_{cp}_{odd}_{cx}_{cy}.png'; c.save(out); print(out)
