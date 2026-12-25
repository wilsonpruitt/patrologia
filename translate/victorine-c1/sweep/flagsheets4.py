import sys,json,csv
from sweep import *
from PIL import Image,ImageDraw
CP=['pl196-u0196','pl196-g104','pl196-cur','pl196-s262']
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/c1/sheets/'
os.makedirs(OUT,exist_ok=True)
rows=[]; crops=[]
n=0
for idno in WORKS:
    T,fl=run(idno)
    cache={}
    for f in fl:
        n+=1; fid=f'F{n:03d}'
        pg=f['page']; i=f['i']
        A=[t for t in T if t['page']==pg]; ai=A.index(T[i]) if T[i] in A else None
        reads={}; ims=[]
        for c in CP:
            key=(c,pg)
            if key not in cache:
                B=ocr_tokens(c,pg); cache[key]=match_page(A,B)
            read,ins=cache[key]
            r=read[ai]
            txt='(absent)' if (r and r[0]=='del') else (r[1]['t'] if r and r[1] else '?')
            reads[c]=txt if not (r and r[0]=='eq') else txt+' (=)'
            j=ai
            while j>0 and (read[j] is None or read[j][1] is None): j-=1
            b=read[j][1] if read[j] and read[j][1] else None
            if b is None:
                ims.append((c,Image.new('L',(760,56),200))); continue
            im=Image.open(ROOT+f'raw/scans/victorine-c1/{c.split("-")[1]}/c{int(pg):04d}.png').convert('L')
            cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2
            x0=max(0,cx-380); ims.append((c,im.crop((x0,cy-30,x0+760,cy+26))))
        rows.append([fid,idno,f['col'],f['typ'],f['tei'],f['alt'],f['ncop'],f['eq'],';'.join(x[3:] for x in f['copies']),reads['pl196-u0196'],reads['pl196-g104'],reads['pl196-cur'],reads['pl196-s262']])
        crops.append((fid,f,ims))

with open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-c1/sweep-data/flags-raw.tsv','w') as o:
    o.write('id\twork\tcol\ttype\ttei\talt\tn_against\tn_agree\twhich\tu0196\tg104\tcur\ts262\n')
    for r in rows: o.write('\t'.join(map(str,r))+'\n')
W,H=500,58
COLS,ROWS=3,18
IDS=set('F011 F012 F022 F038 F041 F043 F045 F058 F073 F096 F099 F106 F143 F144 F145 F153 F174 F176 F196 F207 F228 F231 F234 F248 F256 F268 F276 F277 F447 F484 F493 F494 F507 F508 F509 F518 F519 F520 F521 F524 F530 F534 F536 F542 F561 F607 F346 F347 F385 F429 F454 F345 F339 F361 F269 F130'.split())
sel=[k for k,(fid,f,ims) in enumerate(crops) if fid in IDS]
crops=[crops[k] for k in sel]; print('selected',len(crops))
open(OUT+'sel2_ids.txt','w').write('\n'.join(c[0] for c in crops))
per=COLS*ROWS
for s0 in range(0,len(crops),per):
    part=crops[s0:s0+per]
    o=Image.new('L',(COLS*(W+8),ROWS*H),255); d=ImageDraw.Draw(o)
    for k,(fid,f,ims) in enumerate(part):
        r,c=divmod(k,COLS); x=c*(W+8); y=r*H
        im=[i for cc,i in ims if cc=='pl196-s262'][0]
        w,h=im.size
        # centre crop to W wide
        cx=w//2; im2=im.crop((max(0,cx-W//2),0,max(0,cx-W//2)+W,h))
        d.text((x+1,y),f"{fid} {f['col']} [{f['tei'][:18]}] alt[{f['alt'][:18]}]",fill=0)
        o.paste(im2,(x,y+11))
    o.save(OUT+f'w{s0//per+1:02d}.png')
print(len(crops))
