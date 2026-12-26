# cs2.py copy pdf out p0 p1 : dense contact sheet of the two top-corner numbers for pages p0..p1
import sys,subprocess,os
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/lowres/'
cp,pdf,out,p0,p1=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); step=int(sys.argv[6]) if len(sys.argv)>6 else 1
Y0=float(sys.argv[7]) if len(sys.argv)>7 else 0.043; HF=float(sys.argv[8]) if len(sys.argv)>8 else 0.032
tmp=R+cp; os.makedirs(tmp,exist_ok=True); rows=[]
for p in range(p0,p1+1,step):
    o=f'{tmp}/p{p}'
    if not os.path.exists(o+'.png'):
        subprocess.run(['pdftoppm','-r','110','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,o],check=True)
    im=Image.open(o+'.png').convert('L'); W,H=im.size
    ya=int(H*Y0); hh=int(H*HF)
    hh=max(hh,8)
    a=im.crop((int(W*0.04),ya,int(W*0.22),ya+hh)); b=im.crop((int(W*0.78),ya,int(W*0.96),ya+hh))
    s=Image.new('L',(a.size[0]+b.size[0]+80,hh),255); s.paste(a,(40,0)); s.paste(b,(60+a.size[0],0))
    ImageDraw.Draw(s).text((2,5),str(p),fill=0); rows.append(s)
w=max(r.size[0] for r in rows); h=len(rows)*hh
o=Image.new('L',(w,h),255)
for i,r in enumerate(rows): o.paste(r,(0,i*hh))
o=o.resize((int(o.size[0]*1.5),int(o.size[1]*1.5)),Image.LANCZOS); o.save(out); print(o.size)
