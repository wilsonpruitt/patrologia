import sys,os,subprocess,json,csv,io
from PIL import Image
png=sys.argv[1]; out=sys.argv[2]
if os.path.exists(out): sys.exit(0)
im=Image.open(png).convert('L'); W,H=im.size
lo,hi=int(W*0.40),int(W*0.60)
strip=im.crop((lo,int(H*0.12),hi,int(H*0.85))).point(lambda v:255 if v<140 else 0)
prof=list(strip.resize((hi-lo,1),Image.BOX).getdata())
sm=[sum(prof[max(0,i-7):i+8])/len(prof[max(0,i-7):i+8]) for i in range(len(prof))]
g=lo+10+min(range(len(sm)-20),key=lambda i:sm[i+10])
tmp=out+'.tmp'
words=[]
for half,(x0,x1) in enumerate([(0,g),(g,W)]):
    crop=im.crop((x0,0,x1,H)); cp=f"{tmp}_{half}.png"; crop.save(cp)
    r=subprocess.run(['tesseract',cp,'stdout','-l','lat','--psm','6','tsv'],capture_output=True,text=True)
    os.remove(cp)
    rows=list(csv.reader(io.StringIO(r.stdout),delimiter='\t',quoting=csv.QUOTE_NONE))
    for r_ in rows[1:]:
        if len(r_)>=12 and r_[0]=='5' and r_[11].strip():
            words.append(dict(h=half,b=int(r_[2]),l=int(r_[4]),n=int(r_[5]),x=int(r_[6])+x0,y=int(r_[7]),w=int(r_[8]),ht=int(r_[9]),c=float(r_[10]),t=r_[11]))
json.dump(dict(png=png,W=W,H=H,gutter=g,words=words),open(out,'w'))
