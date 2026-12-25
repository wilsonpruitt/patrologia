# usage: zc.py <odd page> <x0f> <y0f> <x1f> <y1f> [scale=2] [copies=s262,u0196,g104,cur] : fractional crop of every copy stacked, enlarged
import sys
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b10/'
p=int(sys.argv[1]); f=[float(x) for x in sys.argv[2:6]]; sc=float(sys.argv[6]) if len(sys.argv)>6 else 2
cps=(sys.argv[7] if len(sys.argv)>7 else 's262,u0196,g104,cur').split(',')
parts=[]
for c in cps:
    im=Image.open(R+f'{c}/c{p:04d}.png').convert('L'); W,H=im.size
    cr=im.crop((int(W*f[0]),int(H*f[1]),int(W*f[2]),int(H*f[3])))
    cr=cr.resize((int(cr.size[0]*sc),int(cr.size[1]*sc)),Image.LANCZOS); parts.append((c,cr))
Wd=max(c.size[0] for _,c in parts); Ht=sum(c.size[1]+14 for _,c in parts)
o=Image.new('L',(Wd,Ht),255); d=ImageDraw.Draw(o); y=0
for n,c in parts: d.text((2,y),n,fill=0); y+=14; o.paste(c,(0,y)); y+=c.size[1]
out='/private/tmp/claude-501/s/826141793762/scratchpad/vicB19/zc.png'; o.save(out); print(out,o.size)
