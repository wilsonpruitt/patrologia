#!/usr/bin/env python3
# Lemma census for 11054 (B14). Reads the TEI as downloaded (no patches). Run from anywhere.
#   python3 translate/victorine-b5/sweep/lemmata.py
import re,html,collections,unicodedata,json
R='/Users/wilsonpruitt/patrologia/'
OUT=R+'translate/victorine-b5/'
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('ae','e').replace('oe','e').replace('j','i').replace('v','u').replace('œ','e').replace('æ','e')
    return re.sub(r'[^a-z]','',s)
V=collections.defaultdict(dict)
for l in open(R+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    r,tx=l.rstrip('\n').split('\t',1); b,cv=r.rsplit(' ',1); ch,v=cv.split(':'); V[b][(int(ch),int(v))]=tx
VS={b:{k:set(fold(w) for w in re.findall(r'[^\W\d_]+',t)) for k,t in d.items()} for b,d in V.items()}
t=open(R+'sources/pl/tei/11054.xml',encoding='utf-8').read(); body=t[t.index('<body'):]
# section by head
sec_marks=[(m.start(),m.group(1)) for m in re.finditer(r'<head>(CAP\. [IVX]+(?: et [IVX]+)?|SEQUUNTUR ADNOTATIUNCULAE[^<]*)',body)]
def section(pos):
    s='front'
    for p,n in sec_marks:
        if p<=pos: s=n
    return s
BOOKOF=lambda s:('Gn' if s in('CAP. VII.--',) else None)
def book(pos):
    h=[(m.start()) for m in re.finditer(r'<head>CAP\. VIII\. ',body)][0]
    lv=[m.start() for m in re.finditer(r'<head>SEQUUNTUR ADNOTATIUNCULAE EJUSDEM IN LEVITICUM',body)][0]
    nm=[m.start() for m in re.finditer(r'<head>CAP\. XIV\.',body)][0]
    dt=[m.start() for m in re.finditer(r'<head>CAP\. XV\.',body)][0]
    g=[m.start() for m in re.finditer(r'<head>CAP\. VII\.',body)][0]
    if pos<g: return None
    if pos<h: return 'Gn'
    if pos<lv: return 'Ex'
    if pos<nm: return 'Lv'
    if pos<dt: return 'Nm'
    return 'Dt'
BK={'GEN':'Gn','EXOD':'Ex','LEVIT':'Lv','NUM':'Nm','DEUT':'Dt'}
def rom(s):
    m={'I':1,'V':5,'X':10,'L':50,'C':100}; s=s.upper(); t=0
    for a,b in zip(s,s[1:]+' '):
        t+=-m[a] if b in m and m[b]>m[a] else m[a]
    return t
# walk the body: track column, last locator
events=[]
for m in re.finditer(r'<pb n="([^"]+)"/>|<note>(.*?)</note>|<hi>(.*?)</hi>|</p>|<p>|<head>.*?</head>',body,re.S):
    events.append(m)
col=None; loc=None; rows=[]; para=0; lastend=0
nspan=0
for m in events:
    s=m.group(0)
    if s.startswith('<pb'): col=m.group(1); continue
    if s.startswith('<p>'): para+=1; continue
    if s.startswith('<head'): continue
    if s.startswith('<note'):
        nt=re.sub(r'\s+',' ',m.group(2)).strip()
        mm=re.match(r'\((GEN|EXOD|LEVIT|NUM|DEUT)\.? ([IVXL]+)',nt,re.I)
        if mm: loc=(BK[mm.group(1).upper()],rom(mm.group(2)))
        continue
    if s.startswith('<hi>'):
        pos=m.start(); bk=book(pos)
        if bk is None: continue
        inner=m.group(3)
        inner=re.sub(r'<note>(.*?)</note>','',inner,flags=re.S)
        txt=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',inner))).strip()
        words=[fold(w) for w in re.findall(r'[^\W\d_]+',txt)]; words=[w for w in words if w]
        prev=re.sub(r'\s+',' ',re.sub(r'<[^>]+>|<pb[^>]*/>','',body[max(0,pos-60):pos])).rstrip()
        if re.search(r'</p>\s*<p>\s*$',body[max(0,pos-40):pos]) or re.search(r'<p>\s*(<note>.*?</note>\s*)?$',body[max(0,pos-80):pos],re.S) or not prev.strip(): cls='para-initial'
        elif re.search(r'[.!?:;]$',prev.strip()): cls='after-stop'
        else: cls='mid-sentence'
        best=None;bs=0;bchap=None
        if words:
            cands=[(k,vs) for k,vs in VS[bk].items()]
            for k,vs in cands:
                sc=sum(1 for w in words if w in vs)/len(words)
                if sc>bs or (sc==bs and loc and k[0]==loc[1] and bchap!=loc[1]): bs=sc;best=k;bchap=k[0]
            # also search other books if weak
            if bs<0.6:
                for b2,d in VS.items():
                    if b2==bk: continue
                    for k,vs in d.items():
                        sc=sum(1 for w in words if w in vs)/len(words)
                        if sc>bs+0.15: bs=sc;best=(b2,)+k;bchap=None
        rows.append(dict(i=len(rows)+1,col=col,book=bk,loc=f'{loc[0]} {loc[1]}' if loc else '',cls=cls,n=len(words),txt=txt,best=(f'{bk} {best[0]}:{best[1]}' if best and len(best)==2 else (f'{best[0]} {best[1]}:{best[2]}' if best else '')),score=round(bs,2),chapok=(bchap==loc[1] if loc and bchap else None)))
with open(OUT+'LEMMATA.tsv','w',encoding='utf-8') as f:
    f.write('n\tcol\tbook\tlocator_in_force\tclass\twords\tscore\tbest_verse\tchapter_matches\ttext\n')
    for r in rows: f.write(f"{r['i']}\t{r['col']}\t{r['book']}\t{r['loc']}\t{r['cls']}\t{r['n']}\t{r['score']}\t{r['best']}\t{r['chapok']}\t{r['txt']}\n")
C=collections.Counter((r['book'],r['cls']) for r in rows)
print(len(rows));
for b in ['Gn','Ex','Lv','Nm','Dt']:
    rr=[r for r in rows if r['book']==b]
    print(b,len(rr),{c:sum(1 for r in rr if r['cls']==c) for c in ['para-initial','after-stop','mid-sentence']},'strong(>=.8)',sum(1 for r in rr if r['score']>=.8),'weak(<.5)',sum(1 for r in rr if r['score']<.5))
