# Hermas, Ignatius, other Apostolic Fathers (Lake's Greek, github jtauber/apostolic-fathers, not committed) against the Pandect -> FATHERS.tsv
import re,sys,os,glob,collections,json
sys.path.insert(0,'translate/palestine-p2'); import places as P
SRC=sys.argv[1]; bib=P.V; bibix=P.ix
F=[]
for f in sorted(glob.glob(SRC+'/*.txt')):
    n=os.path.basename(f)[4:-4]
    if n=='list' or not re.match(r'\d{3}-',os.path.basename(f)): continue
    for l in open(f):
        m=re.match(r'(\S+) (.*)',l.strip())
        if m: F.append((n,m.group(1),P.ws(m.group(2))))
ix=collections.defaultdict(set)
for i,(a,b,w) in enumerate(F):
    for j in range(len(w)-3): ix[tuple(w[j:j+4])].add(i)
bib4=set()
for k,w in bib:
    for j in range(len(w)-3): bib4.add(tuple(w[j:j+4]))
ch=[]
for l in open('translate/palestine-p2/CHAPTERS.tsv'):
    c=l.rstrip('\n').split('\t'); m=re.match(r'p(\d+):(\d+)',c[1]) if len(c)>1 else None
    if m: ch.append((int(m.group(1)),int(m.group(2)),c[0]))
K='raw/kraken/antiochus-pandectes/ruled/p-%04d.txt'; toks=[];pend=''
for p in range(720,935):
    for n,l in enumerate(open(K%p),1):
        t=l.strip(); w=P.ws(t); h=t.endswith('-')
        if len(re.findall('[α-ωἀ-ῼά-ώ]',t))<4: continue
        if pend and w: w[0]=pend+w[0]; pend=''
        if h and w: pend=w.pop()
        toks+=[(x,p,n) for x in w]
hit=collections.defaultdict(list)
for j in range(len(toks)-3):
    g=tuple(t[0] for t in toks[j:j+4])
    if g in bib4: continue
    for i in ix.get(g,()): hit[i].append(j)
rows=[]
for i,js in hit.items():
    g=[js[0]]
    def fl(g):
        c={x for j in g for x in range(j,j+4)}
        if len(c)>=6: rows.append((min(c),max(c),len(c),i))
    for j in js[1:]:
        if j-g[-1]>15: fl(g); g=[]
        g.append(j)
    fl(g)
rows.sort(); tot=collections.Counter()
with open('translate/palestine-p2/FATHERS.tsv','w') as o:
    o.write('homily\tfrom\tto\twork\tsection\twords_matched\tsection_words\tGreek\n')
    for a,b,c,i in rows:
        p,n=toks[a][1:]; q,m=toks[b][1:]; h=[x[2] for x in ch if (x[0],x[1])<=(p,n)]
        o.write(f'{h[-1] if h else "?"}\tp{p}.{n:02d}\tp{q}.{m:02d}\t{F[i][0]}\t{F[i][1]}\t{c}\t{len(F[i][2])}\t{" ".join(t[0] for t in toks[a:min(b+1,a+12)])}\n'); tot[(F[i][0],h[-1] if h else '?')]+=c
w=collections.Counter()
for (a,h),c in tot.items(): w[a]+=c
print(w); print(sorted(((c,a,h) for (a,h),c in tot.items()),reverse=True)[:60])
