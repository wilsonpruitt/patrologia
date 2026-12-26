# P: find candidate foot-note lines on every b54 sheet from the ink row profile: bands below the body text, preceded by a gap larger than leading.
import sys,json,statistics
from PIL import Image
out={}
for odd in range(173,618,2):
    im0=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{odd:04d}.png').convert('L'); W,H=im0.size
    reg=im0.crop((250,0,1650,H)).point(lambda v:255 if v<110 else 0)
    prof=[p*1400/255 for p in reg.resize((1,H),Image.BOX).getdata()]
    bands=[];start=None
    for y in range(H-60):
        if prof[y]>12 and start is None: start=y
        if prof[y]<=12 and start is not None:
            if y-start>=10: bands.append((start,y))
            start=None
    # bottom black border: drop bands whose profile is saturated
    bands=[b for b in bands if max(prof[b[0]:b[1]])<1300]
    if not bands: out[odd]=[];continue
    mids=[(b[0]+b[1])/2 for b in bands[10:-5]]; lead=statistics.median([mids[i+1]-mids[i] for i in range(len(mids)-1)]) if len(mids)>10 else 40
    cand=[]
    for i,b in enumerate(bands):
        if i==0: continue
        gap=b[0]-bands[i-1][1]
        if b[0]>1500 and gap>=1.25*lead:   # a band set apart from the line above
            # width of ink
            cand.append((b[0],b[1],int(gap),int(lead)))
    out[odd]=cand
json.dump(out,open('/private/tmp/claude-501/s/826141793762/scratchpad/c5p/foot-cand.json','w'))
n=sum(1 for v in out.values() if v); print(n,'sheets with candidates of',len(out))
for k in (431,173,175,205): print(k,out[k])
