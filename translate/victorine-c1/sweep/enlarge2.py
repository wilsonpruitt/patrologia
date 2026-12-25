import sys
from sweep import *
from PIL import Image,ImageDraw
ids=set(sys.argv[1:])
T,fl=run('11527')
cache={};imgs=[]
for n,f in enumerate(fl,1):
    fid=f'F{n:03d}'
    if fid not in ids: continue
    pg=f['page'];i=f['i']
    A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
    B=ocr_tokens('pl196-s262',pg); read,ins=match_page(A,B)
    j=ai
    while j>0 and (read[j] is None or read[j][1] is None): j-=1
    b=read[j][1]
    im=Image.open(ROOT+f'raw/scans/victorine-c1/s262/c{int(pg):04d}.png').convert('L')
    cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2
    c=im.crop((max(0,cx-300),cy-70,cx+300,cy+70)).resize((1500,350),Image.LANCZOS)
    d=ImageDraw.Draw(c); d.text((2,2),f"{fid} {f['col']} TEI[{f['tei']}] alt[{f['alt']}]",fill=0)
    imgs.append(c)
M=Image.new('L',(1500,355*len(imgs)),255)
for k,c in enumerate(imgs): M.paste(c,(0,355*k))
M.save('/private/tmp/claude-501/s/826141793762/scratchpad/c1/enl.png'); print(len(imgs))
