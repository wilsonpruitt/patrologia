import sys,os,re,json,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/sweep')
from common import fold,S
from notes_collate import joinlines,sim
VOC=json.load(open(S+'vocab.json'))
D='/private/tmp/claude-501/s/826141793762/scratchpad/d0-setup/'
Z=json.load(open(D+'notes_zones.json'))
def isw(t):
    k=fold(re.sub(r'[^\w\u00c0-\u024f]','',t)); return VOC.get(k,0)>=2
def collate(a,g,unc,where):
    ta=' '.join(joinlines(a)).split(); tg=' '.join(joinlines(g)).split() if g else None
    if not tg: 
        for t in ta:
            if not isw(t) and len(t)>3: unc.append((where,t,'(no g79)'))
        return ta
    ka=[fold(t) for t in ta]; kg=[fold(t) for t in tg]
    sm=difflib.SequenceMatcher(None,ka,kg,autojunk=False); out=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': out+=ta[i1:i2]
        elif tag=='delete': out+=ta[i1:i2]   # g79 lacks: keep a54
        elif tag=='insert':
            # words only g79 has: take if real words
            ins=tg[j1:j2]
            if all(isw(w) for w in ins) and len(ins)<=3: out+=ins; unc.append((where,'+'+' '.join(ins),'g79-only'))
        else:
            A=ta[i1:i2]; G=tg[j1:j2]
            if len(A)==len(G):
                for x,y in zip(A,G):
                    if fold(x)==fold(y): out.append(x)
                    elif isw(x) and not isw(y): out.append(x)
                    elif isw(y) and not isw(x): out.append(y); unc.append((where,x+' > '+y,'took g79'))
                    elif isw(x) and isw(y): out.append(x); unc.append((where,x+' | '+y,'both real'))
                    else: out.append(x if sim(fold(x),fold(y))>0 else y); unc.append((where,x+' | '+y,'neither'))
            else:
                out+=A; unc.append((where,' '.join(A)+' || '+' '.join(G),'unaligned'))
    return out
if __name__=='__main__':
    unc=[]; stream=[]
    for key in sorted(Z,key=lambda k:(int(k.split(':')[0]),int(k.split(':')[1]))):
        z=Z[key]; odd=int(key.split(':')[0])
        toks=collate(z['a'],z['g'],unc,key)
        stream.append((key,toks))
    json.dump(stream,open(D+'notes_stream.json','w'))
    json.dump(unc,open(D+'notes_unc.json','w'))
    print(sum(len(t) for k,t in stream),'tokens',len(unc),'uncertain')
