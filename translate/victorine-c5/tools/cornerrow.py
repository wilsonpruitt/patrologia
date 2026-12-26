# cornerrow.py out cols K_u0176 K_u176 K_g05 : left-corner crop of odd columns from three reprints side by side
import sys,subprocess,os
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/'
PD={'u0176':R+'pl176/patrologiaecursu0176mign.pdf','u176':R+'pl176/patrologiaecursu176mign.pdf','g05':R+'pl176/patrologiaecurs05migngoog.pdf'}
S='/private/tmp/claude-501/s/826141793762/scratchpad/c5setup/low/'
out=sys.argv[1]; cols=[int(x) for x in sys.argv[2].split(',')]; K=dict(zip(['u0176','u176','g05'],[int(x) for x in sys.argv[3:6]]))
rows=[]
for c in cols:
    ims=[]
    for cp in ['u0176','u176','g05']:
        p=(c+K[cp])//2; o=f'{S}{cp}-p{p}'
        if not os.path.exists(o+'.png'): subprocess.run(['pdftoppm','-r','90','-gray','-png','-singlefile','-f',str(p),'-l',str(p),PD[cp],o],check=True)
        im=Image.open(o+'.png'); W,H=im.size
        ims.append(im.crop((0,int(H*0.02),int(W*0.45),int(H*0.10))))
    w=sum(i.size[0]+8 for i in ims); t=Image.new('L',(w,ims[0].size[1]+12),255); d=ImageDraw.Draw(t); x=0
    for cp,i in zip(['u0176','u176','g05'],ims): d.text((x,0),f'{c} {cp}',fill=0); t.paste(i,(x,12)); x+=i.size[0]+8
    rows.append(t)
w=max(r.size[0] for r in rows); h=sum(r.size[1] for r in rows)
o=Image.new('L',(w,h),255); y=0
for r in rows: o.paste(r,(0,y)); y+=r.size[1]
o.save(out); print(o.size)
