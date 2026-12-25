# usage: flagview.py [ids...] : sheets of b54 line crops (one row per flag, 16 per sheet) from flags-raw order; writes scratch/vicB7-setup/fv/fvNN.png
import sys,csv
from sweep import *
from PIL import Image,ImageDraw
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicB7-setup/fv/'
os.makedirs(OUT,exist_ok=True)
rows={r['id']:r for r in csv.DictReader(open(S+'flags-raw.tsv'),delimiter='\t')}
want=sys.argv[1:] or list(rows)
T,fl=run('11072'); cache={}; items=[]
for n,f in enumerate(fl,1):
    fid=f'F{n:03d}'
    if fid not in want: continue
    pg=f['page']; i=f['i']; A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
    if ('b',pg) not in cache: cache[('b',pg)]=match_page(A,ocr_tokens('pl176-b54',pg))
    read,ins=cache[('b',pg)]
    j=ai
    while j>0 and (read[j] is None or read[j][1] is None): j-=1
    b=read[j][1] if read[j] and read[j][1] else None
    if b is None: im=Image.new('L',(1000,60),200)
    else:
        img=Image.open(ROOT+f'raw/scans/victorine-b7/b54/c{pg}.png').convert('L')
        cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2; x0=max(0,min(img.width-1000,cx-500)); im=img.crop((x0,cy-32,x0+1000,cy+28))
    items.append((fid,f,im))
PER=16
for s in range(0,len(items),PER):
    part=items[s:s+PER]; o=Image.new('L',(1000,len(part)*78),255); d=ImageDraw.Draw(o); y=0
    for fid,f,im in part:
        d.text((2,y),f"{fid} {f['col']} {f['typ']} TEI=[{f['tei']}] alt=[{f['alt'][:30]}]",fill=0); y+=14; o.paste(im,(0,y)); y+=64
    o.save(OUT+f'fv{s//PER+1:02d}.png')
print(len(items),(len(items)+PER-1)//PER)
