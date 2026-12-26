import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from notes_extract import lines
def runs(copy,odd,minlen=2,thr=41):
    L,W,H=lines(copy,odd); out=[]
    for h in (0,1):
        ls=[l for l in L[h] if 0.1*H<l['y']<0.95*H]
        cur=[ls[0]] if ls else []; rr=[]
        for a,b in zip(ls,ls[1:]):
            if b['y']-a['y']<thr: cur.append(b)
            else:
                if len(cur)>=minlen: rr.append(cur)
                cur=[b]
        if len(cur)>=minlen: rr.append(cur)
        out.append(rr)
    return out
if __name__=='__main__':
    for odd in map(int,sys.argv[1:]):
        for h,rr in enumerate(runs('a54',odd)):
            for r in rr: print(odd,h,int(r[0]['y']),int(r[-1]['y']),len(r),'|',r[0]['t'][:60],'|',r[-1]['t'][-30:])
