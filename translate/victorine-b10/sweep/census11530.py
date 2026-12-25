#!/usr/bin/env python3
# Census for B19 = 11530 Richard, De Trinitate. Run from anywhere. Writes CENSUS-AUTO.md (merged into CENSUS.md by hand) and CENSUS-SHARED.tsv
import re,glob,json,collections,os,unicodedata
R='/Users/wilsonpruitt/patrologia/';OUT=R+'translate/victorine-b10/'
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('æ','e').replace('œ','e').replace('ae','e').replace('oe','e').replace('j','i').replace('v','u')
m=json.load(open(R+'src/latin/11530/manifest.json'))
BK={'LIBER PRIMUS':'I','LIBER SECUNDUS':'II','LIBER TERTIUS':'III','LIBER QUARTUS':'IV','LIBER QUINTUS':'V','LIBER SEXTUS':'VI'}
toks=[] # (raw, folded, col, chunk, book)
for c in m['chunks']:
    n=c['chunk']; t=open(R+f'src/latin/11530/{n:04d}.md',encoding='utf-8').read().split('\n---\n',1)[1]
    col=c['colFirst']; book='Pro' if n==0 else cur_book
    t=re.sub(r'\[(?:n|cn|nt)\s*:[^\]]*\]','',t)
    for mm in re.finditer(r'^## (LIBER \w+)\.?\s*$|\[(\d{4}[A-D])\]|([A-Za-zÀ-ÿœŒæÆ]+)',t,re.M):
        if mm.group(1): book=BK[mm.group(1)]
        elif mm.group(2): col=mm.group(2)
        else: toks.append((mm.group(3),fold(mm.group(3)),col,n,book))
    cur_book=book
N=len(toks); print(N,'tokens')
def rx(p): return re.compile('^(?:'+p+')$')
T=[('persona',rx(r'person(a|e|am|arum|is|as)')),
('personalis/-iter/-itas',rx(r'personal(is|e|es|ia|ium|iter|itas|itatis|itate|ibus)')),
('substantia',rx(r'substanti(a|e|am|arum|is|as)')),
('substantialis/-iter',rx(r'substantial(is|e|es|ia|iter|itas|itatis)')),
('supersubstantialis',rx(r'supersubstantial\w*')),
('essentia',rx(r'essenti(a|e|am|arum|is|as)')),
('essentialis/-iter',rx(r'essential(is|e|es|ia|iter)')),
('existentia',rx(r'existenti(a|e|am|arum|is|as)')),
('existens/existere (verb forms)',rx(r'existen(s|tem|tes|tibus)|exister(e|it|unt|et|ent|at|ant)|exist(o|is|imus)')),
('subsistentia',rx(r'subsistenti(a|e|am|arum|is|as)')),
('subsistere (verb forms)',rx(r'subsist(it|unt|ere|at|ant|ens|entes|entem)')),
('proprietas',rx(r'proprietas|proprietatis|proprietati|proprietatem|proprietate|proprietates|proprietatum|proprietatibus')),
('incommunicabilis',rx(r'incommunicabil(is|e|ia|em|es|ibus|iter|ium|i)')),
('communicabilis (positive)',rx(r'communicabil(is|e|ia|em|es|ibus|iter|ium|i)')),
('processio',rx(r'process(io|ionis|ioni|ionem|ione|iones|ionum|ionibus)')),
('procedere (verb forms)',rx(r'proced(o|it|unt|ere|at|ant|ens|entem|entes|entis|ente|entibus|entium|et|ent|eret|erent|itur|untur|endi)')),
('amor (forms)',rx(r'amor|amoris|amori|amorem|amore|amores|amorum|amoribus')),
('diligere/dilectio (forms)',rx(r'dilectio|dilectionis|dilectioni|dilectionem|dilectione|dilectiones|dilection\w+|dilig\w+|dilect\w+')),
('charitas (forms)',rx(r'charitas|charitatis|charitati|charitatem|charitate|charitates|charitatum|caritas|caritatis|caritatem|caritate')),
('condilectus/condilectio',rx(r'condilect\w+')),
('consocialis/-ius',rx(r'consocia\w+|concordialis|concordial\w+')),
('gratuitus (forms)',rx(r'gratuit\w+')),
('debitus (forms, adj./noun)',rx(r'debit(us|a|um|i|ae|o|os|as|am|orum|arum|is|e)')),
('summus (adj.)',rx(r'summ(us|a|um|i|e|o|os|as|am|orum|arum|is)')),
('summe (adv.)',rx(r'summe')),
('plenitudo',rx(r'plenitud(o|inis|ini|inem|ine)')),
('bonitas',rx(r'bonitas|bonitatis|bonitati|bonitatem|bonitate')),
('felicitas',rx(r'felicitas|felicitatis|felicitati|felicitatem|felicitate|felix|felicis|felicem|felicia')),
('gloria',rx(r'glori(a|e|am|arum|is|as)')),
('gloriosus/glorificare',rx(r'glorios\w+|glorific\w+')),
('necessarius (forms)',rx(r'necessari(us|a|um|i|e|o|os|as|am|orum|arum|is)|necesse')),
]
bks=['Pro','I','II','III','IV','V','VI']
def collist(hits,lim=14):
    cc=collections.Counter(h[2][:4] for h in hits)
    if len(cc)<=lim: return ', '.join(f'{k}' + (f'x{v}' if v>1 else '') for k,v in sorted(cc.items()))
    top=cc.most_common(8); return 'top columns: '+', '.join(f'{k}x{v}' for k,v in sorted(top))
