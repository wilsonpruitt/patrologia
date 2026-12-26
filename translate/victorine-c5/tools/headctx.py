# P: montage of the full-width region around a PARS head on b54, 3 sheets per image. usage: headctx.py out.png pg:headY ...
import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; tiles=[]
for a in sys.argv[2:]:
    pg,hy=a.split(':'); pg=int(pg); hy=int(hy)
    im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{pg:04d}.png').convert('RGB')
    y0=max(0,hy-420); y1=min(im.height,hy+620)
    c=im.crop((120,y0,1760,y1)); c=c.resize((c.width*11//20,c.height*11//20),Image.LANCZOS)
    ImageDraw.Draw(c).text((3,3),f'{pg}  (head y={hy})',fill=(255,0,0)); tiles.append(c)
M=Image.new('RGB',(max(t.width for t in tiles),sum(t.height+4 for t in tiles)),(255,255,255)); y=0
for t in tiles: M.paste(t,(0,y)); y+=t.height+4
M.save(out)
