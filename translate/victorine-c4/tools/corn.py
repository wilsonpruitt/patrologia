# corn.py copy pdf p0 p1 : OCR printed column numbers at the top corners of pdf pages (110 dpi), sequential
import sys,subprocess,os
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/lowres/'
cp,pdf,p0,p1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); step=int(sys.argv[5]) if len(sys.argv)>5 else 1
tmp=R+cp; os.makedirs(tmp,exist_ok=True)
def ocr(c):
    c=c.resize((c.size[0]*4,c.size[1]*4)); c=c.point(lambda v:255 if v>150 else 0); c.save(tmp+'/_c.png')
    return subprocess.run(['tesseract',tmp+'/_c.png','stdout','--psm','7','-c','tessedit_char_whitelist=0123456789'],capture_output=True,text=True).stdout.strip()
for p in range(p0,p1+1,step):
    out=f'{tmp}/p{p}'
    if not os.path.exists(out+'.png'):
        subprocess.run(['pdftoppm','-r','110','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,out],check=True)
    im=Image.open(out+'.png').convert('L'); W,H=im.size
    # find the row of the running head: search band 0.03-0.10 for darkest rows
    l=ocr(im.crop((int(W*0.04),int(H*0.045),int(W*0.17),int(H*0.085))))
    r=ocr(im.crop((int(W*0.83),int(H*0.045),int(W*0.96),int(H*0.085))))
    print(cp,'pdf',p,'L',l,'R',r,flush=True)
