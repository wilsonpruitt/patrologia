import sys,json,re,difflib,os
from common import *
VOC=json.load(open(S+'vocab.json'))
NEG={'non','nec','ne','neque','nisi','nihil','nil','nullus','nulla','nullum','nunquam','numquam','haud','nemo','nullo','nulli','nullam','nullius','nulle'}
SMALL=NEG|{'et','in','est','sed','ut','si','qui','quae','quod','cum','quia','ad','ex','de','a','ab','per','id','ea'}
def ocr_tokens(copy,odd):
    d=json.load(open(S+f'ocr/{copy}/c{int(odd):04d}.json'))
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
