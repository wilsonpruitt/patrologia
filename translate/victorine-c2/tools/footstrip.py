import sys
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c2/b54/'
pages=[int(x) for x in sys.argv[1].split(',')]; out=sys.argv[2]
frac=float(sys.argv[3]) if len(sys.argv)>3 else 0.24
rows=[]
for p in pages:
    im=Image.open(R+f'c{p:04d}.png').convert('L'); W,H=im.size
    s=im.crop((0,int(H*(1-frac-0.04)),W,int(H*0.97)))
    s=s.resize((1300,int(s.size[1]*1300/W)))
    rows.append((p,s))
h=sum(s.size[1]+14 for _,s in rows)
o=Image.new('L',(1300,h),255); d=ImageDraw.Draw(o); y=0
for p,s in rows:
    d.text((4,y),f'page {p}/{p+1}',fill=0); y+=14; o.paste(s,(0,y)); y+=s.size[1]
o.save(out); print(o.size)
