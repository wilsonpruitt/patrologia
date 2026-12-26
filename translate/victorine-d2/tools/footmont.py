# D2: contact sheets of the bottom 25% of every g135 sheet, 5 per image (foot-note viewing)
import sys
from PIL import Image,ImageDraw
copy=sys.argv[1] if len(sys.argv)>1 else 'g135'
out='/private/tmp/claude-501/s/826141793762/scratchpad/d2-setup/foot/'
import os; os.makedirs(out,exist_ok=True)
sheets=list(range(633,828,2))
for n in range(0,len(sheets),5):
    tiles=[]
    for odd in sheets[n:n+5]:
        im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-d2/{copy}/c{odd:04d}.png').convert('L')
        W,H=im.size; c=im.crop((120,int(H*.74),W-120,int(H*.97))).convert('RGB'); c=c.resize((int(c.width*.47),int(c.height*.47)),Image.LANCZOS)
        T=Image.new('RGB',(c.width,c.height+14),(255,255,255)); T.paste(c,(0,14)); ImageDraw.Draw(T).text((2,1),str(odd),fill=(255,0,0)); tiles.append(T)
    M=Image.new('RGB',(max(t.width for t in tiles),sum(t.height+3 for t in tiles)),(255,255,255)); y=0
    for t in tiles: M.paste(t,(0,y)); y+=t.height+3
    M.save(f'{out}{copy}-{n//5:02d}.png')
print('ok')
