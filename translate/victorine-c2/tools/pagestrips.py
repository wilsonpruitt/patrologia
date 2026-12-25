import sys,subprocess,os
from PIL import Image,ImageDraw
pdf,pages,out=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3]
rows=[]
for p in pages:
    t=f'/private/tmp/claude-501/s/826141793762/scratchpad/vicC2/ps_{p}'
    subprocess.run(['pdftoppm','-r','100','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,t],check=True)
    im=Image.open(t+'.png'); W,H=im.size
    rows.append((f'pdf {p}',im.crop((0,int(H*0.02),W,int(H*0.085)))))
w=max(s.size[0] for _,s in rows); h=sum(s.size[1]+12 for _,s in rows)
o=Image.new('L',(w,h),255); d=ImageDraw.Draw(o); y=0
for lab,s in rows:
    d.text((2,y),lab,fill=0); y+=12; o.paste(s,(0,y)); y+=s.size[1]
o.save(out)
