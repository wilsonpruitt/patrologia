# contact sheet of top strips of b54 pages: cornersheet.py out p1,p2,...  (renders 110 dpi on demand)
import sys,subprocess,os
from PIL import Image,ImageDraw
S='/private/tmp/claude-501/s/826141793762/scratchpad/c5setup/low/'
R='/Users/wilsonpruitt/patrologia/raw/scans/'
PD={'b54':R+'pl176-1854/bim1854v176.pdf','u0176':R+'pl176/patrologiaecursu0176mign.pdf','u176':R+'pl176/patrologiaecursu176mign.pdf','g05':R+'pl176/patrologiaecurs05migngoog.pdf'}
out=sys.argv[1]; pages=[int(x) for x in sys.argv[2].split(',')]; cp=sys.argv[3] if len(sys.argv)>3 else 'b54'; pdf=PD[cp]; S=S+cp+'-'; os.makedirs(S[:-len(cp)-1],exist_ok=True)
rows=[]
for p in pages:
    o=f'{S}p{p}'
    if not os.path.exists(o+'.png'): subprocess.run(['pdftoppm','-r','110','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,o],check=True)
    im=Image.open(o+'.png'); W,H=im.size
    a=im.crop((0,0,int(W*0.3),int(H*0.09))); b=im.crop((int(W*0.7),0,W,int(H*0.09)))
    t=Image.new('L',(a.size[0]+b.size[0]+20,a.size[1]),255); t.paste(a,(0,0)); t.paste(b,(a.size[0]+20,0)); rows.append((p,t))
w=max(s.size[0] for _,s in rows); h=sum(s.size[1]+12 for _,s in rows)
o=Image.new('L',(w,h),255); d=ImageDraw.Draw(o); y=0
for p,s in rows:
    d.text((2,y),f'pdf {p} ',fill=0); y+=12; o.paste(s,(0,y)); y+=s.size[1]
o.save(out); print(o.size)
