#!/usr/bin/env python3
# Census for C1 = 11527 Richard, Benjamin major. Writes CENSUS-AUTO.md, CENSUS-NOTES.tsv, CENSUS-TERMS.tsv, CENSUS-SHARED.tsv, CENSUS-FORMULAS.tsv
import re,glob,json,collections,os,unicodedata,difflib
R='/Users/wilsonpruitt/patrologia/';OUT=R+'translate/victorine-c1/'
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('æ','e').replace('œ','e').replace('ae','e').replace('oe','e').replace('j','i').replace('v','u')
m=json.load(open(R+'src/latin/11527/manifest.json'))
BK={'LIBER PRIMUS':'I','LIBER SECUNDUS':'II','LIBER TERTIUS':'III','LIBER QUARTUS':'IV','LIBER QUINTUS':'V','NONNULLAE':'N'}
# ---- token stream and note stream
toks=[];raw={}
for c in m['chunks']:
    n=c['chunk']; t=open(R+f'src/latin/11527/{n:04d}.md',encoding='utf-8').read().split('\n---\n',1)[1]
    raw[n]=t
col=None;book='T';toks=[];notes=[]
chunkfirst={c['chunk']:c['colFirst'] for c in m['chunks']}
for n in range(len(m['chunks'])):
    t=raw[n]; col=col if n else chunkfirst[0]
    pos=0
    for mm in re.finditer(r'^## (LIBER \w+|NONNULLAE)[^\n]*$|\[(\d{4}[A-D])\]|\[n:\s*([^\]]*)\]|([A-Za-zÀ-ÿœŒæÆ]+)',t,re.M):
        if mm.group(1): book=BK[mm.group(1)]
        elif mm.group(2): col=mm.group(2)
        elif mm.group(3) is not None:
            notes.append(dict(chunk=n,col=col,book=book,loc=mm.group(3).strip(),pos=mm.start(),end=mm.end(),text=t))
        else: toks.append((mm.group(4),fold(mm.group(4)),col,n,book))
