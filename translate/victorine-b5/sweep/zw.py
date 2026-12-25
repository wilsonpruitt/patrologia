# usage: zw.py out.png "page|substr|nth|copies(comma, default g135,u175,g37)" ...   stacked native-resolution crops around the OCR word
import sys,json
from PIL import Image,ImageDraw
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b5/sweep-data/'
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b5/'
def find(copy,page,sub,nth):
    d=json.load(open(S+f'ocr/pl175-{copy}/c{page}.json'))
    hits=[w for w in d['words'] if sub.lower() in w['t'].lower()]
    return hits[nth] if len(hits)>nth else None
parts=[]
for spec in sys.argv[2:]:
    f=spec.split('|'); page,sub,nth=int(f[0]),f[1],int(f[2]); cps=(f[3] if len(f)>3 else 'g135,u175,g37').split(',')
    parts.append((spec,None))
    for c in cps:
        w=find(c,page,sub,nth)
        if w is None: parts.append((c+' none',None)); continue
        im=Image.open(R+f'{c}/c{page}.png').convert('L')
        cx=w['x']+w['w']//2; cy=w['y']+w['ht']//2; x0=max(0,cx-700)
        parts.append((c,im.crop((x0,cy-48,x0+1400,cy+48))))
Wd=max([i.size[0] for _,i in parts if i] or [800]); Ht=sum(14 if i is None else i.size[1]+4 for _,i in parts)
o=Image.new('L',(Wd,Ht),255); d=ImageDraw.Draw(o); y=0
for l,i in parts:
    d.text((2,y),l,fill=0); y+=14
    if i is not None: o.paste(i,(0,y)); y+=i.size[1]+4
o.save(sys.argv[1])
