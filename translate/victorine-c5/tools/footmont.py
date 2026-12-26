# P: contact sheet of the last 3 ink bands of each b54 sheet, 10 sheets per image  (foot-note safety net)
import sys
from PIL import Image,ImageDraw
def bands(im0):
    W,H=im0.size
    reg=im0.crop((250,0,1650,H)).point(lambda v:255 if v<110 else 0)
    prof=[p*1400/255 for p in reg.resize((1,H),Image.BOX).getdata()]
    b=[];s=None
    for y in range(H-60):
        if prof[y]>12 and s is None: s=y
        if prof[y]<=12 and s is not None:
            if y-s>=10 and max(prof[s:y])<1300: b.append((s,y))
            s=None
    return b
res={}
sheets=list(range(173,618,2))
for n in range(0,len(sheets),10):
    tiles=[]
    for odd in sheets[n:n+10]:
        im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{odd:04d}.png').convert('L')
        b=bands(im); last=b[-3:]
        y0=max(0,last[0][0]-6); y1=last[-1][1]+6
        c=im.crop((230,y0,1700,y1)).convert('RGB'); c=c.resize((c.width*85//100,c.height*85//100),Image.LANCZOS)
        T=Image.new('RGB',(c.width,c.height+14),(255,255,255)); T.paste(c,(0,14)); ImageDraw.Draw(T).text((2,1),f'{odd} y{last[-1][1]}',fill=(255,0,0)); tiles.append(T)
    M=Image.new('RGB',(max(t.width for t in tiles),sum(t.height+3 for t in tiles)),(255,255,255)); y=0
    for t in tiles: M.paste(t,(0,y)); y+=t.height+3
    M.save(f'/private/tmp/claude-501/s/826141793762/scratchpad/c5p/q/foot{n//10:02d}.png'); print(n//10,M.size)
