import sys,json,re,difflib,os
sys.path.insert(0,'/private/tmp/claude-501/s/826141793762/scratchpad/vicB-setup')
from common import *
VOC=json.load(open(S+'vocab.json'))
NEG={'non','nec','ne','neque','nisi','nihil','nil','nullus','nulla','nullum','nunquam','numquam','haud','nemo','nullo','nulli','nullam','nullius','nulle'}
SMALL=NEG|{'et','in','est','sed','ut','si','qui','quae','quod','cum','quia','ad','ex','de','a','ab','per','id','ea'}
def ocr_tokens(copy,odd):
    d=json.load(open(S+f'ocr/{copy}/c{odd}.json'))
    ws=d['words']; out=[]
    i=0
    while i<len(ws):
        w=dict(ws[i]); t=w['t']
        # hyphen join
        if re.search(r'[A-Za-z\u00c0-\u024f]{2}[-\u2010\u2011\u2012\u2013]$',t) and i+1<len(ws) and ws[i+1]['h']==w['h'] and ws[i+1]['l']!=w['l']:
            nx=ws[i+1]; w['t']=t[:-1]+nx['t']; w['x2']=nx['x']; w['y2']=nx['y']; w['ht2']=nx['ht']; i+=1
        i+=1
        if w['t'] in ('A','B','C','D','a','b','c','d','|','—','-','—.'): 
            if w['t'] in ('A','B','C','D'): continue
        k=fold(w['t'])
        if not k: continue
        w['k']=k; out.append(w)
    return out
def match_page(A,B):
    """A: tei tokens (with 'k'); B: ocr tokens. return per-A reading list, inserts dict"""
    ka=[a['k'] for a in A]; kb=[b['k'] for b in B]
    sm=difflib.SequenceMatcher(None,ka,kb,autojunk=False)
    read=[None]*len(A); ins={}
    def sim(x,y): return difflib.SequenceMatcher(None,x,y).ratio()
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for d in range(i2-i1): read[i1+d]=('eq',B[j1+d])
        elif tag=='delete':
            for i in range(i1,i2): read[i]=('del',None)
        elif tag=='insert':
            ins.setdefault(i1,[]).extend(B[j1:j2])   # inserted after A[i1-1]
        else:
            # NW alignment inside block
            a=list(range(i1,i2)); b=list(range(j1,j2))
            n,m=len(a),len(b)
            sc=[[0]*(m+1) for _ in range(n+1)]; bt=[[None]*(m+1) for _ in range(n+1)]
            for x in range(1,n+1): sc[x][0]=0; bt[x][0]='u'
            for y in range(1,m+1): sc[0][y]=0; bt[0][y]='l'
            for x in range(1,n+1):
                for y in range(1,m+1):
                    s=sim(ka[a[x-1]],kb[b[y-1]]); s=s if s>=0.5 else -1
                    best=(sc[x-1][y-1]+s,'d'); 
                    if sc[x-1][y]>best[0]: best=(sc[x-1][y],'u')
                    if sc[x][y-1]>best[0]: best=(sc[x][y-1],'l')
                    sc[x][y],bt[x][y]=best
            x,y=n,m; pairs=[]
            while x>0 or y>0:
                m_=bt[x][y]
                if x>0 and y>0 and m_=='d': pairs.append(('r',a[x-1],b[y-1])); x-=1; y-=1
                elif x>0 and (y==0 or m_=='u'): pairs.append(('d',a[x-1],None)); x-=1
                else: pairs.append(('i',a[x] if x<n else i2,b[y-1])); y-=1
            pairs.reverse()
            for p,ai,bj in pairs:
                if p=='r': read[ai]=('rep',B[bj])
                elif p=='d': read[ai]=('del',None)
                else:
                    pos=ai if ai<=len(A) else i2
                    ins.setdefault(pos,[]).append(B[bj])
    return read,ins
def nb_eq(per,copies,i,n):
    ok=0
    for c in copies:
        r=per[c][0]
        a=r[i-1] if i>0 else None; b=r[i+1] if i+1<n else None
        if a and b and a[0]=='eq' and b[0]=='eq': ok+=1
    return ok>=2
