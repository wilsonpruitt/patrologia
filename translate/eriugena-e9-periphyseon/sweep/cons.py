import sys, os, json, collections, difflib, re
import common; common.CH=os.environ['CHDIR'].rstrip('/')+'/'
from align import *; import an2
from an2 import *
toks=common.tei_tokens(); LE=sorted({t['leaf'] for t in toks})
def streams(leaf):
    for kind in SRCS:
        f=src_file(kind,leaf)
        if not f or not os.path.exists(f): continue
        A=json.load(open(f))
        if kind=='lyonx':
            for r in 'LR': A['passes'][r]['n1_tsv']=''
        for nm,st in build_streams(A,['L','R']).items():
            if st: yield ('lyon' if kind=='lyonx' else kind),nm,st
def lk(k): return k.split('|')[0]
out=[]
for leaf in LE:
    T=[t for t in toks if t['leaf']==leaf]; K=[ckey(t['t'],True) for t in T]
    conf=collections.defaultdict(set); cn=collections.Counter(); alt=collections.defaultdict(lambda: collections.defaultdict(lambda: [set(),0,'']))
    for kind,nm,st in streams(leaf):
        ok=[ckey(w[0]) for w in st]
        for op,a,b,c,d in difflib.SequenceMatcher(None,K,ok,autojunk=False).get_opcodes():
            if op=='equal':
                for i in range(a,b): conf[i].add(kind); cn[i]+=1
                continue
            if a==0 or b==len(K): 
                if op=='insert': continue
            if b-a<=3 and d-c<=12:
                s=' '.join(ok[c:d]); e=alt[(a,b)][s]; e[0].add(kind); e[1]+=1; e[2]=' '.join(w[0] for w in st[c:d])
            # single word aligned inside a bigger block
            if b-a==d-c and b-a>1:
                for q in range(b-a):
                    if K[a+q]!=ok[c+q]:
                        e=alt[(a+q,a+q+1)][ok[c+q]]; e[0].add(kind); e[1]+=1; e[2]=st[c+q][0]
    for (a,b),d in alt.items():
        tei=K[a:b]; tl=''.join(lk(x) for x in tei)
        for s,(cp,n,raw) in d.items():
            sl=''.join(lk(x) for x in s.split())
            kindd='letters' if sl.lower()!=tl.lower() else ('space' if len(s.split())!=b-a else ('case' if sl!=tl else 'punct'))
            nc=set.intersection(*[conf.get(i,set()) for i in range(a,b)]) if b>a else set()
            out.append(dict(leaf=leaf,a=a,b=b,tei=' '.join(t['t'] for t in T[a:b]),alt=raw,copies=sorted(cp),n=n,conf=sorted(nc),cn=(min(cn[i] for i in range(a,b)) if b>a else 0),kind=kindd,ctx=' '.join(t['t'] for t in T[max(0,a-3):a])+' | '+' '.join(t['t'] for t in T[b:b+3])))
    un=[i for i in range(len(K)) if not conf.get(i)]
    for i in un: out.append(dict(leaf=leaf,a=i,b=i+1,tei=T[i]['t'],alt='',copies=[],n=0,conf=[],cn=0,kind='unconf',ctx=' '.join(t['t'] for t in T[max(0,i-3):i])+' | '+' '.join(t['t'] for t in T[i+1:i+4])))
json.dump(out,open(os.environ['OUT'],'w'),ensure_ascii=False)
print(len(toks),len(out),collections.Counter((o['kind'],len(o['copies'])) for o in out))
