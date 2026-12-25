import sys,json,statistics
sys.path.insert(0,'/private/tmp/claude-501/s/826141793762/scratchpad/vicB-setup')
from common import *
import glob
def analyze(copy,odd):
    d=json.load(open(S+f'ocr/{copy}/c{odd}.json')); H=d['H']; W=d['W']
    lines={}
    for w in d['words']:
        lines.setdefault((w['h'],w['b'],w['l']),[]).append(w)
    info=[]
    for k,ws in lines.items():
        hs=[w['ht'] for w in ws if len(w['t'])>=3 and w['t'].isalpha()]
        if len(hs)<3: continue
        info.append((k,statistics.median(hs),min(w['y'] for w in ws),' '.join(w['t'] for w in ws)))
    if not info: return None
    body=statistics.median([i[1] for i in info])
    small=[(y,round(h/body,2),t[:90]) for k,h,y,t in info if h<0.82*body]
    return round(body,1),sorted(small)
if __name__=='__main__':
    copy=sys.argv[1]
    for f in sorted(glob.glob(S+f'ocr/{copy}/c*.json'),key=lambda x:int(x.split('/c')[-1][:-5])):
        odd=int(f.split('/c')[-1][:-5]); r=analyze(copy,odd)
        print(odd,r[0],len(r[1]),[ (y,t[:50]) for y,_,t in r[1][:4]])
