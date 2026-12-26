import sys,collections
sys.argv=['x']
exec(open('census_shared.py').read().split("A=toks('11552')")[0])
A=toks('11552'); K=8
idx=collections.defaultdict(list)
for i in range(len(A)-K+1): idx[tuple(a[0] for a in A[i:i+K])].append(i)
last={}; runs=[]
for j in range(len(A)-K+1):
    key=tuple(a[0] for a in A[j:j+K])
    for i in idx[key]:
        if i>=j: continue
        d=j-i
        if d<K: continue
        if d in last and last[d][1]==j-1: last[d][1]=j
        else:
            if d in last: runs.append((d,)+tuple(last[d]))
            last[d]=[j,j]
for d,v in last.items(): runs.append((d,)+tuple(v))
rows=[]
for d,j0,j1 in runs:
    n=j1-j0+K; rows.append((n,A[j0-d][2],A[j0][2],' '.join(a[1] for a in A[j0:j0+12])))
rows.sort(key=lambda r:-r[0])
with open('CENSUS-DOUBLES.tsv','w') as o:
    o.write('words\tfirst_col\trepeat_col\tfirst_12_words\n')
    for r in rows: o.write('%d\t%s\t%s\t%s\n'%r)
print(len(rows)); print(rows[:8])
