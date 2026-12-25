import sys
from sweep import *
from PIL import Image,ImageDraw
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicB3-setup/sheets/'
rows={r.split('\t')[0]:r.rstrip('\n').split('\t') for r in open(S+'flags-raw.tsv')}
want=sys.argv[2:]; CP=['pl196-s262','pl196-u0196']
# rebuild flags in same order
n=0; allf={}
for idno in WORKS:
    T,fl=run(idno)
    for f in fl:
        n+=1; allf[f'F{n:03d}']=(T,f)
parts=[]
for fid in want:
    T,f=allf[fid]; pg=f['page']; i=f['i']
    A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
    parts.append(('label',f'{fid} {f["col"]} TEI={f["tei"]}'))
    for c in CP:
        B=ocr_tokens(c,pg); read,ins=match_page(A,B)
        j=ai
        while j>0 and (read[j] is None or read[j][1] is None): j-=1
        b=read[j][1]
        im=Image.open(ROOT+f'raw/scans/victorine-b8/{c.split("-")[1]}/c{int(pg):04d}.png').convert('L')
        cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2
        x0=max(0,cx-500)
        parts.append((c,im.crop((x0,cy-55,x0+1000,cy+45))))
H=sum(16 if isinstance(p[1],str) else p[1].size[1]+4 for p in parts)
o=Image.new('L',(1010,H),255); d=ImageDraw.Draw(o); y=0
for k,v in parts:
    if isinstance(v,str): d.text((2,y),v,fill=0); y+=16
    else: o.paste(v,(5,y)); y+=v.size[1]+4
o.save(OUT+sys.argv[1]); print(o.size)
