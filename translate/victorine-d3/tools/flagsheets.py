import sys,csv,os
from PIL import Image,ImageDraw,ImageFont
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d3/'
OUT=os.environ.get('OUT','/private/tmp/claude-501/s/826141793762/scratchpad/d3-setup/fs/'); os.makedirs(OUT,exist_ok=True)
src=sys.argv[1]; copy=sys.argv[2] if len(sys.argv)>2 else 'a54'; per=int(sys.argv[3]) if len(sys.argv)>3 else 14
WID=int(os.environ.get('WID','230'));SC=float(os.environ.get('SC','1.0'))
rows=list(csv.DictReader(open(src),delimiter='\t',quoting=csv.QUOTE_NONE))
try: font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',15)
except: font=None
cache={}
def img(c,p):
    k=(c,p)
    if k not in cache: cache.clear(); cache[k]=Image.open(f'{R}{c}/c{int(p):04d}.png').convert('L')
    return cache[k]
tiles=[];names=[]
for r in rows:
    cp=copy
    if copy=='a54' and not os.path.exists(f'{R}a54/c{int(r["sheet"]):04d}.png'): cp='g79'
    xy=r['a54xy'] if cp=='a54' else r['g79xy']
    if not xy: xy=r['a54xy'] or r['g79xy']
    if not xy: continue
    x,y,w,h=map(int,xy.split(','))
    im=img(cp,r['sheet']); W,H=im.size
    x0=max(0,x-WID); x1=min(W,x+w+WID); c=im.crop((x0,max(0,y-16),x1,y+h+16))
    after=r["a54_ocr"]=="(absent)" and copy=="a54"
    c=c.resize((int(c.size[0]*SC),int(c.size[1]*SC)))
    d=ImageDraw.Draw(c); d.rectangle([(x-x0)*SC-3,2,(x-x0+w)*SC+3,c.size[1]-2],outline=0)
    if after: ImageDraw.Draw(c).text((4,4),"TARGET FOLLOWS BOXED WORD",fill=0,font=font)
    lab=Image.new('L',(c.size[0],20),235); ImageDraw.Draw(lab).text((3,2),f"{r['id']} {r['column']} ours={r['our_word']} a54={r['a54_ocr']} g79={r['g79_ocr']}",fill=0,font=font)
    t=Image.new('L',(c.size[0],c.size[1]+20),255); t.paste(lab,(0,0)); t.paste(c,(0,20)); tiles.append(t); names.append(r['id'])
n=0
for i in range(0,len(tiles),per):
    grp=tiles[i:i+per]; Wm=max(t.size[0] for t in grp); Hm=sum(t.size[1]+4 for t in grp)
    m=Image.new('L',(Wm,Hm),255); yy=0
    for t in grp: m.paste(t,(0,yy)); yy+=t.size[1]+4
    m.save(f'{OUT}{copy}_{i//per+1:03d}.png'); n+=1
print(n,'sheets',len(tiles),'tiles')
