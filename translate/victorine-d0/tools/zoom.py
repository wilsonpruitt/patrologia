import sys,csv,os
from PIL import Image,ImageDraw
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d0/'
src=sys.argv[1]; ids=sys.argv[2].split(','); out=sys.argv[3]; SC=float(sys.argv[4]) if len(sys.argv)>4 else 4
rows={r['id']:r for r in csv.DictReader(open(src),delimiter='\t',quoting=csv.QUOTE_NONE)}
tiles=[]
for i in ids:
    r=rows[i]; ims=[]
    for c,k in (('a54','a54xy'),('g79','g79xy')):
        xy=r[k] or r['a54xy']
        x,y,w,h=map(int,xy.split(','))
        im=Image.open(f"{R}{c}/c{int(r['sheet']):04d}.png").convert('L')
        cr=im.crop((max(0,x-70),max(0,y-14),x+w+70,y+h+14)); cr=cr.resize((int(cr.size[0]*SC),int(cr.size[1]*SC)),Image.LANCZOS); ims.append(cr)
    Wm=max(a.size[0] for a in ims); t=Image.new('L',(Wm,sum(a.size[1] for a in ims)+24),255)
    ImageDraw.Draw(t).text((3,3),f"{i} {r['column']} ours={r['our_word']} | top a54, bottom g79",fill=0)
    y0=24
    for a in ims: t.paste(a,(0,y0)); y0+=a.size[1]
    tiles.append(t)
Wm=max(t.size[0] for t in tiles); m=Image.new('L',(Wm,sum(t.size[1]+6 for t in tiles)),255); y=0
for t in tiles: m.paste(t,(0,y)); y+=t.size[1]+6
m.save(out); print(m.size)
