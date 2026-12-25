import sys,json
from common import *
from PIL import Image,ImageDraw
def find(copy,page,sub,nth=0):
    d=json.load(open(S+f'ocr/{copy}/c{page}.json'))
    hits=[w for w in d['words'] if sub.lower() in w['t'].lower()]
    return hits[nth] if len(hits)>nth else None
def crop(copy,page,w,W=1500,H=110):
    im=Image.open(ROOT+f'raw/scans/victorine-c2/{copy.split("-")[1]}/c{page:04d}.png').convert('L')
    cx=w['x']+w['w']//2; cy=w['y']+w['ht']//2
    x0=max(0,cx-W//2); return im.crop((x0,cy-H//2,x0+W,cy+H//2))
if __name__=='__main__':
    out=sys.argv[1]; parts=[]
    for spec in sys.argv[2:]:
        page,sub,nth=spec.split('|'); page=int(page); nth=int(nth)
        parts.append((spec,None))
        for c in ('pl176-b54','pl176-g05'):
            w=find(c,page,sub,nth)
            if w is None: parts.append((c+' none',None)); continue
            parts.append((c,crop(c,page,w)))
    Wd=max([i.size[0] for _,i in parts if i] or [800]); Ht=sum(14 if i is None else i.size[1]+4 for _,i in parts)
    o=Image.new('L',(Wd,Ht),255); d=ImageDraw.Draw(o); y=0
    for l,i in parts:
        d.text((2,y),l,fill=0); y+=14
        if i is not None: o.paste(i,(0,y)); y+=i.size[1]+4
    o.save(out)
