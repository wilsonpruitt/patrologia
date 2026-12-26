# D2: contact sheets of flagged words, enlarged on the plate (g135 default). usage: lookview.py selection.tsv outprefix [copy]
# selection.tsv columns: id, column, our_word, reading, context. The reading (or our word) is located in the OCR JSON of the sheet, a red box drawn.
import sys,json,csv,re
from PIL import Image,ImageDraw
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2')
from lib import fold,SD
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d2/'
sel=list(csv.reader(open(sys.argv[1]),delimiter='\t')); pre=sys.argv[2]; copy=sys.argv[3] if len(sys.argv)>3 else 'g135'
tiles=[]
for idx,col,ours,read,ctx in sel:
    n=int(col[:4]); sh=n if n%2 else n-1
    d=json.load(open(SD+f'ocr/{copy}/c{sh:04d}.json')); ws=d['words']
    ct=[fold(x) for x in ctx.split()]
    best=None
    for i,w in enumerate(ws):
        if fold(w['t'])==fold(read) or (fold(w['t'])==fold(ours)):
            sc=sum(1 for j in range(max(0,i-4),min(len(ws),i+5)) if fold(ws[j]['t']) in ct and j!=i)
            if best is None or sc>best[0]: best=(sc,i)
    im=Image.open(R+f'{copy}/c{sh:04d}.png').convert('RGB')
    if not best or best[0]<2:
        # fallback: anchor on the longest context word (the flagged word's neighbour) and show the whole line around it
        cand=[(len(fold(w['t'])),i) for i,w in enumerate(ws) if len(fold(w['t']))>=5 and fold(w['t']) in ct]
        sc2=[]
        for L,i in cand:
            sc=sum(1 for j in range(max(0,i-6),min(len(ws),i+7)) if fold(ws[j]['t']) in ct and j!=i)
            sc2.append((sc,L,i))
        if sc2: sc,L,i=max(sc2); best=(sc,i); ours=ours+' [FALLBACK anchor on '+ws[i]['t']+']'
    if not best: tiles.append(Image.new('RGB',(900,40),(255,230,230))); ImageDraw.Draw(tiles[-1]).text((5,5),f'{idx} {col} {ours}: NOT LOCATED',fill=(200,0,0)); continue
    w=ws[best[1]]
    x0=max(0,w['x']-330); x1=min(im.width,w['x']+w['w']+330); import os; pd=int(os.environ.get('VPAD','14')); y0=w['y']-pd; y1=w['y']+w['ht']+pd
    c=im.crop((x0,y0,x1,y1)); dr=ImageDraw.Draw(c); dr.rectangle((w['x']-x0-2,w['y']-y0-2,w['x']+w['w']-x0+2,w['y']+w['ht']-y0+2),outline=(255,0,0),width=2)
    c=c.resize((c.width*3//2,c.height*3//2),Image.LANCZOS)
    t=Image.new('RGB',(c.width,c.height+16),(255,255,255)); t.paste(c,(0,16)); ImageDraw.Draw(t).text((3,2),f'#{idx} {col} ours={ours} print?={read}',fill=(0,0,200)); tiles.append(t)
for k in range(0,len(tiles),9):
    g=tiles[k:k+9]; M=Image.new('RGB',(max(t.width for t in g),sum(t.height+4 for t in g)),(255,255,255)); y=0
    for t in g: M.paste(t,(0,y)); y+=t.height+4
    M.save(f'{pre}{k//9:02d}.png'); print(f'{pre}{k//9:02d}.png',M.size)
