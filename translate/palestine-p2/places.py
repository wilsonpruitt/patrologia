# Greek Bible (Swete LXX, SBLGNT; Textus copy) against the Pandect, line by line -> read/ap-NNN.places.tsv; `check` = test the S notes of finished chunks
import json,re,os,sys,unicodedata as ud,collections,glob
D='translate/palestine-p2/'; H=os.path.expanduser
def ws(t):
    t=ud.normalize('NFD',t); t=''.join(c for c in t if not ud.combining(c)).lower().replace('ς','σ'); return re.findall('[α-ω]+',t)
V=[]
for l in open(H('~/textus/exports/testimonia-greek-ot/swete-lxx.jsonl')):
    r=json.loads(l)
    if r['book'] in('DanOG','SusOG','BelOG','Odes','PssSol','4Macc'): continue
    V.append((r['id'].split(':',1)[-1] if r['id'].startswith('lxx:') else r['id'],ws(r['text'])))
for f in glob.glob(H('~/wpb/raw/SBLGNT/data/sblgnt/text/*.txt')):
    for l in open(f):
        if '\t' in l: a,b=l.split('\t',1); V.append((a,ws(b)))
BC=dict(zip('ABGDEZHQIKLMNCOPRSTUFXYW','αβγδεζηθικλμνξοπρστυφχψω'))
for f in glob.glob(H('~/wpb/raw/catss/*Qoh*')):      # Swete's export lacks Ecclesiastes; CATSS (local match only)
    k=None
    for l in open(f,errors='ignore'):
        m=re.match(r'\S+ (\d+):(\d+)\s*$',l)
        if m: k=('Eccl.%s.%s'%m.groups()); V.append((k,[])); continue
        if k and l.strip(): V[-1][1].append(''.join(BC.get(c,'') for c in l.split()[0].upper()))
ix=collections.defaultdict(set)
for i,(k,w) in enumerate(V):
    for j in range(len(w)-2): ix[tuple(w[j:j+3])].add(i)
def scan(chunk,src):
    toks=[];pend=''
    for l in open(src):
        m=re.match(r'(p\d{4}\.\d+) \| (.*)',l)
        if not m: continue
        t=m.group(2).rstrip(); h=re.search(r'[-\u2010]$',t); w=ws(re.sub(r'᾿\s*','᾿ ',t))
        if pend and w: w[0]=pend+w[0]; pend=''
        if h and w: pend=w.pop()
        toks+=[(x,m.group(1)) for x in w]
    n=len(toks); hit=collections.defaultdict(list)
    for j in range(n-2):
        for i in ix.get(tuple(t[0] for t in toks[j:j+3]),()): hit[i].append(j)
    rows=[]
    for i,js in hit.items():
        js.sort(); g=[js[0]]
        def fl(g):
            cov=set(x for j in g for x in range(j,j+3)); 
            if len(cov)>=4: rows.append((min(cov),max(cov),len(cov),len(V[i][1]),V[i][0]))
        for j in js[1:]:
            if j-g[-1]>12: fl(g); g=[]
            g.append(j)
        fl(g)
    keep=[]
    for r in sorted(rows,key=lambda r:-(r[2])):
        s=set(range(r[0],r[1]+1)); c=[k for k in keep if len(s&set(range(k[0],k[1]+1)))>.5*len(s)]
        if any(k[2]>r[2] for k in c) or len(c)>=4: continue
        keep.append(r)
    keep.sort(); return [(toks[a][1],toks[b][1],k,c,L,' '.join(t[0] for t in toks[a:min(b+1,a+9)])) for a,b,c,L,k in keep]
if __name__=='__main__':
    tot=0
    for n in range(1,46):
        s=D+(f'read/ap-{n:03d}.gr.md' if n>3 else f'ap-{n:03d}.md'); R=scan(n,s); tot+=len(R)
        with open(D+f'read/ap-{n:03d}.places.tsv','w') as f:
            f.write('from\tto\tverse\twords_matched\twords_in_verse\tGreek\n'); [f.write('\t'.join(map(str,r))+'\n') for r in R]
    print(tot,V[0][0],V[20000][0],V[-1][0])
