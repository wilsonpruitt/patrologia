# zoom.py copy odd cx cy [w h scale] : native-pixel crop centred on (cx,cy), upscaled
import sys
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/'
cp,odd=sys.argv[1],sys.argv[2]; cx,cy=int(sys.argv[3]),int(sys.argv[4])
w=int(sys.argv[5]) if len(sys.argv)>5 else 500; h=int(sys.argv[6]) if len(sys.argv)>6 else 110; s=float(sys.argv[7]) if len(sys.argv)>7 else 2.5
im=Image.open(R+f'{cp}/c{int(odd):04d}.png').convert('L')
c=im.crop((cx-w//2,cy-h//2,cx+w//2,cy+h//2)); c=c.resize((int(w*s),int(h*s)),Image.LANCZOS)
c.save('/private/tmp/claude-501/s/826141793762/scratchpad/z.png'); print(c.size)
