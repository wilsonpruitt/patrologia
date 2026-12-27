# our own Greek on site (Dionysius, Maximus, Dorotheus ...) against the Pandect: five-word runs not in the Bible -> OURGREEK.tsv
import re,glob,collections,sys,bisect
D='translate/palestine-p2/'; sys.path.insert(0,D); import places as P
bib=set()
for k,w in P.V:
    for j in range(len(w)-4): bib.add(tuple(w[j:j+5]))
K='raw/kraken/antiochus-pandectes/ruled/p-%04d.txt'; toks=[];pend=''
for p in range(720,935):
    for n,l in enumerate(open(K%p),1):
        t=l.strip(); w=P.ws(t)
        if len(re.findall('[α-ωἀ-ῼά-ώ]',t))<4: continue
        if pend and w: w[0]=pend+w[0]; pend=''
        if t.endswith('-') and w: pend=w.pop()
        toks+=[(x,p,n) for x in w]
A=collections.defaultdict(list)
for j in range(len(toks)-4): A[tuple(x[0] for x in toks[j:j+5])].append(j)
ch=[]
for l in open(D+'CHAPTERS.tsv'):
    c=l.split('\t'); m=re.match(r'p(\d+):(\d+)',c[1]) if len(c)>1 else None
    if m: ch.append((int(m[1]),int(m[2]),c[0]))
ch.sort(); H=lambda a: ch[max(0,bisect.bisect_right([(x,y) for x,y,_ in ch],toks[a][1:])-1)][2]
out=[]
for f in glob.glob('src/greek/*/*.md'):
    name=f.split('/')[2]
    if name.startswith('antiochus'): continue
    b=re.sub(r'\[[^\]]*\]|⟦[^⟧]*⟧','',open(f).read()); w=P.ws(re.sub(r'[-‐]\s*\n','',b)); s=set()
    for j in range(len(w)-4):
        g=tuple(w[j:j+5])
        if g in A and g not in bib:
            for a in A[g]: s|=set(range(a,a+5))
    h=collections.defaultdict(list)
    for a in s: h[H(a)].append(a)
    for k,v in h.items():
        if len(v)>=12: a,b=min(v),max(v); out.append((len(v),k,'p%d.%02d'%toks[a][1:],'p%d.%02d'%toks[b][1:],name,f.split('/')[3][:-3],' '.join(t[0] for t in toks[a:a+10])))
out.sort(key=lambda o:-o[0])
open(D+'OURGREEK.tsv','w').write('words\thomily\tfrom\tto\twork\tchunk\tGreek\n'+''.join('\t'.join(map(str,o))+'\n' for o in out))
print(len(out)); [print(*o) for o in out[:30]]
