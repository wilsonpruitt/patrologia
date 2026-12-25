# usage: cropcol.py <copy> <odd page> <L|R> <part 0|1|2> [nparts=2] -> crop of one column at native size; prints our TEI lines for that column part
import sys,re,html,os
from PIL import Image
ROOT='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b10/'
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/vicB19/crops/'; os.makedirs(OUT,exist_ok=True)
c,p,side,k=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); n=int(sys.argv[5]) if len(sys.argv)>5 else 2
im=Image.open(ROOT+f'{c}/c{p:04d}.png').convert('L'); W,H=im.size
x0,x1=(0,int(W*0.53)) if side=='L' else (int(W*0.47),W)
y0=int(H*0.04); y1=int(H*0.97); h=(y1-y0)//n
a=y0+k*h-(50 if k else 0); b=y0+(k+1)*h+(50 if k<n-1 else 0)
o=OUT+f'{c}_{p}_{side}{k}.png'; im.crop((x0,a,x1,b)).save(o); print(o)
# TEI
t=open('/Users/wilsonpruitt/patrologia/sources/pl/tei/11530.xml',encoding='utf-8').read()
body=t[t.index('<body'):]
col=p if side=='L' else p+1
lines=[]; cur=(887,'')
for part in re.split(r'(<pb n="[^"]*"/>)',body):
    m=re.fullmatch(r'<pb n="(\d+)([A-D]?)"/>',part)
    if m: cur=(int(m.group(1)),m.group(2)); 
    if m and cur[0]==col: lines.append('<<%s%s>>'%(m.group(1),m.group(2))); continue
    if m: continue
    if cur and cur[0]==col:
        s=re.sub(r'<note>(.*?)</note>',r'{\1}',part,flags=re.S)
        s=re.sub(r'<(/?)(head|p|div\d)[^>]*>',lambda m:'\n['+m.group(1)+m.group(2)+']\n',s)
        s=re.sub(r'<hi[^>]*>','*',s); s=s.replace('</hi>','*')
        s=re.sub(r'<[^>]+>','',s)
        for ln in html.unescape(s).split('\n'):
            if ln.strip(): lines.append(ln.strip())
tl=[l for l in lines if not l.startswith('<<')]
print('TEI col',col,'lines',len(tl))
# count printed lines; split
bands=[i for i,l in enumerate(lines) if l.startswith('<<')]
tot=len(lines); s=k*tot//n; e=(k+1)*tot//n if k<n-1 else tot
if os.environ.get('NOTEI')!='1':
    for i in range(tot): print(f'{lines[i]}')
