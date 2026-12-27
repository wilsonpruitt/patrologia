# corner numbers of every rendered PDF page: OCR of the top-left and top-right header strips -> sweep-data/corners-<copy>.tsv (incremental)
import sys,os,subprocess,re,time
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-e/'
copy=sys.argv[1]; lo,hi=int(sys.argv[2]),int(sys.argv[3])
out=R+f'sweep-data/corners-{copy}.tsv'
done=set()
if os.path.exists(out): done={int(l.split('\t')[0]) for l in open(out)}
def rd(im,box):
    c=im.crop(box); c=c.resize((c.width*2,c.height*2),Image.LANCZOS); c=c.point(lambda v:255 if v>150 else 0); c=Image.eval(c,lambda v:v); from PIL import ImageOps; c=ImageOps.expand(c,30,fill=255); p='/private/tmp/claude-501/s/826141793762/scratchpad/e-setup/_c.png'; c.save(p)
    r=subprocess.run(['tesseract',p,'stdout','--psm','7','-c','tessedit_char_whitelist=0123456789'],capture_output=True,text=True)
    return re.sub(r'\D','',r.stdout)
with open(out,'a') as o:
    for p in range(lo,hi+1):
        f=R+f'pdfp/{copy}/p{p:03d}.png'
        if p in done or not os.path.exists(f) or time.time()-os.path.getmtime(f)<8: continue
        im=Image.open(f).convert('L'); W,H=im.size
        # header band: find by scanning 2%-8% height
        res=[]
        for (y0,y1) in [(int(H*0.075),int(H*0.105)),(int(H*0.06),int(H*0.09)),(int(H*0.09),int(H*0.12))]:
            a=rd(im,(int(W*0.08),y0,int(W*0.24),y1)); b=rd(im,(int(W*0.76),y0,int(W*0.92),y1))
            res.append((a,b))
            if a or b: break
        a,b=res[-1]
        o.write(f'{p}\t{a}\t{b}\n'); o.flush()
