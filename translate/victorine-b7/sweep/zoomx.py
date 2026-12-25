# usage: zoomx.py out.png "copy|page|substring|nth|W" ... : 3x enlarged crop around the nth OCR hit of substring in copy's own OCR
import sys,json
from PIL import Image,ImageDraw
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/sweep-data/ocr/'
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/'
out=sys.argv[1]; parts=[]
for spec in sys.argv[2:]:
    c,pg,sub,nth,W=spec.split('|'); nth=int(nth); W=int(W)
    d=json.load(open(S+f'pl176-{c}/c{pg}.json')); hits=[w for w in d['words'] if sub.lower() in w['t'].lower()]
    if len(hits)<=nth: parts.append((spec+' NONE',None)); continue
    w=hits[nth]; im=Image.open(R+f'{c}/c{pg}.png').convert('L')
    cx=w['x']+w['w']//2; cy=w['y']+w['ht']//2; x0=max(0,min(im.width-W,cx-W//2))
    cr=im.crop((x0,cy-30,x0+W,cy+34)); cr=cr.resize((W*3,64*3),Image.LANCZOS); parts.append((spec,cr))
Wd=max([i.size[0] for _,i in parts if i] or [300]); H=sum(14 if i is None else i.size[1]+16 for _,i in parts)
o=Image.new('L',(Wd,H),255); d=ImageDraw.Draw(o); y=0
for l,i in parts:
    d.text((2,y),l,fill=0); y+=14
    if i is not None: o.paste(i,(0,y)); y+=i.size[1]+2
o.save(out); print(out,o.size)
