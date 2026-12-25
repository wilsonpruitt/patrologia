import sys,json,csv
from sweep import *
from PIL import Image,ImageDraw
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicB9/sheetsEq/'
os.makedirs(OUT,exist_ok=True)
rawrows={r['id']:r for r in csv.DictReader(open(S+'flags-raw.tsv'),delimiter='\t')}
crops=[]; n=0
for idno in WORKS:
    T,fl=run(idno)
    cache={}
    for f in fl:
        n+=1; fid=f'F{n:03d}'
        if not rawrows[fid]['b54'].endswith('(=)'): continue
        pg=f['page']; i=f['i']
        A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
        c='pl176-b54'
        if (c,pg) not in cache: cache[(c,pg)]=match_page(A,ocr_tokens(c,pg))
        read,ins=cache[(c,pg)]
        j=ai
        while j>0 and (read[j] is None or read[j][1] is None): j-=1
        b=read[j][1] if read[j] and read[j][1] else None
        if b is None: im=Image.new('L',(760,56),200)
        else:
            full=Image.open(ROOT+f'raw/scans/victorine-b9/b54/c{pg}.png').convert('L')
            cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2; x0=max(0,cx-380); im=full.crop((x0,cy-30,x0+760,cy+26))
        crops.append((fid,f,im,rawrows[fid]))
PER=30
for s0 in range(0,len(crops),PER):
    part=crops[s0:s0+PER]
    o=Image.new('L',(1600,((len(part)+1)//2)*60),255); d=ImageDraw.Draw(o)
    for k,(fid,f,im,r) in enumerate(part):
        X=(k%2)*800; Y=(k//2)*60
        d.text((X+2,Y),f"{fid} {f['col']} {f['typ']} TEI=[{f['tei']}] alt=[{f['alt'][:40]}]",fill=0)
        o.paste(im.crop((100,8,700,56)),(X+16,Y+12))
    o.save(OUT+f'sheet{s0//PER+1:02d}.png')
print(len(crops),(len(crops)+PER-1)//PER)