L=[];P=L.append
P('## 2. Term table (mechanical regex counts over `src/latin/11530/*.md`, case-folded, no lemmatiser, markers stripped)\n')
P(f'Alphabetic words: {N:,} (chunk files; the TEI body is 41,610 words by the chunker count). A form hit is an occurrence, not proof of a sense; verb forms are listed apart from the nouns. Columns are printed column numbers (band letters dropped) unless stated. Script `translate/victorine-b10/sweep/census11530.py`.\n')
P('| term | total | Pro | I | II | III | IV | V | VI | first col | where (columns, or the 8 densest) |\n|---|---|---|---|---|---|---|---|---|---|---|')
hitsall={}
for name,r in T:
    hs=[t for t in toks if r.match(t[1]) or r.match(t[0].lower().replace('æ','ae').replace('œ','oe'))]
    hitsall[name]=hs
    pb=collections.Counter(h[4] for h in hs)
    first=hs[0][2] if hs else '-'
    P(f"| {name} | {len(hs)} | "+' | '.join(str(pb.get(b,0)) for b in bks)+f" | {first} | {collist(hs)} |")
# bigrams
P('\n### 2b. Phrases\n')
def bigram(a,b,gap=2):
    out=[]
    for i,t in enumerate(toks):
        if a.match(t[1]):
            for j in range(max(0,i-gap),min(N,i+gap+1)):
                if j!=i and b.match(toks[j][1]): out.append(t); break
    return out
AMR=rx(r'amor|amoris|amori|amorem|amore'); GR=rx(r'gratuit\w+'); DB=rx(r'debit(us|a|um|i|ae|o|os|as|am|orum|arum|is|e)')
RT=rx(r'ration(is|em|e|es)|ratio'); NC=rx(r'necessari\w*')
SM=rx(r'summ(um|i|o)'); BN=rx(r'bon(um|i|o)')
for name,hs in [('amor ... gratuitus (within 2 words)',bigram(AMR,GR)),('amor ... debitus (within 2 words)',bigram(AMR,DB)),('ratio ... necessaria (within 2 words)',bigram(RT,NC)),('summum bonum (summum/summi/summo + bonum/boni/bono)',bigram(SM,BN,1)),('persona ... incommunicabilis (within 6 words)',bigram(rx(r'person(a|e|am|arum|is|as)'),rx(r'incommunicabil\w+'),6)),('existentia ... incommunicabilis (within 4)',bigram(rx(r'existenti(a|e|am|is)'),rx(r'incommunicabil\w+'),4))]:
    pb=collections.Counter(h[4] for h in hs)
    P(f"- **{name}**: {len(hs)} (by book: "+', '.join(f'{b} {pb.get(b,0)}' for b in bks if pb.get(b,0))+f"); {collist(hs,30)}")
