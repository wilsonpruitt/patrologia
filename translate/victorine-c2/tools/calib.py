# calibrate page->column for a reprint PDF by reading the printed column numbers at 150 dpi
import sys,subprocess,os,re
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/'
cp,pdf,p0,p1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
tmp=R+'victorine-c2/lowres/'+cp; os.makedirs(tmp,exist_ok=True)
for p in range(p0,p1+1):
    out=f'{tmp}/p{p}'
    if not os.path.exists(out+'.png'):
        subprocess.run(['pdftoppm','-r','110','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,out],check=True)
    im=Image.open(out+'.png'); W,H=im.size
    res=[]
    for box in [(0,int(H*0.02),int(W*0.25),int(H*0.08)),(int(W*0.75),int(H*0.02),W,int(H*0.08))]:
        c=im.crop(box).resize(((box[2]-box[0])*3,(box[3]-box[1])*3)); c.save(out+'_c.png')
        r=subprocess.run(['tesseract',out+'_c.png','stdout','--psm','7','-c','tessedit_char_whitelist=0123456789'],capture_output=True,text=True).stdout.strip()
        res.append(r)
    print(cp,p,res,flush=True)
