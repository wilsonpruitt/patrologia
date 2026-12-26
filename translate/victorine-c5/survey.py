import re,glob,os,collections,json
P='sources/pl/tei/'
raw=open(P+'11082.xml',encoding='utf-8').read(); b=raw[raw.find('<text'):]
W=lambda x:re.findall(r'\w+',re.sub(r'<[^>]+>',' ',re.sub(r'<note\b.*?</note>',' ',x,flags=re.S)))
pb=[(m.start(),m[0]) for m in re.finditer(r'<pb\b[^>]*>',b)]
print(pb[:3])
num=[(p,re.search(r'n="([^"]*)"',t)[1]) for p,t in pb]
prev=0
for p,n in num:
    d=int(re.search(r'\d+',n)[0]); 
    if d<prev: print('nonmono',prev,n,p)
    prev=max(prev,d) if d-prev<3 else (print('jump',prev,n) or d)
def col(p):
    c='?'
    for q,n in num:
        if q>p: break
        c=n
    return c
hs=[(m.start(),re.sub(r'\s+',' ',re.sub('<[^>]+>','',m[1]))) for m in re.finditer(r'<head\b[^>]*>(.*?)</head>',b,re.S)]
marks=[(p,t) for p,t in hs if re.search(r'^PARS|^LIBRI|^INCIPIT|^PRAEF|^PROLOGUS|^TABULA',t)]
for i,(p,t) in enumerate(marks):
    e=marks[i+1][0] if i+1<len(marks) else len(b)
    n=sum(1 for q,_ in hs if p<q<e)
    print(f'{len(W(b[p:e])):6} {n:3}ch {col(p):6} {t[:60]}')
notes=re.findall(r'<note\b[^>]*>(.*?)</note>',b,re.S); print('notes',len(notes),sum(len(x.split()) for x in notes)); L=[x for x in notes if len(x.split())>8]; print('long',len(L)); [print('  ',re.sub(r'\s+',' ',x)[:200]) for x in L[:12]]
t=' '.join(w.lower() for w in W(b)); 
for k in ['sacrament','virtus','virtut','res sacramenti','fundere','condition','restaurat','reparat','institut','sanctificat','justiti','justific','charita','dilect','dilig','fides','signum','signific','similitud','persona','voluntas','permis','praecept','conjug','matrimon','consens','concupisc','poeniten','confess','remiss','claves|clavium','ratio']: print(k,len(re.findall(r'\b(?:'+k+')',t)),end=' · ')
print()
f=lambda w:w.lower().replace('æ','ae').replace('œ','oe').replace('ae','e').replace('oe','e').replace('j','i').replace('v','u').replace('ch','c')
A=[f(w) for w in W(b)]
N=9; G=collections.defaultdict(list)
for i in range(len(A)-N+1): G[tuple(A[i:i+N])].append(i)
rep=[v for v in G.values() if len(v)>1]; print('internal repeated positions',len({x for v in rep for x in v}))
res=[]
for fn in glob.glob(P+'*.xml'):
    i=os.path.basename(fn)[:-4]
    if i=='11082': continue
    x=open(fn,encoding='utf-8').read(); B=[f(w) for w in W(x[x.find('<text'):])]
    c=set(); 
    for j in range(len(B)-N+1):
        v=G.get(tuple(B[j:j+N]))
        if v: 
            for q in v: c.update(range(q,q+N))
    if len(c)>250: res.append((len(c),i,re.sub(r'\s+',' ',(re.search(r'<title[^>]*>(.*?)</title>',x,re.S) or [0,''])[1])[:50],re.sub('<[^>]+>|\s+',' ',(re.search(r'<author[^>]*>(.*?)</author>',x,re.S) or [0,''])[1])[:40],min(c),max(c),len(B)))
for r in sorted(res,reverse=True)[:45]: print(r)
print('=====')
def runs(i):
    x=open(P+i+'.xml',encoding='utf-8').read(); B=[f(w) for w in W(x[x.find('<text'):])]; c=set()
    for j in range(len(B)-N+1):
        for q in G.get(tuple(B[j:j+N]),()): c.update(range(q,q+N))
    return c
lens=[]; 
for i,(p,t) in enumerate(marks):
    e=marks[i+1][0] if i+1<len(marks) else len(b); a=len(W(b[:p])); lens.append((a,a+len(W(b[p:e])),t[:34]))
for i in ['10602','11081','11089','11062','11085','11064','11093','11091','11103','10721','7300','21364','11468','11192','7323']:
    c=runs(i); print(i,len(c),' | '.join(f'{t[:26]}:{k}' for a,z,t in lens if (k:=sum(a<=q<z for q in c))>=60))
