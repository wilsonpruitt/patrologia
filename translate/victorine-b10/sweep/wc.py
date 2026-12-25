import sys,json,re
from PIL import Image
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b10/'
pg=int(sys.argv[1]); pat=sys.argv[2]; nth=int(sys.argv[3]) if len(sys.argv)>3 else 0
j=json.load(open(R+f'sweep-data/ocr/pl196-s262/c{pg:04d}.json'))
hits=[w for w in j['words'] if re.search(pat,w['t'])]
print([(w['t'],w['x'],w['y']) for w in hits])
w=hits[nth]
im=Image.open(R+f's262/c{pg:04d}.png').convert('L')
cx=w['x']+w['w']//2;cy=w['y']+w['ht']//2
x0=max(0,cx-450);y0=max(0,cy-60)
c=im.crop((x0,y0,min(im.width,x0+900),cy+60)); c=c.resize((c.width*2,c.height*2),Image.LANCZOS)
c.save('/private/tmp/claude-501/s/826141793762/scratchpad/vicB19/wc.png')
