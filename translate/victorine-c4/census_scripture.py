import re,html,collections,sys,unicodedata
ROOT='/Users/wilsonpruitt/patrologia/'
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')
    s=re.sub(r'[^a-z]','',s); return s.replace('ae','e').replace('oe','e')
BK={'matth':'Mt','joan':'Jo','psal':'Ps','1cor':'1Cor','rom':'Rom','gen':'Gn','exod':'Ex','1tim':'1Tim','hebr':'Hbr','isa':'Is','isai':'Is','luc':'Lc','ezech':'Ez','ephes':'Eph','sap':'Sap','philip':'Phlp','eccli':'Sir','galat':'Gal','gal':'Gal','job':'Job','jacob':'Jac','act':'Act','apoc':'Apc','1joan':'1Jo','1jo':'1Jo','coloss':'Col','num':'Nm','2cor':'2Cor','marc':'Mc','deut':'Dt','jer':'Jr','jerem':'Jr','prov':'Pr','1petr':'1Ptr','4reg':'4Rg','malac':'Mal','malach':'Mal','2thes':'2Thes','dan':'Dn','1reg':'1Rg','2reg':'2Rg','levit':'Lv','lev':'Lv','joel':'Joel','nahum':'Nah','amos':'Am','eccle':'Ecl','esther':'Est','2esdr':'Neh','isa':'Is','2tim':'2Tim','ii':'2Tim'}
def rom(s):
    v={'I':1,'V':5,'X':10,'L':50,'C':100}; t=0; s=s.upper()
    for i,c in enumerate(s):
        n=v[c]; t+= -n if i+1<len(s) and v[s[i+1]]>n else n
    return t
V=collections.defaultdict(dict)  # book -> chap -> list of (verse, foldedwords)
allv=[]
for l in open(ROOT+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    ref,txt=l.rstrip('\n').split('\t',1)
    m=re.match(r'(\S+) (\d+):(\d+)',ref); b,c,v=m.group(1),int(m.group(2)),int(m.group(3))
    w=[fold(x) for x in txt.split() if fold(x)]
    V[b].setdefault(c,[]).append((v,w)); allv.append((b,c,v,w))
t=open(ROOT+'sources/pl/tei/11552.xml',encoding='utf-8').read()
body=t[t.index('<body'):]
# col tracking
pos=[(m.start(),m.group(1)) for m in re.finditer(r'<pb n="(\d+[A-D]?)"/>',body)]
def colat(p):
    c=None
    for s,n in pos:
        if s<=p: c=n
        else: break
    return c
def lcs_run(q,w):
    # longest common contiguous run of folded words
    best=0
    for i in range(len(q)):
        for j in range(len(w)):
            k=0
            while i+k<len(q) and j+k<len(w) and q[i+k]==w[j+k]: k+=1
            best=max(best,k)
    return best
rows=[]; last=None
for m in re.finditer(r'<note>(.*?)</note>',body,re.S):
    note=re.sub(r'\s+',' ',html.unescape(m.group(1))).strip()
    pre=body[:m.start()]
    # quote: nearest <hi> text ending within last 200 chars
    tail=pre[-1500:]
    hs=[x for x in re.finditer(r'<hi>(.*?)(?:</hi>|$)',tail,re.S)]
    quote=''
    if hs:
        # last <hi> start; its text up to note
        seg=tail[hs[-1].start():]
        quote=html.unescape(re.sub(r'<[^>]+>',' ',seg))
    q=[fold(x) for x in quote.split() if fold(x)]
    col=colat(m.start())
    inner=note.strip('() ').rstrip('.')
    low=inner.lower()
    if low.startswith('ibid') or low.startswith('cap'):
        rows.append((col,note,'continuation','',len(q),'','')); continue
    parts=[p.strip() for p in inner.split(';')]
    first=parts[0]
    mm=re.match(r'((?:[IV]+ )?[A-Za-z]+)\.?\s*(.*)',first)
    bk=mm.group(1).replace(' ','').lower().replace('iv','4').replace('iii','3').replace('ii','2')
    if bk.startswith('i') and bk[1:] in ('cor','tim','joan','petr','reg','thes'): bk='1'+bk[1:]
    bk=bk.rstrip('.')
    code=BK.get(bk)
    ch=None
    mc=re.search(r'\b([IVXLC]+|\d+)\b',mm.group(2)) if mm else None
    if mc:
        ch=rom(mc.group(1)) if re.fullmatch(r'[IVXLC]+',mc.group(1)) else int(mc.group(1))
    status=''; found=''
    if not code or ch is None:
        status='unparsed'
    elif len(q)<3:
        status='no-quote'
    else:
        words=[w for v,ws in V[code].get(ch,[]) for w in ws]
        k=lcs_run(q,words)
        need=min(len(q),4)
        if k>=need: status='ok(run %d/%d)'%(k,len(q))
        else:
            # search whole book then whole Vulgate
            best=(0,None)
            for c2,vs in V[code].items():
                kk=lcs_run(q,[w for v,ws in vs for w in ws])
                if kk>best[0]: best=(kk,f'{code} {c2}')
            if best[0]<need:
                for b2,c2,v2,w2 in allv:
                    kk=lcs_run(q,w2)
                    if kk>best[0]: best=(kk,f'{b2} {c2}:{v2}')
            status='NOT-IN-CHAPTER(run %d/%d); best elsewhere: %s (%d)'%(k,len(q),best[1],best[0])
    rows.append((col,note,status,' '.join(quote.split()[:10]),len(q),code or '',ch or ''))
with open('CENSUS-SCRIPTURE.tsv','w') as o:
    o.write('col\tnote\tstatus\tquote_first10\tquote_words\tvulg_book\tchapter\n')
    for r in rows: o.write('\t'.join(map(str,r))+'\n')
c=collections.Counter(re.sub(r'\(.*','',r[2]) for r in rows); print(c)
for r in rows:
    if r[2].startswith('NOT'): print(r[0],r[1],r[2][:90],'|',r[3])
