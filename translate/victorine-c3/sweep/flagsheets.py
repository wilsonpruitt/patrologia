# flagsheets.py <name> <idfile|rule> : contact sheets of s262 crops for selected flags
import sys,json,csv,os
from sweep import *
from PIL import Image,ImageDraw
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/c3flags/'; os.makedirs(OUT,exist_ok=True)
name=sys.argv[1]; ids=set(l.strip() for l in open(sys.argv[2]) if l.strip())
rows=[r for r in csv.DictReader(open(S+'flags-raw.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE) if r['id'] in ids]
T=tei_tokens('11526')
for t in T: t['k']=fold(t['t'])
T=[t for t in T if t['k']]
cache={}; items=[]
W=1150; H=72; SC=0.7
for r in rows:
    pg=int(r['page']); i=int(r['tokidx'])
    A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
    if pg not in cache:
        B=ocr_tokens('pl196-s262',pg); cache[pg]=(match_page(A,B),Image.open(ROOT+f'raw/scans/victorine-c3/s262/c{pg:04d}.png').convert('L'))
    (read,ins),im=cache[pg]
    j=ai
    while j>0 and (read[j] is None or read[j][1] is None): j-=1
    b=read[j][1] if read[j] and read[j][1] else None
    if b is None: items.append((r,Image.new('L',(int(W*SC),int(H*SC)),200))); continue
    cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2
    x0=max(0,min(im.size[0]-W,cx-W//2)); items.append((r,im.crop((x0,cy-H//2-4,x0+W,cy+H//2-4)).resize((int(W*SC),int(H*SC)),Image.LANCZOS)))
PER=12
for s in range(0,len(items),PER):
    part=items[s:s+PER]; Ht=sum(16+int(H*SC)+2 for _ in part)
    o=Image.new('L',(int(W*SC),Ht),255); d=ImageDraw.Draw(o); y=0
    for r,im in part:
        d.text((2,y+1),f"{r['id']} {r['col']} {r['type']} TEI=[{r['tei']}] alt=[{r['alt']}] u={r['u0196']} g={r['g104']} c={r['cur']} s={r['s262']}",fill=0); y+=16
        o.paste(im,(0,y)); y+=int(H*SC)+2
    o.save(OUT+f'{name}{s//PER+1:02d}.png')
print(len(items),(len(items)+PER-1)//PER)
