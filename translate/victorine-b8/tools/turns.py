import re,json,sys,html
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-b8/sweep')
from common import fold,ROOT,S
TEI=ROOT+'sources/pl/tei/11529.xml'
def load(): return open(TEI,encoding='utf-8').read()
LAB=re.compile(r'\b(RICH|HUGO|Hugo)\.')
def turns(t):
    out=[]
    col='0601A'
    pos=0
    for m in re.finditer(r'<pb n="([^"]+)"/>|\b(RICH|HUGO|Hugo)\.',t):
        if m.group(1): col=m.group(1); continue
        after=re.sub(r'<[^>]+>',' ',t[m.end():m.end()+400]); 
        words=after.split()[:5]
        out.append(dict(pos=m.start(),end=m.end(),col=col,lab=m.group(2)+'.',words=words))
    return out
def ocr(pg,copy='s262'):
    d=json.load(open(S+f'ocr/pl196-{copy}/c{pg:04d}.json'))
    return d['words']
if __name__=='__main__':
    t=load(); T=turns(t)
    bad=0
    cache={}
    res=[]
    for n,x in enumerate(T,1):
        c=int(re.match(r'\d+',x['col']).group()); pg=c if c%2 else c-1
        key=pg
        if key not in cache: cache[key]=ocr(pg)
        W=cache[key]; F=[fold(w['t']) for w in W]
        want=[fold(w) for w in x['words'][:3]]
        found=None
        for i in range(1,len(W)-3):
            if F[i:i+3]==want:
                found=W[i-1]['t']; break
        if found is None:
            # try pages around (label may be across page)
            for pg2 in (pg-2,pg+2):
                if pg2 not in cache: 
                    try: cache[pg2]=ocr(pg2)
                    except Exception: cache[pg2]=[]
                W2=cache[pg2]; F2=[fold(w['t']) for w in W2]
                for i in range(1,len(W2)-3):
                    if F2[i:i+3]==want: found=W2[i-1]['t']+'@'+str(pg2); break
                if found: break
        res.append((n,x['col'],x['lab'],found,' '.join(x['words'])))
    for r in res: print('\t'.join(map(str,r)))
