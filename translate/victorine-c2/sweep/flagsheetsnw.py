import sys,json,csv
from sweep import *
from PIL import Image,ImageDraw
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicC2/sheetsnw/'
os.makedirs(OUT,exist_ok=True)
rawrows={r['id']:r for r in csv.DictReader(open(S+'flags-raw.tsv'),delimiter='\t')}
crops=[]; n=0
for idno in WORKS:
    T,fl=run(idno)
    cache={}
    for f in fl:
        n+=1; fid=f'F{n:03d}'
        if (not rawrows[fid]['b54'].endswith('(=)')) or f['typ']!='nonword': continue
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
            full=Image.open(ROOT+f'raw/scans/victorine-c2/b54/c{pg:04d}.png').convert('L')
            cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2; x0=max(0,cx-380); im=full.crop((x0,cy-30,x0+760,cy+26))
        crops.append((fid,f,im,rawrows[fid]))
PER=14
for s in range(0,len(crops),PER):
    part=crops[s:s+PER]; H=len(part)*72
    o=Image.new('L',(800,H),255); d=ImageDraw.Draw(o); y=0
    for fid,f,im,r in part:
        d.text((2,y),f"{fid} {f['col']} {f['typ']} TEI=[{f['tei']}] reprints=[{f['alt']}] b54=TEI",fill=0); y+=14
        o.paste(im,(16,y)); y+=58
    o.save(OUT+f'sheet{s//PER+1:02d}.png')
json.dump([c[0] for c in crops],open(OUT+'ids.json','w'))
print(len(crops),(len(crops)+PER-1)//PER)
