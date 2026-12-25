# usage: zoomm.py out.png "page|substring|nth" ... : for each spec stack a crop (1000x84) of b54, u0176, u176 around the nth OCR hit of substring (hit searched in each copy's own OCR)
import sys,json
from PIL import Image,ImageDraw
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/sweep-data/ocr/'
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/'
out=sys.argv[1]; parts=[]
for spec in sys.argv[2:]:
    pg,sub,nth=spec.split('|'); nth=int(nth); parts.append((spec,None))
    for c in ('b54','u0176','u176'):
        d=json.load(open(S+f'pl176-{c}/c{pg}.json')); hits=[w for w in d['words'] if sub.lower() in w['t'].lower()]
        if len(hits)<=nth: parts.append((c+' none',None)); continue
        w=hits[nth]; im=Image.open(R+f'{c}/c{pg}.png').convert('L')
        cx=w['x']+w['w']//2; cy=w['y']+w['ht']//2; x0=max(0,min(im.width-1000,cx-500))
        parts.append((c,im.crop((x0,cy-42,x0+1000,cy+42))))
H=sum(14 if i is None else i.size[1]+16 for _,i in parts); o=Image.new('L',(1000,H),255); d=ImageDraw.Draw(o); y=0
for l,i in parts:
    d.text((2,y),l,fill=0); y+=14
    if i is not None: o.paste(i,(0,y)); y+=i.size[1]+2
o.save(out); print(out,o.size)
