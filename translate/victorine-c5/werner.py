# Werner of St Blasien, Libri deflorationum (10602) against our Latin: align by script, list every place the words differ.
import sys,json,difflib,collections,csv,bisect
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
from lib import *
K=8
A=tei_tokens(SD+'patched.xml'); B=tei_tokens(10602)
VOC=vocab()
idx=collections.defaultdict(list)
for i in range(len(A)-K+1): idx[tuple(a[0] for a in A[i:i+K])].append(i)
kb=[b[0] for b in B]; last={}; runs=[]
for j,key in enumerate(zip(*[kb[q:] for q in range(K)])):
    for i in idx.get(key,()):
        d=i-j; v=last.get(d)
        if v and v[1]==j-1: v[1]=j
        else:
            if v: runs.append((d,v[0],v[1]))
            last[d]=[j,j]
for d,v in last.items(): runs.append((d,v[0],v[1]))
R=[]   # (our_start, our_end_excl, his_start, his_end_excl)
for d,j0,j1 in runs: R.append((j0+d,j1+K+d,j0,j1+K))
R.sort()
print('runs',len(R),'words in runs',sum(r[1]-r[0] for r in R))
# neighbours by our position: consecutive runs whose gaps are small on both sides (Werner copies in order, with his own omissions)
chain=[]; seen=set()
for r in R:
    chain.append(r)
cov=len({q for r in R for q in range(r[0],r[1])})
cm=chunk_map(A)
rows=[]; spell=0; ndiff=0
for a in range(len(chain)-1):
    r1,r2=chain[a],chain[a+1]
    ga=A[max(r1[1]-0,0):r2[0]]; gb=B[r1[3]:r2[2]]
    if not (0<=r2[0]-r1[1]<=60 and 0<=r2[2]-r1[3]<=60): continue   # separate passages, not a variant
    if not ga and not gb: continue
    # include 3 words context
    ia=r1[1]; ib=r1[3]
    sm=difflib.SequenceMatcher(None,[x[0] for x in ga],[x[0] for x in gb],autojunk=False)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        ours=A[ia+i1:ia+i2]; his=B[ib+j1:ib+j2]
        ctxa=' '.join(x[1] for x in A[ia+i1-4:ia+i1]); ctxb=' '.join(x[1] for x in A[ia+i2:ia+i2+3])
        ow=' '.join(x[1] for x in ours); hw=' '.join(x[1] for x in his)
        if ours and his and len(ours)==len(his) and all(strongfold(x[1])==strongfold(y[1]) for x,y in zip(ours,his)): spell+=1; continue
        if not ours and not his: continue
        nono=[x for x in ours if VOC.get(x[0],0)<2 and not x[1].isdigit()]; nonh=[x for x in his if VOC.get(x[0],0)<2 and not x[1].isdigit()]
        neg=any(x[0] in NEGS for x in ours+his)
        if nono and not nonh: cls='one-does-not-construe: ours has a non-word ('+' '.join(x[1] for x in nono)+')'
        elif nonh and not nono: cls='one-does-not-construe: his has a non-word ('+' '.join(x[1] for x in nonh)+')'
        elif nonh and nono: cls='both-odd (non-words on both sides)'
        else: cls='both-construe'
        if neg: cls+=' [NEGATIVE]'
        kind={'replace':'differs','delete':'ours-has-more','insert':'his-has-more'}[tag]
        rows.append([ours[0][2] if ours else A[ia+i1-1][2],cm[ia+i1] if ia+i1<len(cm) else '',ctxa+' [['+ow+']] '+ctxb,hw,(his[0][2] if his else B[ib+j1-1][2]),kind,cls])
        ndiff+=1
with open(F+'WERNER.tsv','w') as o:
    o.write('our_col\tour_chunk\tour_words (context, differing words in [[ ]])\this_words\this_col (PL 157)\tkind\tclass\n')
    for r in sorted(rows,key=lambda r:(r[0],r[1])): o.write('\t'.join(str(x).replace('\t',' ') for x in r)+'\n')
cnt=collections.Counter(r[6].split(' (')[0].split(' [')[0] for r in rows)
open(F+'WERNER-SUMMARY.txt','w').write(f'{len(R)} aligned runs of 8+ words, {cov} of our {len(A)} words stand in runs; spelling-only differences left out: {spell}; listed: {len(rows)} {dict(cnt)}\n')
print(open(F+'WERNER-SUMMARY.txt').read())
