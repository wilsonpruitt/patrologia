import sys, os, json, re, csv, pickle, bisect, math, difflib
sys.path.insert(0,'.')
from align import *
PM={r[0].split('/')[0]:r for r in csv.reader(open('/Users/wilsonpruitt/patrologia/translate/eriugena-e9-periphyseon/PAGE-MAP.tsv'),delimiter='\t')}
SRCS=['arc','lyon','lyonx','mich','prin']
def fold_rare(w):
    w=''.join(c for c in fold_letters(w).lower() if c.isalpha())
    return w.replace('ae','e').replace('oe','e')
_freq=None
def freq():
    global _freq
    if _freq is None:
        wf=pickle.load(open('/Users/wilsonpruitt/latin-lm/data/wordfreq.pkl','rb'))
        f={}
        for w,c in wf.items():
            k=fold_rare(w); f[k]=f.get(k,0)+c
        own={}
        t=open('/Users/wilsonpruitt/patrologia/sources/pl/tei/9177.xml',encoding='utf8').read()
        t=re.sub(r'<[^>]+>',' ',t)
        for w in t.split():
            k=fold_rare(w); own[k]=own.get(k,0)+1
        _freq=(f,own)
    return _freq
DJ=None
def djvu_keys():
    global DJ
    if DJ is None:
        t=open('djvu.txt',encoding='utf8',errors='replace').read()
        items=[[(w,None) for w in ln.split()] for ln in t.split('\n') if ln.strip()]
        st=clean_stream(items); DJ=(st,[ckey(w[0]) for w in st])
    return DJ
def djvu_pass(keys):
    st,dk=djvu_keys()
    idx={}
    for i in range(len(dk)-4): idx.setdefault(tuple(dk[i:i+5]),[]).append(i)
    s=e=None
    for i in range(0,len(keys)-5):
        h=idx.get(tuple(keys[i:i+5]))
        if h and len(h)==1: s=(i,h[0]); break
    for i in range(len(keys)-6,0,-1):
        h=idx.get(tuple(keys[i:i+5]))
        if h and len(h)==1: e=(i,h[0]+5); break
    if not s or not e: return {}
    lo=max(0,s[1]-s[0]-60); hi=e[1]+(len(keys)-e[0]-5)+60
    sub=dk[lo:hi]
    sm=difflib.SequenceMatcher(None,keys,sub,autojunk=False)
    m={}
    for a,b,n in sm.get_matching_blocks():
        for k in range(n): m[a+k]=1
    return m
def ordinal_map(st,m,ntok):
    gids=sorted({w[2] for w in st})
    ordn={g:i for i,g in enumerate(gids)}
    ext={}
    for w in st:
        if w[1]:
            g=w[2]; l,t,wd,h,cf=w[1][:5]
            e=ext.setdefault(g,[t,t+h,l,l+wd]); e[0]=min(e[0],t); e[1]=max(e[1],t+h); e[2]=min(e[2],l); e[3]=max(e[3],l+wd)
    anch=sorted((i,j) for i,j in m.items())
    ai=[a for a,_ in anch]
    est=[]
    for i in range(ntok):
        if not anch: est.append(0.0); continue
        if i in m: est.append(float(ordn[st[m[i]][2]])); continue
        k=bisect.bisect_left(ai,i)
        if k==0: est.append(float(ordn[st[anch[0][1]][2]])); continue
        if k==len(ai): est.append(float(ordn[st[anch[-1][1]][2]])); continue
        i0,j0=anch[k-1]; i1,j1=anch[k]
        o0=ordn[st[j0][2]]; o1=ordn[st[j1][2]]
        est.append(o0+(o1-o0)*(i-i0)/(i1-i0))
    return est,ordn,gids,ext,anch
def src_file(kind,leaf):
    if kind=='arc':
        n=PM[str(leaf)][2]
        return f'work/ocr/arc_{n[1:]}.json' if n.startswith('n') else None
    return f'work/ocr/{kind}_{leaf}.json'
def process(leaf, toks):
    T=[t for t in toks if t['leaf']==leaf]
    keys=[ckey(t['t'],True) for t in T]
    conf={}; geo={}
    for kind in SRCS:
        f=src_file(kind,leaf)
        if not f or not os.path.exists(f): continue
        A=json.load(open(f))
        if kind=='lyonx':
            for r in 'LR': A['passes'][r]['n1_tsv']=''
        S=build_streams(A,['L','R'])
        for nm,st in S.items():
            m=match(keys,st)
            for i in m: conf.setdefault(i,set()).add(kind+':'+nm)
            if nm=='n1b' and kind!='lyonx': geo[kind]=ordinal_map(st,m,len(T))
    if PM[str(leaf)][2].startswith('n'):
        for i in djvu_pass(keys): conf.setdefault(i,set()).add('d')
    return T,keys,conf,geo
def rare_residue(T,conf,flagged):
    f,own=freq(); out=[]
    for i,t in enumerate(T):
        if i in flagged or i not in conf: continue
        w=t['t']
        if is_greek(w): continue
        core=re.sub(r'^[^\w]+|[^\w]+$','',w)
        if len(re.sub(r'[^A-Za-zÀ-ÿ]','',core))<3: continue
        if core.isupper() or re.fullmatch(r'[IVXLCDMivxlcdm]+',core): continue
        if core[:1].isupper() and i>0 and not re.search(r'[.:;!?]$',T[i-1]['t']) and T[i-1]['t'] not in ('MAG.','DISC.'): continue
        k=fold_rare(core)
        if k and f.get(k,0)-own.get(k,0)<=2: out.append(i)
    return out
