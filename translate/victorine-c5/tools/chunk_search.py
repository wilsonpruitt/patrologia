import subprocess,glob,re,statistics,json,os,sys
ROOT='/Users/wilsonpruitt/patrologia/'
def chunks():
    out=[]
    for f in sorted(glob.glob(ROOT+'src/latin/11082/0*.md')):
        t=open(f).read(); fm,body=t.split('\n---\n',1)
        heads=json.loads(re.search(r'^heads: (.*)$',fm,re.M)[1]); w=int(re.search(r'^words: (\d+)',fm,re.M)[1])
        first=re.search(r'^colFirst: "?(\w+)',fm,re.M)[1]
        out.append((os.path.basename(f)[:4],w,heads,first,body))
    return out
def check(ch):
    bad=[]
    for k,(n,w,h,first,body) in enumerate(ch):
        hs=[x.split(' *')[0] for x in h]
        tab=[x for x in hs if x.startswith('TABULA') and not x.startswith('TABULA PROLOGI')]
        if tab: hs=[x for x in hs]
        if tab and len([x for x in hs if not x.startswith('TABULA')])>0: bad.append('table mixed '+n)
        if any(x.startswith('INCIPIT PROLOGUS SECUNDI') for x in hs) and not hs[0].startswith('INCIPIT PROLOGUS SECUNDI'): bad.append('bookII prologue not first '+n)
        if any(x.startswith('LIBRI PRIORIS DE SAC') for x in hs) and not hs[0].startswith('LIBRI PRIORIS'): bad.append('prologue I not first '+n)
        if any(x.startswith('INCIPIT LIBER SECUNDUS') for x in hs) and not hs[0].startswith('INCIPIT LIBER SECUNDUS'): bad.append('bookII head not first '+n)
        if any(x.startswith('INCIPIT LIBER PRIMUS') for x in hs) and not hs[0].startswith('INCIPIT LIBER PRIMUS') and not hs[0].startswith('CAP. VII. *De numero'): pass
    return bad
res=[]
for tg in range(1250,1801,10):
    for mx in range(1400,2401,100):
        if mx<tg: continue
        r=subprocess.run(['node','scripts/chunk-work.mjs','11082','--target',str(tg),'--max',str(mx)],cwd=ROOT,capture_output=True,text=True)
        if r.returncode: continue
        ch=chunks(); bad=check(ch); w=[c[1] for c in ch]
        res.append((len(bad),tg,mx,len(ch),round(statistics.mean(w)),sum(1 for x in w if x<700),max(w),bad[:3]))
res.sort()
for r in res[:15]: print(r)
