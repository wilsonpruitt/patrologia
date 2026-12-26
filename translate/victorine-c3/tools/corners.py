# contact sheet of top corners from lowres pngs: corners.py copy p0 p1 out
import sys
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/lowres/'
cp,p0,p1,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
rows=[]
for p in range(p0,p1+1):
    try: im=Image.open(R+f'{cp}/p{p}.png').convert('L')
    except: continue
    W,H=im.size
    a=im.crop((0,int(H*0.02),int(W*0.3),int(H*0.075))); b=im.crop((int(W*0.7),int(H*0.02),W,int(H*0.075)))
    s=Image.new('L',(a.size[0]+b.size[0]+60,a.size[1]),255); s.paste(a,(55,0)); s.paste(b,(60+a.size[0],0))
    ImageDraw.Draw(s).text((2,10),str(p),fill=0)
    rows.append(s)
w=max(r.size[0] for r in rows); h=sum(r.size[1] for r in rows)
o=Image.new('L',(w,h),255); y=0
for r in rows: o.paste(r,(0,y)); y+=r.size[1]
o.save(out); print(o.size)
