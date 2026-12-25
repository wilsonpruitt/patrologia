import sys
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c2/'
cps=sys.argv[1].split(','); cols=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
rows=[]
for c in cols:
    for cp in cps:
        try: im=Image.open(R+f'{cp}/c{c:04d}.png').convert('L')
        except Exception as e: continue
        W,H=im.size
        strip=im.crop((0,int(H*0.02),W,int(H*0.075)))
        strip=strip.resize((strip.size[0]//2,strip.size[1]//2))
        rows.append((f'{cp} {c}',strip))
w=max(s.size[0] for _,s in rows); h=sum(s.size[1]+12 for _,s in rows)
o=Image.new('L',(w,h),255); d=ImageDraw.Draw(o); y=0
for lab,s in rows:
    d.text((2,y),lab,fill=0); y+=12; o.paste(s,(0,y)); y+=s.size[1]
o.save(out); print(o.size)
