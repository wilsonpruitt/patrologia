# read printed column numbers in the top corners of every b54 page 86..312 at 110 dpi; output page,left,right
import sys,subprocess,os
from PIL import Image
S='/private/tmp/claude-501/s/826141793762/scratchpad/c5setup/low/'
pdf='/Users/wilsonpruitt/patrologia/raw/scans/pl176-1854/bim1854v176.pdf'
p0,p1=int(sys.argv[1]),int(sys.argv[2])
for p in range(p0,p1+1):
    out=f'{S}p{p}'
    if not os.path.exists(out+'.png'):
        subprocess.run(['pdftoppm','-r','110','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,out],check=True)
    im=Image.open(out+'.png'); W,H=im.size; res=[]
    for k,box in enumerate([(0,int(H*0.02),int(W*0.3),int(H*0.08)),(int(W*0.7),int(H*0.02),W,int(H*0.08))]):
        c=im.crop(box); c=c.resize((c.size[0]*3,c.size[1]*3)); cp=f'{S}c{k}.png'; c.save(cp)
        r=subprocess.run(['tesseract',cp,'stdout','--psm','7','-c','tessedit_char_whitelist=0123456789'],capture_output=True,text=True).stdout.strip()
        res.append(r)
    print(p,*res,flush=True)
