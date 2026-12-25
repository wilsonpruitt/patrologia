# usage: crop.py <copy> <odd page> <substring> <nth> [W=1500] [H=330] [outname] : crop of the plate page around the nth OCR hit of substring (OCR of the SAME copy), several lines tall
import sys,json
from PIL import Image
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/sweep-data/ocr/'
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/'
c,p,sub,nth=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); W=int(sys.argv[5]) if len(sys.argv)>5 else 1500; H=int(sys.argv[6]) if len(sys.argv)>6 else 330
out=sys.argv[7] if len(sys.argv)>7 else 'crop'
d=json.load(open(S+f'pl176-{c}/c{p}.json'))
hits=[w for w in d['words'] if sub.lower() in w['t'].lower()]
w=hits[nth]; im=Image.open(R+f'{c}/c{p}.png').convert('L')
cx=w['x']+w['w']//2; cy=w['y']+w['ht']//2
x0=max(0,min(im.width-W,cx-W//2)); y0=max(0,cy-H//2)
o='/private/tmp/claude-501/s/826141793762/scratchpad/vicB7-setup/'+out+'.png'
im.crop((x0,y0,x0+W,y0+H)).save(o); print(o,len(hits),w['t'],(cx,cy))
