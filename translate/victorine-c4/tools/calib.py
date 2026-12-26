# calib.py copy pdf K odd,odd,... : OCR top corner numbers of the pdf page (odd+K)/2
import sys,subprocess,os
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/lowres/'
cp,pdf,K=sys.argv[1],sys.argv[2],int(sys.argv[3]); odds=[int(x) for x in sys.argv[4].split(',')]
tmp=R+cp; os.makedirs(tmp,exist_ok=True)
for o in odds:
    p=(o+K)//2
    out=f'{tmp}/p{p}'
    if not os.path.exists(out+'.png'):
        subprocess.run(['pdftoppm','-r','110','-gray','-png','-singlefile','-f',str(p),'-l',str(p),pdf,out],check=True)
    im=Image.open(out+'.png'); W,H=im.size; res=[]
    for box in [(0,int(H*0.02),int(W*0.25),int(H*0.08)),(int(W*0.75),int(H*0.02),W,int(H*0.08))]:
        c=im.crop(box); c=c.resize((c.size[0]*3,c.size[1]*3)); c.save(out+'_c.png')
        r=subprocess.run(['tesseract',out+'_c.png','stdout','--psm','7','-c','tessedit_char_whitelist=0123456789'],capture_output=True,text=True).stdout.strip()
        res.append(r)
    print(cp,'odd',o,'pdf',p,res,flush=True)
