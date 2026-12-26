import sys,json,os
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from notes_zones import ZONES
D='/private/tmp/claude-501/s/826141793762/scratchpad/d0-setup/'
st=dict(json.load(open(D+'notes_stream.json'))); unc=json.load(open(D+'notes_unc.json'))
odd=int(sys.argv[1])
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d0/a54/'
im=Image.open(f'{R}c{odd:04d}.png').convert('L'); W,H=im.size
d=json.load(open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-d0/sweep-data/ocr/a54/c%04d.json'%odd)); g=d['gutter']
tiles=[]
for h,y0,y1 in ZONES[odd]:
    x0,x1=(0,g) if h==0 else (g,W)
    tiles.append(im.crop((x0,y0-25,x1,y1+25)))
Wt=max(t.size[0] for t in tiles); m=Image.new('L',(Wt,sum(t.size[1] for t in tiles)),255); y=0
for t in tiles: m.paste(t,(0,y)); y+=t.size[1]
m=m.resize((int(m.size[0]*0.7),int(m.size[1]*0.7)),Image.LANCZOS) if m.size[0]>1500 else m
m.save(D+f'nz_{odd}.png'); print(m.size)
for h in (0,1):
    k=f'{odd}:{h}'
    if k in st: print(f'--- {k}'); print(' '.join(st[k]))
print('UNC:',[(u[1],u[2]) for u in unc if u[0].startswith(f'{odd}:')])
