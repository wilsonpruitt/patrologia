# zoom2.py <copy> <out> id... : native-resolution crops (1000x120) of selected flags on <copy> (box via s262 OCR match or neighbor)
import sys,csv,os
from sweep import *
from PIL import Image,ImageDraw
cp=sys.argv[1]; out=sys.argv[2]; ids=sys.argv[3:]
rows={r['id']:r for r in csv.DictReader(open(S+'flags-raw.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
T=tei_tokens('11552')
for t in T: t['k']=fold(t['t'])
T=[t for t in T if t['k']]
parts=[]
for fid in ids:
    r=rows[fid]; pg=int(r['page']); i=int(r['tokidx'])
    A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
    B=ocr_tokens('pl196-s262',pg); read,ins=match_page(A,B)
    j=ai
    while j>0 and (read[j] is None or read[j][1] is None): j-=1
    b=read[j][1]
    im=Image.open(ROOT+f'raw/scans/victorine-c4/{cp}/c{pg:04d}.png').convert('L')
    if cp!='s262':
        # locate via same text in other copy OCR
        B2=ocr_tokens('pl196-'+cp,pg); r2,_=match_page(A,B2); j2=ai
        while j2>0 and (r2[j2] is None or r2[j2][1] is None): j2-=1
        b=r2[j2][1]
    cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2; W=1000; H=120
    x0=max(0,min(im.size[0]-W,cx-W//2)); parts.append((f"{fid} {r['col']} TEI={r['tei']} alt={r['alt']}",im.crop((x0,cy-H//2,x0+W,cy+H//2))))
o=Image.new('L',(1000,sum(p[1].size[1]+14 for p in parts)),255); d=ImageDraw.Draw(o); y=0
for s,i in parts: d.text((2,y),s,fill=0); y+=14; o.paste(i,(0,y)); y+=i.size[1]
o.save(out); print(o.size)
