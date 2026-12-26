# headsheet.py : contact sheets of every 'CAPUT'/'LIBER'/'PROLOGUS' head on s262 (from OCR boxes), 300 dpi crops
import json,glob,os,re
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/heads/'; os.makedirs(OUT,exist_ok=True)
items=[]
for f in sorted(glob.glob(R+'sweep-data/ocr/pl196-s262/c*.json')):
    d=json.load(open(f)); pg=int(os.path.basename(f)[1:5])
    seen=set()
    for w in d['words']:
        t=w['t'].strip('.,;:')
        if t.isupper() and len(t)>=4 and w['ht']>=25 and t.startswith(('CAPUT','CAPDT','CAPUI','CAPUF','PROLOG','LIBER','PRIMUS')):
            key=(w['h'],w['y']//80)
            if key in seen: continue
            seen.add(key); items.append((pg,w))
print(len(items))
rows=[]
for pg,w in items:
    im=Image.open(R+f's262/c{pg:04d}.png').convert('L'); W,H=im.size
    cx=w['x']+w['w']//2
    x0=max(0,min(W-1000,cx-500)); y0=max(0,w['y']-20)
    c=im.crop((x0,y0,x0+1000,y0+190)).resize((650,124),Image.LANCZOS)
    s=Image.new('L',(650,140),255); s.paste(c,(0,16)); ImageDraw.Draw(s).text((2,2),f'{pg} half{w["h"]} y{w["y"]} [{w["t"]}]',fill=0); rows.append(s)
PER=9
for i in range(0,len(rows),PER):
    part=rows[i:i+PER]; o=Image.new('L',(650,140*len(part)),255)
    for j,r in enumerate(part): o.paste(r,(0,140*j))
    o.save(OUT+f'h{i//PER+1:02d}.png')
print(len(rows),(len(rows)+PER-1)//PER)
