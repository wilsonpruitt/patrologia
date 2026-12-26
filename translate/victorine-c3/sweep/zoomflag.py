# zoomflag.py <copy> <odd page> <word-substring> [nth] -> crop at 1x around the OCR word of that copy, plus the same for s262 neighbors
import sys,json
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/c3flags/'
specs=sys.argv[1:]
rows=[]
for spec in specs:
    cp,pg,sub,nth=spec.split('|'); pg=int(pg); nth=int(nth)
    d=json.load(open(R+f'sweep-data/ocr/pl196-{cp}/c{pg:04d}.json'))
    hits=[w for w in d['words'] if sub.lower() in w['t'].lower()]
    if len(hits)<=nth: print('none',spec); continue
    w=hits[nth]; im=Image.open(R+f'{cp}/c{pg:04d}.png').convert('L')
    cx=w['x']+w['w']//2; cy=w['y']+w['ht']//2; W=1000; H=150
    x0=max(0,min(im.size[0]-W,cx-W//2)); rows.append((spec,im.crop((x0,cy-H//2,x0+W,cy+H//2))))
o=Image.new('L',(1000,sum(r[1].size[1]+14 for r in rows)),255); d=ImageDraw.Draw(o); y=0
for s,i in rows: d.text((2,y),s,fill=0); y+=14; o.paste(i,(0,y)); y+=i.size[1]
o.save(OUT+'zoom.png'); print(o.size)
