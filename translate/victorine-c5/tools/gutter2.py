import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; tiles=[]
for a in sys.argv[2:]:
    pg,hy=a.split(':'); pg=int(pg); hy=int(hy)
    im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{pg:04d}.png').convert('RGB')
    y0=max(0,hy-600); y1=min(im.height,hy+600)
    c=im.crop((850,y0,1010,y1)); d=ImageDraw.Draw(c); d.line((0,hy-y0,40,hy-y0),fill=(255,0,0),width=5); d.line((120,hy-y0,160,hy-y0),fill=(255,0,0),width=5)
    c=c.resize((c.width*9//10,c.height*9//10),Image.LANCZOS)
    T=Image.new('RGB',(c.width,1090),(255,255,255)); T.paste(c,(0,14)); ImageDraw.Draw(T).text((2,1),str(pg),fill=(0,0,255)); tiles.append(T)
M=Image.new('RGB',(sum(t.width+4 for t in tiles),1090),(255,255,255)); x=0
for t in tiles: M.paste(t,(x,0)); x+=t.width+4
M.save(out)
