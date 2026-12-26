# P: montage of margin strips (band letters) of b54 sheets, head y marked. usage: margins.py out.png pg:headY ...
import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; specs=[a.split(':') for a in sys.argv[2:]]
tiles=[]
for pg,hy in specs:
    pg=int(pg); hy=int(hy) if hy else None
    im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{pg:04d}.png').convert('RGB')
    # left col strip and right col strip, plus first 60px of text so the column edge is visible
    s=[im.crop((190,0,340,im.height)),im.crop((900,0,1050,im.height))]
    T=Image.new('RGB',(310,im.height),(255,255,255)); T.paste(s[0],(0,0)); T.paste(s[1],(160,0))
    d=ImageDraw.Draw(T)
    if hy: d.line((0,hy,310,hy),fill=(255,0,0),width=3)
    T=T.resize((T.width*3//5,T.height*3//5),Image.LANCZOS)
    ImageDraw.Draw(T).text((2,2),f'{pg}',fill=(0,0,255))
    tiles.append(T)
M=Image.new('RGB',(sum(t.width+6 for t in tiles),max(t.height for t in tiles)),(255,255,255)); x=0
for t in tiles: M.paste(t,(x,0)); x+=t.width+6
M.save(out)