def run(idno):
    vol=WORKS[idno]; T=tei_tokens(idno)
    for t in T: t['k']=fold(t['t'])
    T=[t for t in T if t['k']]
    pages=sorted(set(t['page'] for t in T)); flags=[]
    copies=COPIES[vol]
    for pg in pages:
        idx=[i for i,t in enumerate(T) if t['page']==pg]
        A=[T[i] for i in idx]
        per={}
        for c in copies:
            B=ocr_tokens(c,pg)
            read,ins=match_page(A,B)
            # trim inserts outside matched span
            eqs=[i for i,r in enumerate(read) if r and r[0]=='eq']
            lo,hi=(eqs[0],eqs[-1]) if eqs else (0,len(A))
            per[c]=(read,ins,lo,hi)
        n=len(A)
        for i in range(n):
            ka=A[i]['k']; votes={}
            eq=0; dels=0
            for c in copies:
                read,ins,lo,hi=per[c]
                r=read[i]
                if r is None: continue
                if r[0]=='eq': eq+=1
                elif r[0]=='del': dels+=1
                else: votes.setdefault(r[1]['k'],[]).append((c,r[1]))
            tot=len(copies)
            # letters
            for kb,lst in votes.items():
                if len(lst)>=2 and len(lst)>=eq and VOC.get(kb,0)>=2 and not (conf(kb)==conf(ka) and VOC.get(ka,0)>3*VOC.get(kb,0)):
                    flags.append(dict(idno=idno,page=pg,i=idx[i],typ='letters',tei=A[i]['t'],alt=lst[0][1]['t'],ncop=len(lst),eq=eq,copies=[c for c,_ in lst],col=A[i]['col'],boxes={c:b for c,b in lst}))
            # nonword
            if eq==0 and VOC.get(ka,0)<2 and not any(len(l)>=2 for l in votes.values()):
                alts=[ (c,b['t']) for kb,l in votes.items() for c,b in l]
                flags.append(dict(idno=idno,page=pg,i=idx[i],typ='nonword',tei=A[i]['t'],alt=' / '.join(a for _,a in alts),ncop=0,eq=eq,copies=[c for c,_ in alts],col=A[i]['col'],boxes={c:b for kb,l in votes.items() for c,b in l}))
            # delete: tei word absent in >=2 copies
            if dels>=2 and dels>=eq and eq==0 and not re.fullmatch(r'[ivxlcdm\d]+',ka) and (len(ka)>=2 or ka in SMALL) and nb_eq(per,copies,i,n):
                inside=all(per[c][2]<=i<=per[c][3] for c in copies if per[c][0][i] and per[c][0][i][0]=='del')
                if inside:
                    flags.append(dict(idno=idno,page=pg,i=idx[i],typ='del',tei=A[i]['t'],alt='',ncop=dels,eq=eq,copies=[c for c in copies if per[c][0][i] and per[c][0][i][0]=='del'],col=A[i]['col'],boxes={c:per[c][0][i-1][1] for c in copies if i>0 and per[c][0][i-1] and per[c][0][i-1][0]=='eq'}))
            # negative single-copy disagreement
            if ka in NEG and eq<tot and eq>=1 and any(VOC.get(b['k'],0)>=2 for l in votes.values() for c,b in l) and not any(f['i']==idx[i] and f['idno']==idno for f in flags):
                alts=[(c,b['t']) for kb,l in votes.items() for c,b in l]
                if alts or dels:
                    flags.append(dict(idno=idno,page=pg,i=idx[i],typ='neg1',tei=A[i]['t'],alt=' / '.join(a for _,a in alts) or '(absent)',ncop=len(alts)+dels,eq=eq,copies=[c for c,_ in alts],col=A[i]['col'],boxes={c:b for kb,l in votes.items() for c,b in l}))
        # inserts
        for pos in range(n+1):
            agg={}
            for c in copies:
                read,ins,lo,hi=per[c]
                if pos in ins and lo<=pos<=hi+1 and pos>lo:
                    k=' '.join(b['k'] for b in ins[pos])
                    agg.setdefault(k,[]).append((c,ins[pos]))
            for k,l in agg.items():
                if len(l)>=2 and all(VOC.get(x,0)>=2 for x in k.split()) and len(k.split())<=3:
                    flags.append(dict(idno=idno,page=pg,i=idx[pos-1] if pos>0 else idx[0],typ='insert',tei=A[pos-1]['t'] if pos>0 else '',alt=' '.join(b['t'] for b in l[0][1]),ncop=len(l),eq=len(copies)-len(l),copies=[c for c,_ in l],col=A[pos-1]['col'] if pos>0 else A[0]['col'],boxes={c:v[0] for c,v in l}))
    return T,flags
if __name__=='__main__':
    out={}
    for idno in (sys.argv[1:] or WORKS):
        T,fl=run(idno)
        out[idno]=fl
        from collections import Counter
        print(idno,len(T),len(fl),Counter(f['typ'] for f in fl))
    json.dump(out,open(S+'flags.json','w'))
