import sys,json
sys.path.insert(0,'/private/tmp/claude-501/s/826141793762/scratchpad/vicB-setup')
from sweep import *
from PIL import Image,ImageDraw
def find(idno,phrase):
    T=[t for t in tei_tokens(idno) if fold(t['t'])]
    ws=phrase.split(); out=[]
    for i in range(len(T)-len(ws)+1):
        if all(T[i+k]['t']==ws[k] for k in range(len(ws))): out.append(i)
    return T,out
def crops(idno,phrase,off=0,W=1500,H=64):
    T,o=find(idno,phrase); assert len(o)==1,(phrase,o)
    i=o[0]+off; vol=WORKS[idno]
    for t in T: t['k']=fold(t['t'])
    pg=T[i]['page']; A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
    rows=[]
    for c in COPIES[vol]:
        B=ocr_tokens(c,pg); read,ins=match_page(A,B); r=read[ai]
        # use neighbor anchor if no box
        j=ai
        while (read[j] is None or read[j][1] is None) and j>0: j-=1
        b=read[j][1] if read[j] and read[j][1] else None
        if b is None: continue
        im=Image.open(ROOT+f'raw/scans/victorine-b1/{c}/c{pg}.png').convert('L')
        cx=b['x']+b['w']//2; cy=b['y']+b['ht']//2
        x0=max(0,cx-W//2); rows.append((c,r[0] if r else None,b['t'],im.crop((x0,cy-H//2-4,x0+W,cy+H//2)).resize((int(W*.62),int(H*.62)))))
    return rows
def sheet(items,out):
    allrows=[]
    for label,rows in items:
        allrows.append((label,None)); allrows+= [(f'{c[-6:]} {st} [{t}]',im) for c,st,t,im in rows]
    Wd=max([im.size[0] for _,im in allrows if im] or [900]); Ht=sum(14 if im is None else im.size[1]+14 for _,im in allrows)
    o=Image.new('L',(Wd,Ht),255); d=ImageDraw.Draw(o); y=0
    for lab,im in allrows:
        d.text((2,y),lab,fill=0); y+=14
        if im is not None: o.paste(im,(0,y)); y+=im.size[1]
    o.save(out)
if __name__=='__main__':
    items=[]
    for spec in sys.argv[2:]:
        parts=spec.split('|'); idno,phrase=parts[:2]; off=int(parts[2]) if len(parts)>2 else 0; items.append((f'{idno}: {phrase} +{off}',crops(idno,phrase,off)))
    sheet(items,sys.argv[1])
