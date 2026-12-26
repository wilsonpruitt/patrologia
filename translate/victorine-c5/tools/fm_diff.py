# P: front-matter diff: ours (patched.xml) vs b54 OCR, per page; mismatches only -> montage crops.  usage: fm_diff.py 173 175 ...
import sys,os,re,json
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5/sweep')
from sweeplib import *
from PIL import Image,ImageDraw
T=tei_tokens('11082')
for i,t in enumerate(T): t['k']=fold(t['t']); t['i']=i
T=[t for t in T if t['k']]
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/c5p/fm/'; os.makedirs(OUT,exist_ok=True)
for pg in map(int,sys.argv[1:]):
    A=[t for t in T if t['page']==pg]; B=ocr_tokens('b54',pg)
    read,ins=match_page(A,B)
    im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{pg:04d}.png').convert('L')
    rows=[]
    for i,a in enumerate(A):
        r=read[i]
        if r is None or r[0]=='eq': continue
        if r[0]=='rep':
            b=r[1]
            if re.sub('[^a-z]','',a['k'])==re.sub('[^a-z]','',b['k']): continue
            if a['k'] in('cap',) : continue
            rows.append((i,a['t'],b['t'],b['x'],b['y'],b['w'],b['ht'],a['col']))
        else:
            # deleted: locate by neighbours
            j=i-1
            while j>=0 and not(read[j] and read[j][0]=='eq'): j-=1
            if j<0: continue
            b=read[j][1]; rows.append((i,a['t'],'(absent)',b['x'],b['y'],b['w'],b['ht'],a['col']))
    for i,ins_ in ins.items():
        pass
    print(pg,len(A),len(B),len(rows))
    json.dump(rows,open(OUT+f'{pg}.json','w'))
    # montage
    tiles=[]
    for (i,ours,bt,x,y,w,ht,col) in rows:
        x0=max(0,x-420); x1=min(im.width,x+w+520); y0=max(0,y-12); y1=min(im.height,y+ht+30)
        c=im.crop((x0,y0,x1,y1)).convert('RGB')
        d=ImageDraw.Draw(c); d.rectangle((x-x0-2,y-y0-2,x-x0+w+2,y-y0+ht+2),outline=(255,0,0))
        lab=Image.new('RGB',(c.width,18),(255,255,255)); ImageDraw.Draw(lab).text((2,2),f'{pg} #{i} {col} ours={ours} | b54={bt}',fill=(0,0,160))
        t=Image.new('RGB',(c.width,c.height+18),(255,255,255)); t.paste(lab,(0,0)); t.paste(c,(0,18)); tiles.append(t)
    for n in range(0,len(tiles),9):
        grp=tiles[n:n+9]; Wd=max(t.width for t in grp); Ht=sum(t.height+4 for t in grp)
        M=Image.new('RGB',(Wd,Ht),(255,255,255)); yy=0
        for t in grp: M.paste(t,(0,yy)); yy+=t.height+4
        M.save(OUT+f'{pg}-{n//9:02d}.png')
