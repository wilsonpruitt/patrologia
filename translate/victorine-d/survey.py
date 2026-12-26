"""Every unit (one <head>) of D1-D3 against every PL file: runs of 8+ words. -> UNITS-<idno>.tsv, SOURCES.tsv"""
import re,glob,os,collections,json,html,pickle
P='sources/pl/tei/'; O='translate/victorine-d/'; N=8; IDS=['11068','11052','11093']
def body(i):
    x=open(P+i+'.xml',encoding='utf-8').read(); return html.unescape(x[x.find('<text>'):])
def f(w): return w.lower().replace('æ','ae').replace('œ','oe').replace('ae','e').replace('oe','e').replace('j','i').replace('v','u').replace('y','i').replace('ch','c').replace('ph','f')
def W(x): return [f(w) for w in re.findall(r'[^\W\d_]+',re.sub(r'<[^>]+>',' ',re.sub(r'<note\b[^>]*>(?:(?!<note).)*?</note>',' ',x,flags=re.S)))]
state={}; meta={}
for w in (lambda d:d if isinstance(d,list) else list((d.get('works',d)).values()) if isinstance(d.get('works',d),dict) else d['works'])(json.load(open('data/works.json'))):
    for t in w.get('texts',[]):
        i=str(t.get('idno')); s=t.get('englishState') or (w.get('translation')or{}).get('englishState'); state[i]='LIVE' if s=='ours' else ''; meta[i]=((w.get('author') or '')[:38],(t.get('title') or '')[:52],t.get('volume'))
units=[]; G=collections.defaultdict(list); tok=[]
for i in IDS:
    b=body(i); hs=list(re.finditer(r'<head\b[^>]*>(.*?)</head>',b,re.S)); part=''; col='?'
    pbs=[(m.start(),m[1]) for m in re.finditer(r'<pb n="(\w+)"',b)]
    for k,h in enumerate(hs):
        t=re.sub(r'\s+',' ',re.sub('<[^>]+>','',h[1])).strip()
        if re.match(r'(LIBER|LIBRI|PARS|SERMO|APPENDIX)\b',t): part=t[:60]
        e=hs[k+1].start() if k+1<len(hs) else len(b); w=W(b[h.end():e]); a=len(tok); tok+=w+['#']*N
        c=[n for p,n in pbs if p<h.start()]; units.append(dict(work=i,k=k,part=part,head=t,col=c[-1] if c else '-',a=a,z=a+len(w),n=len(w)))
for q in range(len(tok)-N+1):
    g=tok[q:q+N]
    if '#' not in g: G[tuple(g)].append(q)
owner=[None]*len(tok)
for u in units:
    for q in range(u['a'],u['z']): owner[q]=u
cov=collections.defaultdict(dict) # source -> set of positions
for fn in sorted(glob.glob(P+'*.xml')):
    i=os.path.basename(fn)[:-4]
    if i in IDS: continue
    x=open(fn,encoding='utf-8').read(); B=W(html.unescape(x[x.find('<text>'):])); c=set()
    for j in range(len(B)-N+1):
        v=G.get(tuple(B[j:j+N]))
        if v:
            for q in v: c.update(range(q,q+N))
    if c: cov[i]=c
pickle.dump((units,dict(cov),state,meta),open('/private/tmp/claude-501/s/826141793762/scratchpad/dsurvey.pkl','wb'))
# internal: positions also found in an EARLIER unit of D1-D3
inner=set(); innersrc=collections.defaultdict(collections.Counter)
for g,v in G.items():
    if len(v)>1:
        first=owner[v[0]]
        for q in v[1:]:
            o=owner[q]
            if o is not first: inner.update(range(q,q+N)); innersrc[(o['work'],o['k'])][(first['work'],first['k'])]+=1
allc=set().union(*cov.values()); live=set().union(*[c for i,c in cov.items() if state.get(i)=='LIVE'])
for i in IDS:
    U=[u for u in units if u['work']==i]; r=[q for u in U for q in range(u['a'],u['z'])]
    print(i,'units',len(U),'words',len(r),'| in some PL file',sum(q in allc for q in r),'| in a LIVE work of ours',sum(q in live for q in r),'| repeated inside D',sum(q in inner for q in r))
    with open(f'{O}UNITS-{i}.tsv','w') as F:
        F.write('k\tcol\twords\tpct_any\tpct_live\tpct_inner\tsources (words)\tpart\thead\n')
        for u in U:
            R=set(range(u['a'],u['z'])); n=max(1,u['n']); s=sorted(((len(c&R),j) for j,c in cov.items() if len(c&R)>=N),reverse=True)[:5]
            F.write('\t'.join(map(str,[u['k'],u['col'],u['n'],round(100*len(R&allc)/n),round(100*len(R&live)/n),round(100*len(R&inner)/n),' · '.join(f"{j}{'*' if state.get(j)=='LIVE' else ''}:{a}" for a,j in s),u['part'],u['head'][:90]]))+'\n')
    R=set(r); print('   top:'); 
    for a,j in sorted(((len(c&R),j) for j,c in cov.items()),reverse=True)[:32]: print('    ',a,j,state.get(j,''),meta.get(j))
