# CENSUS-DOUBLES.tsv: runs of 8+ words that occur twice (or more) inside the work. Read from the final chunks.
import sys,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/census')
from lib import *
S=our_stream(); ks=[s[0] for s in S]; K=8
idx=collections.defaultdict(list)
for i in range(len(ks)-K+1): idx[tuple(ks[i:i+K])].append(i)
pairs=set()
for g,ps in idx.items():
    if len(ps)<2: continue
    for x in range(len(ps)):
        for y in range(x+1,min(len(ps),x+6)):
            if ps[y]-ps[x]>=K: pairs.add((ps[x],ps[y]))
byd=collections.defaultdict(list)
for a,b in pairs: byd[b-a].append(a)
runs=[]
for d,aa in byd.items():
    aa.sort(); s=aa[0]; p=aa[0]
    for a in aa[1:]+[None]:
        if a is not None and a==p+1: p=a; continue
        runs.append((s,s+d,p+K-s)); 
        if a is not None: s=p=a
# drop runs lying inside a longer run of another diagonal with identical A
runs.sort(key=lambda r:(-r[2],r[0]))
rows=[]
for a,b,n in runs:
    rows.append((n,S[a][3],S[a][2],S[b][3],S[b][2],' '.join(w[1] for w in S[a:a+min(n,16)])+(' ...' if n>16 else '')))
rows.sort(key=lambda r:(-r[0],r[1],r[2]))
with open(F+'CENSUS-DOUBLES.tsv','w') as o:
    o.write('run_words\tfirst_chunk\tfirst_col\tsecond_chunk\tsecond_col\tbegins\n')
    for r in rows: o.write('\t'.join(map(str,r))+'\n')
print(len(rows), collections.Counter(min(r[0],60)//10*10 for r in rows))
