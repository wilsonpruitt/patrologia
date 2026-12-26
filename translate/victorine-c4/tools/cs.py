# cs.py copy pdf out p,p,p... : contact sheet of top corners (left 30% + right 30%) from 110dpi renders
import sys,subprocess,os
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/lowres/'
cp,pdf,out=sys.argv[1],sys.argv[2],sys.argv[3]; pages=[int(x) for x in sys.argv[4].split(',')]
tmp=R+cp; os.makedirs(tmp,exist_ok=True); rows=[]
for p in pages:
    o=f'{tmp}/p{p}'
    if not os.path.exists(o+'.png'):
        subprocess.run(['pdftoppm','-r','110','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,o],check=True)
    im=Image.open(o+'.png').convert('L'); W,H=im.size
    a=im.crop((0,int(H*0.035),int(W*0.22),int(H*0.085))); b=im.crop((int(W*0.78),int(H*0.035),W,int(H*0.085)))
    s=Image.new('L',(a.size[0]+b.size[0]+60,a.size[1]),255); s.paste(a,(45,0)); s.paste(b,(50+a.size[0],0))
    ImageDraw.Draw(s).text((2,8),str(p),fill=0); rows.append(s)
w=max(r.size[0] for r in rows); h=sum(r.size[1] for r in rows)
o=Image.new('L',(w,h),255); y=0
for r in rows: o.paste(r,(0,y)); y+=r.size[1]
o=o.resize((o.size[0]*2,o.size[1]*2)); o.save(out); print(o.size)