N=len(toks); print(N,'tokens',len(notes),'notes')
# ---- vulgate
V=collections.defaultdict(dict)
for line in open(R+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    a,_,b=line.rstrip('\n').partition('\t'); bk,_,cv=a.rpartition(' ')
    if ':' not in cv: continue
    ch,v=cv.split(':'); V[(bk,int(ch))][int(v)]=b
def ftoks(s): return [x for x in (fold(w) for w in re.findall(r"[A-Za-zÀ-ÿœæŒÆ]+",s)) if x]
VT={k:{v:ftoks(s) for v,s in d.items()} for k,d in V.items()}
def rom(s):
    s=s.upper(); v={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}; t=0
    for i,c in enumerate(s):
        x=v[c]; t+= -x if i+1<len(s) and v[s[i+1]]>x else x
    return t
BOOKMAP={'Psal':'Ps','Cant':'Ct','Exod':'Ex','Gen':'Gn','Ezech':'Ez','Act':'Act','Sap':'Sap','Joan':'Jo','Jac':'Jac','Isa':'Is','Isai':'Is','Reg':'Rg','Cor':'Cor','Philipp':'Phlp','Matth':'Mt','Luc':'Lc','Levit':'Lv','Job':'Job','Jer':'Jr','Habac':'Hab','Galat':'Gal','Ephes':'Eph','Eccli':'Sir','Eccle':'Ecl','Thren':'Lam','Baruch':'Bar','Apoc':'Apc','Deut':'Dt','Coloss':'Col','Rom':'Rom','Tim':'Tim','Petr':'Ptr','Philipo':'Phlp'}
def parse_loc(loc):
    """return list of (bookcode,chap) ; None for ibid"""
    s=loc.strip('() ').rstrip('.')
    out=[]
    for part in s.split(';'):
        part=part.strip().rstrip('.')
        if re.match(r'(?i)ibid',part): out.append(None); continue
        mm=re.match(r'^(?:(I{1,3}|IV)\s+)?([A-Za-z]+)\.?\s+([IVXLCDM]+)',part)
        if not mm: out.append('?'+part); continue
        pre,b,ch=mm.groups(); code=BOOKMAP.get(b,b)
        if pre: code=str(rom(pre))+code
        if b=='Reg': code=str(rom(pre))+'Rg'
        out.append((code,rom(ch)))
    return out
def quote_for(nt):
    t=nt['text']; before=t[max(0,nt['pos']-700):nt['pos']]
    before=re.sub(r'\[[^\]]*\]','',before)
    if before.count('*')%2==1: q=before[before.rfind('*')+1:]
    else:
        segs=re.split(r'(?<=[.;:?!])\s',before.replace('*',''))
        q=segs[-1]
        k=2
        while len(q.split())<8 and len(segs)>=k: q=segs[-k]+' '+q; k+=1
    return ftoks(q)[-30:]
def after_for(nt):
    t=nt['text']; a=re.sub(r'\[[^\]]*\]','',t[nt['end']:nt['end']+400]).replace('*','')
    seg=re.split(r'(?<=[.;:?!])\s',a)[0]
    return ftoks(seg)[:30]
def best(q,toklists):
    bestr=(0,None)
    if not q: return bestr
    for key,tl in toklists:
        sm=difflib.SequenceMatcher(None,q,tl,autojunk=False)
        r=sm.find_longest_match(0,len(q),0,len(tl)).size
        if r>bestr[0]: bestr=(r,key)
    return bestr
allv=None
rows=[];prev=None
for nt in notes:
    q=quote_for(nt); locs=parse_loc(nt['loc'])
    res=[]
    for L in locs:
        if L is None: L=prev
        if L is None or isinstance(L,str): res.append(('unparsed',0,None)); continue
        prev=L
        bk,ch=L
        cands=[(bk,ch)]
        if bk=='Ecl' and ch>12: cands=[('Sir',ch)]
        if bk=='Sir': cands=[('Sir',ch)]
        vs=[]
        for c in cands:
            d=VT.get(c,{})
            ks=sorted(d)
            for i,v in enumerate(ks):
                vs.append(((c,v),d[v]))
                if i+1<len(ks): vs.append(((c,v,'+'),d[v]+d[ks[i+1]]))
        r,key=best(q,vs)
        r2,key2=best(after_for(nt),vs) if r<3 else (0,None)
        if r2>r: r,key=r2,key2; side='after'
        else: side='before'
        res.append((cands[0],r,key,side))
    nt['q']=q; nt['res']=res
    # whole-Vulgate search if weak
    weak=all((x[1]<3) for x in res if x[0]!='unparsed') if res else True
    if weak and len(q)>=3:
        if allv is None:
            allv=[((k,v),tl) for k,d in VT.items() for v,tl in d.items()]
        qs=set(q)
        cand=[(k,tl) for k,tl in allv if len(qs&set(tl))>=3]
        nt['far']=best(q,cand)
    else: nt['far']=(0,None)
def verdict(nt):
    out=[]
    for x in nt['res']:
        if x[0]=='unparsed': out.append('UNPARSED'); continue
        bk,ch=x[0]; r=x[1]; k=x[2]
        if r>=4 or (r>=3 and len(nt['q'])<=6): out.append(f'ok {bk} {ch}:{k[1] if k else "?"} run{r}')
        elif r==3: out.append(f'weak {bk} {ch}:{k[1] if k else "?"} run3')
        else:
            f=nt['far']
            if f[0]>=5: out.append(f'NO-MATCH in {bk} {ch}; best elsewhere {f[1][0][0]} {f[1][0][1]}:{f[1][0][2] if len(f[1][0])>2 else ""} run{f[0]}'.replace(':'+'','' ))
            else: out.append(f'no-match (paraphrase or short) {bk} {ch}')
    return ' | '.join(out)
with open(OUT+'CENSUS-NOTES.tsv','w',encoding='utf-8') as f:
    f.write('n\tchunk\tcol\tbook\tlocator\tclass\tverdict\tquote_tail\n')
    for i,nt in enumerate(notes,1):
        f.write(f"{i}\t{nt['chunk']:04d}\t{nt['col']}\t{nt['book']}\t{nt['loc']}\tinline Scripture locator\t{verdict(nt)}\t{' '.join(nt['q'][-8:])}\n")
vc=collections.Counter(re.split(r'[ :(]',verdict(nt))[0] for nt in notes)
print(vc)
# ---- Exodus 25
ex=[nt for nt in notes if re.search(r'Exod\.?\s+XXV\b',nt['loc'])]
# ---- term table
def rx(p): return re.compile('^(?:'+p+')$')
T=[
('cogitatio',r'cogitation\w+'),('cogitare',r'cogit(o|as|at|amus|atis|ant|are|ando|andum|ans|antes|et|ent|ari|etur|abit)'),
('meditatio',r'meditation\w+'),('meditari',r'medit(or|atur|ari|ando|antur|amur|andum|atus|antes|ans)'),
('contemplatio',r'contemplation\w+'),('contemplari',r'contempl(or|atur|ari|ando|antur|amur|andum|atus|antes|ans|ante|antis|antibus|antium|antem|ator|atores)'),
('speculatio',r'speculation\w+'),('speculari',r'specul(or|atur|ari|ando|antur|amur|andum|atus|antes|ans|amus|ante)'),
('consideratio',r'consideration\w+'),('considerare',r'consider(o|as|at|amus|atis|ant|are|ando|andum|ans|antes|ante|ari|atur|antur|abit|et)'),
('admiratio',r'admiration\w+'),('admirari',r'admir(or|atur|ari|ando|antur|amur|andum|atus|antes|ans|amur|abilis|abilia|abile|abiles|ante)'),
('imaginatio',r'imaginati\w+'),('imaginari',r'imagin(or|atur|ari|ando|antur|amur|andum|atus|antes|ans|aria|arius|arium|ariis|abilis|abilia|abile|abiles|abilium|abilibus)'),
('ratio',r'ratio|rationis|rationi|rationem|ratione|rationes|rationum|rationibus'),('rationalis',r'rational\w+'),('ratiocinatio',r'ratiocin\w+'),
('intelligentia',r'intelligenti\w+'),('intelligere',r'intellig(o|is|it|imus|itis|unt|ere|endo|endum|ens|entes|itur|untur|at|ant|am|amus|as|i|ibilis|ibilia|ibile|ibilium|ibilibus)'),
('intellectus',r'intellect(us|um|ui|u|ibus|uum|uales|ualis|uale|ualia)'),('intellectibilia',r'intellectibil\w+'),
('sensus',r'sensus|sensui|sensum|sensu|sensibus|sensuum'),('sensibilia',r'sensibil\w+'),('intelligibilia',r'intelligibil\w+'),
('dilatatio',r'dilatati\w+'),('sublevatio',r'sublevati\w+'),('alienatio',r'alienati\w+'),
('excessus',r'excess(us|um|ui|u|ibus|uum)'),('excedere',r'exced(o|is|it|imus|itis|unt|ere|endo|endi|ens|entes|ente|entem|at|ant|eret|erent)'),('extasis',r'ecstas\w+|extas\w+|exstas\w+'),
('mentis excessus (phrase)',None),
('volatus',r'volatu\w*'),('volatum',r'volat(um|us)'),('volare',r'vol(o|as|at|amus|atis|ant|are|ando|ans|antes|abit|avit|aret)'),('liber volatus',None),('penna',r'penn(a|ae|am|arum|is|as)'),('ala',r'al(a|ae|am|arum|is|as)'),
('industria',r'industri\w+'),('gratia',r'gratia|gratiae|gratiam|gratias|gratiarum|gratiis'),
('arca',r'arc(a|ae|am|arum|is|as)'),('deauratio',r'deaurati\w+'),('deaurare',r'deaur\w+'),('corona',r'coron(a|ae|am|arum|is|as)'),('propitiatorium',r'propitiatori\w+'),('cherubim',r'cherub\w*|cherubin\w*'),
]
hitsall={}
for name,p in T:
    if p is None: continue
    r=rx(p)
    hitsall[name]=[t for t in toks if r.match(t[1]) or r.match(t[0].lower().replace('æ','ae').replace('œ','oe'))]
def phrase(name,pat):
    hs=[]
    for i in range(N-3):
        seq=' '.join(toks[i+k][1] for k in range(0,4))
        if re.match(pat,seq): hs.append(toks[i])
    hitsall[name]=hs
phrase('mentis excessus (phrase)',r'(mentis (excessu\w*))|(excessu\w* mentis)')
phrase('liber volatus',r'liber\w* uolat\w*|uolat\w* liber\w*')
# 6 formulas: search the folded text of the whole work
ft=' '.join(t[1] for t in toks); starts=[];pos=0
for t in toks: starts.append(pos); pos+=len(t[1])+1
import bisect
FORM=[('F1 in imaginatione secundum imaginationem',r'imaginatione (et )?(\w+ ){0,3}?secundum imaginationem'),
('F2 in imaginatione secundum rationem',r'imaginatione (et )?(\w+ ){0,3}?secundum rationem'),
('F3 in ratione secundum imaginationem',r'in ratione (et )?(\w+ ){0,3}?secundum imaginationem'),
('F4 in ratione secundum rationem',r'in ratione (et )?(\w+ ){0,3}?secundum rationem'),
('F5 supra rationem, non praeter rationem (sed non / non tamen / nec tamen)',r'supra( rationem)? (sed non|non tamen|nec tamen|nec|sed) (est )?preter rationem'),
('F6 supra rationem et praeter rationem (also sed etiam)',r'supra rationem (et|sed etiam) preter rationem')]
forms=[]
for name,p in FORM:
    for mm in re.finditer(p,ft):
        i=bisect.bisect_right(starts,mm.start())-1
        forms.append((name,toks[i][2],toks[i][3],mm.group(0)))
with open(OUT+'CENSUS-FORMULAS.tsv','w',encoding='utf-8') as f:
    f.write('formula\tcol\tchunk\tmatched_folded_words\n')
    for r in sorted(forms,key=lambda r:(r[0],r[1])): f.write(f'{r[0]}\t{r[1]}\t{r[2]:04d}\t{r[3]}\n')
with open(OUT+'CENSUS-TERMS.tsv','w',encoding='utf-8') as f:
    f.write('term\tcol\tn\n')
    for name,hs in hitsall.items():
        for k,v in sorted(collections.Counter(h[2] for h in hs).items()): f.write(f'{name}\t{k}\t{v}\n')
bks=['T','I','II','III','IV','V','N']
def collist(hits,lim=16):
    cc=collections.Counter(h[2][:4] for h in hits)
    if len(cc)<=lim: return ', '.join(f'{k}'+(f'x{v}' if v>1 else '') for k,v in sorted(cc.items()))
    top=cc.most_common(8); return f'{len(cc)} columns, densest '+', '.join(f'{k}x{v}' for k,v in sorted(top))+' (full list in CENSUS-TERMS.tsv)'
L=[];P=L.append
P('## Term table (regex counts over `src/latin/11527/*.md`; case-folded; no lemmatiser; markers and notes stripped)\n')
P(f'Alphabetic words counted: {N:,}. T = title block, I-V = Books I-V, N = Nonnullae allegoriae. A hit is an occurrence of a form, not proof of a sense. Columns are printed column numbers with band letters dropped; the per-column and per-band counts for every term are in `CENSUS-TERMS.tsv`.\n')
P('| term | total | T | I | II | III | IV | V | N | first col | where |\n|---|---|---|---|---|---|---|---|---|---|---|')
for name,hs in hitsall.items():
    pb=collections.Counter(h[4] for h in hs)
    P(f"| {name} | {len(hs)} | "+' | '.join(str(pb.get(b,0)) for b in bks)+f" | {hs[0][2] if hs else '-'} | {collist(hs)} |")
P('\n### The six contemplation formulas (every place; `CENSUS-FORMULAS.tsv`)\n')
fc=collections.defaultdict(list)
for r in forms: fc[r[0]].append(r[1])
for name,_ in FORM: P(f"- **{name}**: {len(fc[name])}: "+', '.join(sorted(fc[name])))
# ---- negatives
NEG={'non':rx('non'),'nec/neque':rx('nec|neque'),'nisi':rx('nisi'),'nihil/nullus/nemo...':rx(r'nihil|nil|nunquam|numquam|nullus|nulla|nullum|nulli|nullius|nullo|nullam|nullos|nullas|nullis|nullorum|nullarum|nemo|neminem|nemini|neutiquam|haud|nusquam|nequaquam|neuter|neutri|neutrum|neutrius')}
P('\n## Negatives per chunk (non, nec/neque, nisi, nihil/nullus/nemo/nusquam...)\n')
P('| chunk | cols | words | non | nec/neque | nisi | nihil/nullus.. | all | per 1000 |\n|---|---|---|---|---|---|---|---|---|')
bych=collections.defaultdict(list)
for t in toks: bych[t[3]].append(t)
tot=collections.Counter()
for c in m['chunks']:
    n=c['chunk'];ts=bych[n]; cc={k:sum(1 for t in ts if r.match(t[1])) for k,r in NEG.items()}; a=sum(cc.values()); tot.update(cc)
    P(f"| {n:04d} | {c['colFirst']}-{c['colLast']} | {len(ts)} | {cc['non']} | {cc['nec/neque']} | {cc['nisi']} | {cc['nihil/nullus/nemo...']} | {a} | {1000*a/max(1,len(ts)):.1f} |")
P(f"| all | | {N} | {tot['non']} | {tot['nec/neque']} | {tot['nisi']} | {tot['nihil/nullus/nemo...']} | {sum(tot.values())} | {1000*sum(tot.values())/N:.1f} |")
# ---- notes summary
P('\n## Notes and Scripture collation\n')
P(f"{len(notes)} `<note>` tags (213 by the chunker's count, 215 by a raw line grep: the 2 extra are tags wrapped over a line end). ALL are inline Scripture locators of the form `(Psal. CXXXI)`, 10 are `(ibid.)`; no foot note, marginal note or *al.* in the TEI. Full table: `CENSUS-NOTES.tsv`. Collation is mechanical: the words before the locator (the italic span if there is one) are compared with every verse and every verse pair of the CITED chapter in `sources/vulgate/clementine-flat.txt` (folded u/v, i/j, ae/e); run = longest common run of words. Locators give book and chapter only (no verse numbers), so that is all that can be checked.\n")
P('Verdict counts: '+', '.join(f'{k} {v}' for k,v in vc.most_common())+'\n')
P('### Locators whose quotation does NOT match the cited chapter (candidates for wrong locator, or a paraphrase)\n')
P('| # | chunk | col | locator | verdict | words before the locator |\n|---|---|---|---|---|---|')
for i,nt in enumerate(notes,1):
    v=verdict(nt)
    if v.startswith('NO-MATCH') or v.startswith('no-match') or 'UNPARSED' in v: P(f"| {i} | {nt['chunk']:04d} | {nt['col']} | {nt['loc']} | {v} | {' '.join(nt['q'][-9:])} |")
P('\n### Exodus 25 wherever quoted (locator `Exod. XXV`) with the Vulgate wording alongside\n')
for nt in ex:
    P(f"- chunk {nt['chunk']:04d} col {nt['col']} `{nt['loc']}`: ...{' '.join(nt['q'][-14:])}  -> {verdict(nt)}")
open(OUT+'CENSUS-AUTO.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# ---- shared runs
sel=[os.path.basename(f)[:-4] for f in sorted(glob.glob(R+'sources/pl/tei/*.xml')) if (11052<=int(os.path.basename(f)[:-4])<=11093 or 11526<=int(os.path.basename(f)[:-4])<=11556)]
def tei_words(i,patched=False):
    t=open(R+f'sources/pl/tei/{i}.xml',encoding='utf-8').read()
    if patched:
        for p in json.load(open(R+f'data/tei-patches/{i}.json'))['patches']: t=t.replace(p['find'],p['replace'],1)
    t=t[t.index('<body'):]; t=re.sub(r'<note>.*?</note>','',t,flags=re.S)
    col=None; out=[]
    for mm in re.finditer(r'<pb n="([^"]*)"/>|([A-Za-zÀ-ÿœæ]+)(?![^<]*>)',t):
        if mm.group(1): col=mm.group(1)
        elif mm.group(2): out.append((fold(mm.group(2)),mm.group(2),col))
    return out
me='11527'
texts={i:tei_words(i) for i in sel if i!=me}; texts[me]=tei_words(me,True)
Nn=8; idx=collections.defaultdict(list)
for i,tw in texts.items():
    for p in range(len(tw)-Nn+1): idx[tuple(x[0] for x in tw[p:p+Nn])].append((i,p))
rows=[];tw=texts[me];byj=collections.defaultdict(list)
for p in range(len(tw)-Nn+1):
    g=tuple(x[0] for x in tw[p:p+Nn])
    for (j,q) in idx[g]:
        if j!=me: byj[j].append((p,q))
for j,hs in byj.items():
    hs=sorted(set(hs));S=set(hs);used=set()
    for p,q in hs:
        if (p,q) in used or (p-1,q-1) in S: continue
        e=0
        while (p+e+1,q+e+1) in S: used.add((p+e+1,q+e+1)); e+=1
        RL=e+Nn; rows.append((tw[p][2],j,texts[j][q][2],RL,' '.join(x[1] for x in tw[p:p+min(RL,16)])))
rows.sort(key=lambda r:(r[1],-r[3]))
with open(OUT+'CENSUS-SHARED.tsv','w',encoding='utf-8') as f:
    f.write('work\tidno\tcol_here\tother_idno\tcol_there\trun_words\tother_live_in_english\tfirst_words\n')
    for r in rows: f.write(f'C1\t11527\t{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t'+('yes' if os.path.isdir(R+'src/english/'+r[1]) else 'no')+'\t'+r[4]+'\n')
print(len(rows),'runs',sum(r[3] for r in rows),'words')
pair=collections.defaultdict(list)
for r in rows: pair[r[1]].append(r)
for j,rs in sorted(pair.items(),key=lambda a:-sum(r[3] for r in a[1]))[:20]:
    r=max(rs,key=lambda r:r[3]); print(j,len(rs),sum(x[3] for x in rs),r[3],r[0],r[2],r[4][:80])
