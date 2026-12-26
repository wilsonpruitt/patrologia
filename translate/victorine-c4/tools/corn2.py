# corn2.py copy pdf p0 p1 : 200dpi corner crops OCR; prints pdf page, left number, right number
import sys,subprocess,os,re
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/lowres/'
cp,pdf,p0,p1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
tmp=R+cp; os.makedirs(tmp,exist_ok=True)
def ocr(c):
    c=c.resize((c.size[0]*2,c.size[1]*2)); c.save(tmp+'/_c.png')
    r=subprocess.run(['tesseract',tmp+'/_c.png','stdout','--psm','7','-c','tessedit_char_whitelist=0123456789'],capture_output=True,text=True).stdout
    return re.sub(r'\D','',r)
for p in range(p0,p1+1):
    out=f'{tmp}/h{p}'
    if not os.path.exists(out+'.png'):
        subprocess.run(['pdftoppm','-r','200','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,out],check=True)
    im=Image.open(out+'.png').convert('L'); W,H=im.size
    # locate running head band: rows 3%-10% ; find the row band with ink
    best=None
    l=ocr(im.crop((int(W*0.03),int(H*0.045),int(W*0.20),int(H*0.085))))
    r=ocr(im.crop((int(W*0.80),int(H*0.045),int(W*0.97),int(H*0.085))))
    print(cp,p,l,r,flush=True)
    os.remove(out+'.png')