# negatives per chunk
NEG={'non':rx('non'),'nec/neque':rx('nec|neque'),'nisi':rx('nisi'),'nihil/nil/nullus-forms':rx(r'nihil|nil|nunquam|numquam|nullus|nulla|nullum|nulli|nullius|nullo|nullam|nullos|nullas|nullis|nullorum|nullarum|nemo|neminem|nemini|neutiquam|haud|nusquam|nequaquam|neuter|neutri|neutrum|neutrius')}
P('\n## 4. Negatives per chunk (a count of *non*, *nec/neque*, *nisi*, *nihil*, *nullus*-forms, *nemo*, *nusquam* etc.)\n')
P('Why it is here: PL 196 is known to drop or add *non*. All 68 sweep flags of type neg1 were viewed on the plate (FLAGS.tsv); the one place where a missing *non* shows is X01 (906D, all four copies agree, Migne\'s own). The table is for the translator\'s own sense check: a chunk whose negation count is far out of line, or a sentence whose sense inverts, should be checked against the plate.\n')
P('| chunk | words | non | nec/neque | nisi | nihil/nullus/nemo… | all | per 1000 |\n|---|---|---|---|---|---|---|---|')
bychunk=collections.defaultdict(list)
for t in toks: bychunk[t[3]].append(t)
tot=collections.Counter()
for n in range(len(m['chunks'])):
    ts=bychunk[n]; c={k:sum(1 for t in ts if r.match(t[1])) for k,r in NEG.items()}
    a=sum(c.values()); tot.update(c)
    P(f"| {n:04d} | {len(ts)} | {c['non']} | {c['nec/neque']} | {c['nisi']} | {c['nihil/nullus-forms'] if 'nihil/nullus-forms' in c else c['nihil/nil/nullus-forms']} | {a} | {1000*a/len(ts):.1f} |")
P(f"| all | {N} | {tot['non']} | {tot['nec/neque']} | {tot['nisi']} | {tot['nihil/nil/nullus-forms']} | {sum(tot.values())} | {1000*sum(tot.values())/N:.1f} |")
# love by column
AMf=hitsall['amor (forms)'];DIf=hitsall['diligere/dilectio (forms)'];CHf=hitsall['charitas (forms)'];CDf=hitsall['condilectus/condilectio']
cols=collections.defaultdict(lambda:[0,0,0,0])
for k,hs in enumerate([AMf,DIf,CHf,CDf]):
    for h in hs: cols[int(h[2][:4])][k]+=1
P('\n## 5. Love words by column (am = amor forms, dil = diligere/dilectio/dilectus forms, ch = charitas forms, cd = condilect-)\n')
P('Only columns with at least one hit. `0961 am 6 dil 4 ch 1` means column 961 in all four bands. The doctrine of *amor gratuitus / debitus* is in cols 961-966 (Book V Caput XVI-XXIV).\n')
P('```')
for c in sorted(cols):
    a=cols[c]; P(f"{c:04d}  am {a[0]:>2}  dil {a[1]:>2}  ch {a[2]:>2}  cd {a[3]:>2}")
P('```')
open(OUT+'CENSUS-AUTO.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# shared runs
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
me='11530'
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
    for r in rows: f.write(f'B19\t11530\t{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t'+('yes' if os.path.isdir(R+'src/english/'+r[1]) else 'no')+'\t'+r[4]+'\n')
print(len(rows),'runs',sum(r[3] for r in rows),'words')
pair=collections.defaultdict(list)
for r in rows: pair[r[1]].append(r)
for j,rs in sorted(pair.items(),key=lambda a:-max(r[3] for r in a[1]))[:20]:
    r=max(rs,key=lambda r:r[3]); print(j,len(rs),r[3],r[0],r[2],r[4][:80])
