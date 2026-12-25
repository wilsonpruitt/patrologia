# usage: zoomline.py <page> <y0> <y1> <x0> <x1> [copies...]  : stacked crops of the same page region from the listed copies (default s262 u0196)
import sys
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b6/'
p,y0,y1,x0,x1=sys.argv[1:6]; cs=sys.argv[6:] or ['s262']
y0,y1,x0,x1=map(int,(y0,y1,x0,x1)); ims=[]
for c in cs:
    im=Image.open(R+f'{c}/c{p}.png').convert('L'); W,H=im.size
    ims.append(im.crop((x0,y0,x1,y1)))
w=max(i.width for i in ims); h=sum(i.height+6 for i in ims); o=Image.new('L',(w,h),200); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height+6
o.save('/private/tmp/claude-501/s/826141793762/scratchpad/vicB6-setup/zoom.png'); print(o.size)
