# full-corpus scan: shared runs of >=8 folded words between our work (patched TEI) and every other PL TEI file. Writes shared-raw.jsonl.
import sys,os,glob,json,time,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d3')
from lib import *
K=8
A=tei_tokens(SD+'patched.xml')
idx=collections.defaultdict(list)
for i in range(len(A)-K+1): idx[tuple(a[0] for a in A[i:i+K])].append(i)
print('ours',len(A),len(idx),flush=True)
out=open(SD+'shared-raw.jsonl','w')
t0=time.time(); files=sorted(glob.glob(ROOT+'sources/pl/tei/*.xml'))
for n,fn in enumerate(files):
    idno=os.path.basename(fn)[:-4]
    if idno=='90031': continue   # (our own idno has no file of its own)
    try: B=tei_tokens(fn)
    except Exception as e: continue
    if idno=='11093':   # the parent: keep only Books III-VII (from the head LIBER TERTIUS on), so we do not match ourselves; Book I vs II inside our slice is in census_doubles.py
        tx=open(fn,encoding='utf-8').read(); q=tx.find('LIBER TERTIUS. ADNOTATIONES')
        open(SD+'parent-tail.xml','w',encoding='utf-8').write('<TEI><text><body>'+tx[q-6:])
        B=tei_tokens(SD+'parent-tail.xml')
    kb=[b[0] for b in B]; last={}; runs=[]
    L=len(kb)-K+1
    if L<=0: continue
    for j,key in enumerate(zip(*[kb[q:] for q in range(K)])):
        hit=idx.get(key)
        if hit:
            for i in hit:
                d=i-j
                v=last.get(d)
                if v and v[1]==j-1: v[1]=j
                else:
                    if v: runs.append((d,v[0],v[1]))
                    last[d]=[j,j]
    for d,v in last.items(): runs.append((d,v[0],v[1]))
    for d,j0,j1 in runs:
        nw=j1-j0+K; i0=j0+d
        out.write(json.dumps(dict(n=nw,idno=idno,i=i0,j=j0,ocol=A[i0][2],bcol=B[j0][2],txt=' '.join(a[1] for a in A[i0:i0+12])))+'\n')
    if n%250==0: print(n,idno,round(time.time()-t0),flush=True); out.flush()
out.close(); open(SD+'shared.done','w').write('ok')
