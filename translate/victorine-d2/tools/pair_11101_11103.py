# D2: part one (11101, Excerptiones allegoricae) and Sermones (11103) against each other: runs of 8+ identical words -> PAIR-11101-11103.tsv
import sys,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2')
from lib import *
A=tei_tokens('11101'); B=tei_tokens('11103')
ka=[a[0] for a in A]; kb=[b[0] for b in B]
N=8; idx=collections.defaultdict(list)
for j in range(len(kb)-N+1): idx[tuple(kb[j:j+N])].append(j)
runs=[]; i=0; used=set()
while i<len(ka)-N+1:
    js=idx.get(tuple(ka[i:i+N]))
    if js:
        j=js[0]; n=N
        while i+n<len(ka) and j+n<len(kb) and ka[i+n]==kb[j+n]: n+=1
        runs.append((i,j,n)); i+=n
    else: i+=1
with open(F+'PAIR-11101-11103.tsv','w') as o:
    o.write('11101 col\t11103 col\twords\t11101 words\n')
    for i,j,n in runs: o.write(f"{A[i][2]}\t{B[j][2]}\t{n}\t{' '.join(a[1] for a in A[i:i+min(n,16)])}\n")
print(len(A),len(B),len(runs),sum(r[2] for r in runs))
