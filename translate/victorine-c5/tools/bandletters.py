# P: band letters in the gutter of a b54 sheet (left of the right column): crop a narrow strip, tesseract psm 11 whitelist ABCD.
import sys,subprocess,csv,io
from PIL import Image
TMP='/private/tmp/claude-501/s/826141793762/scratchpad/c5p/strip.png'
def letters(pg,x0=860,x1=940):
    im=Image.open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/b54/c{pg:04d}.png').convert('L')
    c=im.crop((x0,0,x1,im.height)); c=c.resize((c.width*3,c.height*3),Image.LANCZOS); c.save(TMP)
    r=subprocess.run(['tesseract',TMP,'stdout','--psm','11','-c','tessedit_char_whitelist=ABCD','tsv'],capture_output=True,text=True)
    out=[]
    for x in list(csv.reader(io.StringIO(r.stdout),delimiter='\t',quoting=csv.QUOTE_NONE))[1:]:
        if len(x)>=12 and x[0]=='5' and x[11].strip() in ('A','B','C','D') and float(x[10])>40:
            out.append((int(x[7])//3+int(x[9])//6,x[11].strip(),int(float(x[10]))))
    return out
if __name__=='__main__':
    for pg in map(int,sys.argv[1:]): print(pg,letters(pg))
