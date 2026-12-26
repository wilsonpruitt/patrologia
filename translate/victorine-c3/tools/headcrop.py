# headcrop.py <copy> <odd> -> for each ADNOTATIO/EXPOSITIO head found by OCR, crop from 250px above to 520px below, full width, 1000 wide
import sys,json,os
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/'
S=R+'sweep-data/ocr/pl196-'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/c3crops/'
c,p=sys.argv[1],int(sys.argv[2])
d=json.load(open(S+f'{c}/c{p:04d}.json')); im=Image.open(R+f'{c}/c{p:04d}.png').convert('L'); W,H=im.size
ys=sorted(set(w['y'] for w in d['words'] if w['t'].upper().startswith(('ADNOTATIO','EXPOSITIO','ADNOTAT','EXPOSIT')) and w['ht']>45))
outs=[]; last=-999
for y in ys:
    if y-last<300: continue
    last=y; a=max(0,y-260); b=min(H,y+560)
    cr=im.crop((0,a,W,b)); cr=cr.resize((1100,int(cr.size[1]*1100/cr.size[0])),Image.LANCZOS)
    o=OUT+f'head_{c}_{p}_{y}.png'; cr.save(o); outs.append(o)
print('\n'.join(outs))
