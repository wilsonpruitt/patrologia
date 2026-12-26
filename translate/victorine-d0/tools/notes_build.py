import json,statistics,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from notes_extract import lines
OUT='/private/tmp/claude-501/s/826141793762/scratchpad/d0-setup/'
def p_body(ls):
    ps=[b['y']-a['y'] for a,b in zip(ls,ls[1:]) if 30<b['y']-a['y']<70]
    return statistics.median(ps) if ps else 45
def split_notes(copy,odd,thr=41):
    L,W,H=lines(copy,odd)
    res=[]
    for h in (0,1):
        ls=[l for l in L[h] if 0.12*H<l['y']<0.95*H]
        k=len(ls)-1
        while k>0 and ls[k]['y']-ls[k-1]['y']<thr: k-=1
        run=ls[k:] if len(ls)-k>=3 and ls[k]['y']>0.45*H else []
        res.append(run)
    return res
if __name__=='__main__':
    copy=sys.argv[1]
    allt=[]
    for odd in range(191,286,2):
        r=split_notes(copy,odd)
        txt=[]
        for h in (0,1):
            for l in r[h]: txt.append(l['t'])
        allt.append((odd,txt))
        print(odd,[len(x) for x in r],file=sys.stderr)
    json.dump(allt,open(OUT+f'notes_raw_{copy}.json','w'))
