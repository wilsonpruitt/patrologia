# D2: PACKAGES.tsv (three even packages, cut at stint bounds, by words) and FLAGS2-A/B/C.tsv from FLAGS.tsv
import csv,collections
F='/Users/wilsonpruitt/patrologia/translate/victorine-d2/'
st=list(csv.DictReader(open(F+'STINTS.tsv'),delimiter='\t'))
ch={r['chunk']:r for r in csv.DictReader(open(F+'CHUNKS.tsv'),delimiter='\t')}
fl=list(csv.DictReader(open(F+'FLAGS.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
W=[int(s['words']) for s in st]; tot=sum(W)
best=None
for i in range(1,len(st)-1):
    for j in range(i+1,len(st)):
        a,b,c=sum(W[:i]),sum(W[i:j]),sum(W[j:])
        sc=max(a,b,c)-min(a,b,c)
        if best is None or sc<best[0]: best=(sc,i,j)
_,i,j=best
groups={'A':st[:i],'B':st[i:j],'C':st[j:]}
fc=collections.Counter(r['chunk'] for r in fl)
with open(F+'PACKAGES.tsv','w') as o:
    o.write('package\tstints\tchunks\tcolFirst\tcolLast\twords\tflags\n')
    for p,g in groups.items():
        chs=[c for s in g for c in s['chunks'].split(',')]
        o.write(f"{p}\t{g[0]['stint']}-{g[-1]['stint']}\t{chs[0]}-{chs[-1]}\t{g[0]['colFirst']}\t{g[-1]['colLast']}\t{sum(int(s['words']) for s in g)}\t{sum(fc[c] for c in chs)}\n")
        with open(F+f'FLAGS2-{p}.tsv','w') as f:
            f.write('\t'.join(fl[0].keys())+'\n')
            for r in fl:
                if r['chunk'] in chs: f.write('\t'.join(r.values())+'\n')
print(open(F+'PACKAGES.tsv').read())
