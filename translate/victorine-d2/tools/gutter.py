# D2: gutter strips (x 860-1180) of g135 sheets side by side, labelled; usage: gutter.py out.png copy sheet sheet ...
import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; copy=sys.argv[2]; tiles=[]
for pg in sys.argv[3:]:
    im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-d2/{copy}/c{int(pg):04d}.png').convert('RGB')
    c=im.crop((900,150,1140,im.height-120)); c=c.resize((c.width*55//100,c.height*55//100),Image.LANCZOS)
    d=ImageDraw.Draw(c); d.text((2,2),str(pg),fill=(0,0,255)); tiles.append(c)
M=Image.new('RGB',(sum(t.width+4 for t in tiles),max(t.height for t in tiles)),(255,255,255)); x=0
for t in tiles: M.paste(t,(x,0)); x+=t.width+4
M.save(out); print(M.size)
