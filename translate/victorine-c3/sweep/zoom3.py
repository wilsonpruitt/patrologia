# zoom3.py <out> copy|page|word|nth|scale ... : tight crop around OCR word (nth match) of copy, scaled
import sys,json
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/'
out=sys.argv[1]; parts=[]
for spec in sys.argv[2:]:
    cp,pg,sub,nth,sc=spec.split('|'); pg=int(pg); nth=int(nth); sc=float(sc)
    d=json.load(open(R+f'sweep-data/ocr/pl196-{cp}/c{pg:04d}.json'))
    hits=[w for w in d['words'] if sub.lower() in w['t'].lower()]
    if len(hits)<=nth: print('none',spec); continue
    w=hits[nth]; im=Image.open(R+f'{cp}/c{pg:04d}.png').convert('L')
    cx=w['x']+w['w']//2; cy=w['y']+w['ht']//2; W=520; H=120
    x0=max(0,min(im.size[0]-W,cx-W//2)); c=im.crop((x0,cy-H//2,x0+W,cy+H//2)); c=c.resize((int(W*sc),int(H*sc)),Image.LANCZOS); parts.append((spec,c))
Wd=max(p[1].size[0] for p in parts); o=Image.new('L',(Wd,sum(p[1].size[1]+14 for p in parts)),255); d=ImageDraw.Draw(o); y=0
for s,i in parts: d.text((2,y),s,fill=0); y+=14; o.paste(i,(0,y)); y+=i.size[1]
o.save(out); print(o.size)
