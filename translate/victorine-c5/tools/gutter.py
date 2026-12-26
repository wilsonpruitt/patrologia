# P: gutter strips (x 850-1010) of b54 sheets side by side; red line = head y.  usage: gutter.py out.png pg:headY ...
import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; tiles=[]
for a in sys.argv[2:]:
    pg,hy=a.split(':'); pg=int(pg); hy=int(hy or 0)
    im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{pg:04d}.png').convert('RGB')
    c=im.crop((850,150,1010,im.height-150)); d=ImageDraw.Draw(c)
    if hy: d.line((0,hy-150,160,hy-150),fill=(255,0,0),width=4)
    c=c.resize((c.width*55//100,c.height*55//100),Image.LANCZOS)
    d=ImageDraw.Draw(c); d.text((2,2),str(pg),fill=(0,0,255)); tiles.append(c)
M=Image.new('RGB',(sum(t.width+4 for t in tiles),max(t.height for t in tiles)),(255,255,255)); x=0
for t in tiles: M.paste(t,(x,0)); x+=t.width+4
M.save(out)
