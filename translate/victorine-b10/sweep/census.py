#!/usr/bin/env python3
# Census for Victorine tier B (setup 2026-12-24). Mechanical, no lemmatiser. Run from the repo root:
#   python3 translate/victorine-b10/sweep/census.py
import re,json,glob,collections,unicodedata,html,os,sys
R='/Users/wilsonpruitt/patrologia/'
OUT=R+'translate/victorine-b10/'
W=[('B13','11544')]
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('ae','e').replace('oe','e').replace('j','i').replace('v','u')
def chunks(i):
    out=[]
    for f in sorted(glob.glob(R+f'src/latin/{i}/0*.md')):
        raw=open(f,encoding='utf-8').read(); fm=raw.split('---',2)[1]; cc=re.search(r'colContext: "(\w+)"',fm)
        t=(('['+cc.group(1)+'] ') if cc else '')+raw.split('---',2)[2]; out.append((os.path.basename(f)[:4],t))
    return out
def plain_tokens(text,keepcol=True):
    """list of (token, col) with [n:], [cn:], [nt:], other [x: ] markers removed"""
    col=None; toks=[]
    text=re.sub(r'\[(?:n|cn|nt|fn|d|sic|var|b|fig)\s*:[^\]]*\]','',text)
    pos=0
    for m in re.finditer(r'\[(\d{4}[A-D]?)\]|([A-Za-zÀ-ÿœŒæÆ]+)',text):
        if m.group(1): col=m.group(1)
        else: toks.append((m.group(2),col))
    return toks
NEG=re.compile(r'^(non|nec|neque|nisi|nihil|nunquam|numquam|haud|ne|nullus|nulla|nullum|nulli|nullius|nullo|nullam|nullos|nullas|nullis|nulle|nullorum|nullarum)$')
AM=re.compile(r'^(amor|amoris|amori|amorem|amore|amores|amorum|amoribus|amo|amas|amat|amamus|amatis|amant|amare|amari|amarem|amaret|amaretur|amarent|amavi|amavit|amavimus|amaverunt|amaverit|amaveris|amabam|amabat|amabit|amabo|amabimus|amabunt|amem|ames|amet|amemus|ament|amatur|amantur|amatus|amata|amatum|amati|amatae|amatos|amatas|amato|amatam|amatorum|amans|amantem|amantes|amantis|amanti|amantium|amantibus|amantissime|amantissimi|amandus|amanda|amandum|amandi|amando|amator|amatorem|amatores|amatori|amatoris)$')
DI=re.compile(r'^(dilectio|dilectionis|dilectioni|dilectionem|dilectione|dilectiones|dilectionum|dilectionibus|diligo|diligis|diligit|diligimus|diligitis|diligunt|diligere|diligebat|diligebant|diligam|diliges|diliget|diligemus|diligetis|diligent|diligas|diligat|diligamus|diligatis|diligant|diligeret|diligerem|diligeretis|diligerent|diligitur|diliguntur|diligi|diligens|diligentem|diligentes|diligentis|diligenti|diligentium|diligentibus|dilexi|dilexit|dilexisti|diliximus|dilexerunt|dilexerit|dilexeris|diligendus|diligenda|diligendum|diligendi|diligendo|dilectus|dilecta|dilectum|dilecti|dilectae|dilectos|dilectas|dilecto|dilectam|dilectorum|dilectissime|dilectissimi|dilectissimus|dilectissima|dilecte|dilectis)$')
CH=re.compile(r'^(charitas|charitatis|charitati|charitatem|charitate|charitates|charitatum|caritas|caritatis|caritati|caritatem|caritate)$')
def main():
    L=[]
    P=L.append
    P('# CENSUS: Victorine tier B fourth run (B13 Richard, De statu interioris hominis, 11544), setup 2026-12-25\n')
    P("**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b10/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.\n")
    words={}
    for w,i in W:
        t=[]
        for c,tx in chunks(i): t+=plain_tokens(tx)
        words[i]=t
    P('Alphabetic words per work: '+' · '.join(f'{w} {len(words[i]):,}' for w,i in W)+f' (total {sum(len(v) for v in words.values()):,}).\n')
    # (a)
    P('## (a) Negatives per chunk\n')
    P('Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the s262 and 1880 copies differ in the marks they print).\n')
    P('| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |')
    P('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    tot=collections.Counter()
    for w,i in W:
        for c,tx in chunks(i):
            tk=[a.lower() for a,_ in plain_tokens(tx)]
            n=collections.Counter()
            for a in tk:
                if NEG.match(a):
                    k={'numquam':'nunquam'}.get(a,a)
                    if k.startswith('null'): k='nullus'
                    n[k]+=1
            T=sum(n.values()); tot.update(n)
            P(f'| {i}/{c} | {w} | {len(tk)} | '+' | '.join(str(n[k]) for k in ['non','nec','neque','nisi','nihil','nunquam','haud','ne','nullus'])+f' | {T} |')
    P(f'\nThe work: '+', '.join(f'{k} {v}' for k,v in tot.most_common())+f' (total {sum(tot.values())}).\n')
    # (b)
    P('## (b) Love words by column (amor/amare; dilectio/diligere and *dilectus*; charitas)\n')
    P('Rendering decided by the coordinator: *amor, amare* = love, *dilectio* = dilection, *charitas* = charity, *diligere* = cherish. Each row gives the column band as the chunk prints it and the counts A (amor/amare family) / D (dilectio, diligere, dilectus family) / C (charitas). Columns with no love word are omitted. *dilectissime/dilecte* as plain address are in D and flagged in the totals note, because the stint must not render them with the doctrinal word.\n')
    sumtab=[]
    for w,i in W:
        by=collections.OrderedDict(); forms=collections.Counter(); addr=0
        for a,col in words[i]:
            la=a.lower(); k=None
            if AM.match(la): k='A'
            elif DI.match(la): k='D'
            elif CH.match(la): k='C'
            if k:
                by.setdefault(col,collections.Counter())[k]+=1
                forms[(k,la)]+=1
                if la in('dilectissime','dilecte','dilectissimi','dilectissimus','dilectissima','dilectus','dilecti'): addr+=1
        cA=sum(c['A'] for c in by.values()); cD=sum(c['D'] for c in by.values()); cC=sum(c['C'] for c in by.values())
        sumtab.append((w,i,cA,cD,cC))
        P(f'**{w} ({i})** — A {cA}, D {cD}, C {cC}; of D, {addr} are *dilectus/dilectissime* forms (partly address/"beloved").  ')
        P('`'+'  '.join(f"{col}:{c['A']}/{c['D']}/{c['C']}" for col,c in by.items())+'`\n')
    P('Summary: | work | A | D | C |\n|---|---|---|---|---|')
    for w,i,a,d,c in sumtab: P(f'| {w} {i} | {a} | {d} | {c} |')
    P('')
    # (c)
    bk={'psal':'Ps','cant':'Ct','gen':'Gn','exod':'Ex','lev':'Lv','num':'Nm','deut':'Dt','jos':'Jos','judic':'Jdc','ruth':'Rt','prov':'Pr','eccle':'Ecl','eccl':'Ecl','sap':'Sap','eccli':'Sir','isa':'Is','jer':'Jr','thren':'Lam','ezech':'Ez','dan':'Dn','os':'Os','joel':'Joel','amos':'Am','abd':'Abd','jon':'Jon','mich':'Mch','nah':'Nah','habac':'Hab','hab':'Hab','soph':'Soph','agg':'Agg','zach':'Zach','mal':'Mal','matth':'Mt','marc':'Mc','luc':'Lc','joan':'Jo','act':'Act','rom':'Rom','gal':'Gal','eph':'Eph','phil':'Phlp','col':'Col','tit':'Tit','hebr':'Hbr','jac':'Jac','apoc':'Apc','jud':'Jud','job':'Job','tob':'Tob','esth':'Est','esdr':'Esr','neh':'Neh','lam':'Lam','bar':'Bar','philem':'Phlm','petr':'Ptr','reg':'Rg','par':'Par','cor':'Cor','thess':'Thes','tim':'Tim','mach':'Mcc','ephes':'Eph','osee':'Os','levit':'Lv','philip':'Phlp','isai':'Is','coloss':'Col','galat':'Gal','levitici':'Lv','exo':'Ex','numer':'Nm','hebr':'Hbr','2':'Rg','ecclesiast':'Ecl','canti':'Ct','proverb':'Pr','jerem':'Jr','ezech':'Ez','zachar':'Zach','malach':'Mal','ps':'Ps','psalm':'Ps','matt':'Mt','marci':'Mc','lucae':'Lc','johan':'Jo','jacob':'Jac','tess':'Thes','thessal':'Thes','timoth':'Tim','corinth':'Cor','corinthios':'Cor','sapient':'Sap','eccles':'Ecl','sirach':'Sir','genes':'Gn','dt':'Dt','ose':'Os','philipp':'Phlp','esther':'Est'}
    V=collections.defaultdict(dict); order=[]
    for l in open(R+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
        r,tx=l.rstrip('\n').split('\t',1); b,cv=r.rsplit(' ',1); ch,v=cv.split(':'); V[(b,int(ch))][int(v)]=tx
    byb=collections.defaultdict(list)
    for (b,ch),vs in V.items():
        for v,tx in vs.items(): byb[b].append((ch,v,tx))
    def rom(s):
        s=s.upper(); m={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}; t=0
        for a,b in zip(s,s[1:]+' '):
            t+= -m[a] if b in m and m[b]>m[a] else m[a]
        return t
    def parse(loc):
        loc=loc.strip().strip('()').strip()
        m=re.match(r'^((?:I{1,3}|IV)\.?\s+)?([A-Za-z]+)\.?\s*([IVXLC]+|\d+)?\s*(?:[,.]\s*(\d+)(?:\s*[-–]\s*\d+)?)?',loc)
        if not m: return None
        num,name,ch,vv=m.groups()
        key=bk.get(name.lower().rstrip('.'))
        if not key: return None
        n={'I':'1','II':'2','III':'3','IV':'4'}.get((num or '').strip().rstrip('.'),'')
        if key in('Rg','Par','Cor','Thes','Tim','Ptr') or (num and key in ('Jo',)): pass
        if name.lower()=='joan' and num: key='Jo'; n={'I':'1','II':'2','III':'3'}[num.strip().rstrip('.')]; key=n+'Jo'; n=''
        b=(n+key) if n else key
        return b, (rom(ch) if ch and ch.isalpha() else (int(ch) if ch else None)), (int(vv) if vv else None)
    def score(win,verse):
        vs=set(fold(x) for x in re.findall(r'[A-Za-zÀ-ÿœæ]+',verse)); w=[fold(x) for x in win]
        return sum(1 for x in w if x in vs)/max(1,len(w))
    P('## (c) Scripture quotations with Migne\'s locator, collated with the Clementine Vulgate\n')
    P("Method: each `[n: (Book Chap)]` note is taken with the last up to 10 words before it; the best verse of the cited chapter (or the cited verse where Migne gives one) is found by word overlap (folded ae/e, j/i, u/v). `ibid.` takes the previous locator. Score = share of the window's words found in that verse. **A score is a lead, not a verdict**: Migne's Victorines quote from memory and paraphrase, the window may include the introducing words, and the verse the words belong to may be a neighbour. `chapter?` = the best match is in another chapter of the same book (Migne's chapter number may be wrong, or the quotation is from elsewhere); `low` = no verse of the book scores above 0.5. **Read `low` and `weak` as 'a person must look', not as 'wrong': the 10-word window is the words before the note, which very often include Migne's own introducing words (*Sequitur deinde*, *inquit Paulus*) or a quotation that ends earlier, and a paraphrase scores low by construction.** The stint looks at the Vulgate verse for every locator anyway. Psalms are numbered as the Vulgate (as Migne). The reading stint renders the quotation from OUR Latin and records the locator as printed.\n")
    P('| work | col | locator as printed | window before the note | best verse | score | flag |')
    P('|---|---|---|---|---|---|---|')
    prev=None; cnt=collections.Counter(); rows=[]
    for w,i in W:
        for c,tx in chunks(i):
            # build token stream with note markers
            col=None; toks=[]
            for m in re.finditer(r'\[(\d{4}[A-D]?)\]|\[n:\s*([^\]]*)\]|\[(?:cn|nt|fn|d|sic|var|b|fig)\s*:[^\]]*\]|([A-Za-zÀ-ÿœæ]+)',tx):
                if m.group(1): col=m.group(1)
                elif m.group(2) is not None: toks.append(('N',m.group(2),col))
                elif m.group(3): toks.append(('W',m.group(3),col))
            for k,(t,a,cl) in enumerate(toks):
                if t!='N': continue
                loc=a.strip()
                win=[x for tt,x,_ in toks[:k] if tt=='W'][-10:]
                if re.match(r'^\(?\s*[Ii]bid',loc) :
                    pl=prev; shown=loc+(' = '+prev[3] if prev else '')
                else:
                    pl=parse(loc); shown=loc
                    if pl: prev=(pl[0],pl[1],pl[2],loc)
                if not pl or pl[0] not in byb:
                    P(f'| {w} {i} | {cl} | {shown} | {" ".join(win)} | - | - | locator not parsed |'); cnt['unparsed']+=1; rows.append((w,i,cl,shown,'unparsed')); continue
                b,ch,vv=pl[0],pl[1],pl[2]
                vs=[(ch2,v2,t2) for (ch2,v2,t2) in byb[b] if ch is None or ch2==ch]
                nochap=not vs
                if nochap: vs=byb[b]
                best=max(vs,key=lambda x:score(win,x[2]),default=None)
                sc=score(win,best[2]) if best else 0
                flag='ok' if sc>=0.7 else 'weak'
                if nochap: flag='chapter not in book; '+('best anywhere' if sc>=0.7 else 'weak')
                if sc<0.7:
                    ab=max(byb[b],key=lambda x:score(win,x[2])); sa=score(win,ab[2])
                    if sa>=0.7 and (ab[0]!=ch): flag=f'chapter? (best {b} {ab[0]}:{ab[1]} {sa:.2f})'
                    elif sa<0.5 and sc<0.5: flag='low'
                if vv and best and False: pass
                cnt[flag.split()[0]]+=1
                P(f'| {w} {i} | {cl} | {shown} | {" ".join(win)} | {b} {best[0]}:{best[1]} | {sc:.2f} | {flag} |'); rows.append((w,i,cl,shown,flag))
    P('\nTotals: '+', '.join(f'{k} {v}' for k,v in cnt.items())+f' (of {sum(cnt.values())} notes).\n')
    P("**Printed locators that are wrong (the 93 notes: rows scored ok, 0.7 and over, are taken as right on the score; every weak, low and chapter? row and the unparsed one was read against the Vulgate by hand; those not listed here are right, or are loose citations of a verse in the right chapter).** Migne's locator is kept as printed in the text; these are for the reading stint's crux notes and for the index (`index-work.mjs` takes the verbatim locator and OSIS key).\n")
    P('| col | printed | the words are | printed on the s262 plate as |'); P('|---|---|---|---|')
    for r in [('1117B','(Isa. V)','Is 1:5-6 (Omne caput languidum ... neque fota oleo); the first quotation of the verse, in the first chapter','Isa. v.'),('1138D','(Psalm. XI)','Ps 12:4 (Illumina oculos meos)','Psalm. xi'),('1153B','(Matth. X)','Mt 19:12 (Qui potest capere capiat)','Matth. x'),('1153D','(Hebr. XI)','Heb 12:6 (Quem enim diligit Dominus castigat)','Hebr. xi'),('1155D','(Psal. XLVI)','Ps 44:8 (oleo laetitiae); Migne cites the Psalm correctly at 1157D (Psal. XLIV; Hebr. I)','Psal. xlvi'),('1156C','(Matth. VIII)','Mt 7:8 (Omnis enim qui petit accipit)','Matth. viii'),('1157A','(Coloss. I)','Col 3:4 (Cum Christus apparuerit)','Coloss. i'),('1157C','(I Cor. VI)','2 Cor 6:1 (ne in vacuum gratiam Dei recipiatis)','I Cor. vi')]:
        P('| '+' | '.join(r)+' |')
    P('')
    P("Doubtful, not counted as wrong: **1140C (Matth. VII.)** after *quanto magis Pater vester coelestis dabit spiritum bonum petentibus se* (Mt 7:11 has *dabit bona*; the wording is Lc 11:13, which Migne cites rightly at 1156C); **1155D (Joan. VIII)** after *putrescit jugum a facie olei ... servitusque peccati* (the verse for servitus peccati is Jo 8:34; *putrescit jugum a facie olei* is Is 10:27); **1158A (Hebr. I)** after *gloria et honore coronatus, accepit nomen quod est super omne nomen* (Hebr. 2:7, Phil 2:9, 2:10); **1153D (Math. XXV)** is Mt 25:41, right, spelt *Math.* so the script did not parse it. Migne's *Eccle.* is Ecclesiastes, *Ose.* Hosea, *Sap.* Wisdom.\n")
    # (d)
    P('## (d) Passages shared with other Victorine TEI on disk\n')
    P("Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between the TEI of 11544 (as downloaded; the seven setup patches are letter changes and do not touch a run of this kind) and the TEI of 11535, 11530, 11536, 11540, 11541 and 11082. Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use, (ii) one work borrowing from or excerpting another, (iii) a real parallel passage that bears on attribution.\n")
    sel=[(x,) for x in ['11535','11530','11536','11540','11541','11082']]
    nine=set(i for _,i in W)
    def tei_words(i):
        t=open(R+f'sources/pl/tei/{i}.xml',encoding='utf-8').read(); t=t[t.index('<body'):]
        t=re.sub(r'<note>.*?</note>','',t,flags=re.S)
        col=None; out=[]
        for m in re.finditer(r'<pb n="([^"]*)"/>|([A-Za-zÀ-ÿœæ]+)(?![^<]*>)',t):
            if m.group(1): col=m.group(1)
            elif m.group(2): out.append((fold(m.group(2)),m.group(2),col))
        return out
    texts={i:tei_words(i) for i in set(s[0] for s in sel)|nine}
    N=8
    idx=collections.defaultdict(list)
    for i,tw in texts.items():
        for p in range(len(tw)-N+1):
            idx[tuple(x[0] for x in tw[p:p+N])].append((i,p))
    # cur=[start,end,qlast,plast,qstart] ; fix q start
    # rebuild properly with a second simple pass for safety
    rows=[]
    seen=set()
    for w,i in W:
        tw=texts[i]
        byj=collections.defaultdict(list)
        for p in range(len(tw)-N+1):
            g=tuple(x[0] for x in tw[p:p+N])
            for (j,q) in idx[g]:
                if j==i or (j in nine and j<i): continue
                byj[j].append((p,q))
        for j,hs in byj.items():
            hs=sorted(set(hs)); S=set(hs); used=set()
            for p,q in hs:
                if (p,q) in used: continue
                if (p-1,q-1) in S: continue
                e=0
                while (p+e+1,q+e+1) in S: used.add((p+e+1,q+e+1)); e+=1
                RL=e+N
                rows.append((w,i,tw[p][2],j,texts[j][q][2],RL,' '.join(x[1] for x in tw[p:p+min(RL,16)])))
    rows.sort(key=lambda r:(r[0],r[3],-r[5]))
    with open(OUT+'CENSUS-SHARED.tsv','w',encoding='utf-8') as f:
        f.write('work\tidno\tcol_here\tother_idno\tcol_there\trun_words\tfirst_words\n')
        for r in rows: f.write('\t'.join(map(str,r))+'\n')
    pair=collections.defaultdict(list)
    for r in rows: pair[(r[1],r[3])].append(r)
    wn={i:w for w,i in W}
    P(f'Total runs of 8+ words: **{len(rows)}**, in {len(pair)} (work, other) pairs. Words in those runs per work:\n')
    P('| work | runs | words in runs | pairs with the other of the two | pairs with other Victorine TEI |'); P('|---|---|---|---|---|')
    for w,i in W:
        rr=[r for r in rows if r[1]==i or (r[3]==i)]
        P(f'| {w} {i} | {len(rr)} | {sum(r[5] for r in rr)} | {len(set((r[1],r[3]) for r in rr if r[1] in nine and r[3] in nine))} | {len(set((r[1],r[3]) for r in rr if not (r[1] in nine and r[3] in nine)))} |')
    P('\nPairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):\n')
    P('| this | other | runs | words | longest | col here / col there | opening of longest |'); P('|---|---|---|---|---|---|---|')
    for (i,j),rr in sorted(pair.items(),key=lambda kv:-max(r[5] for r in kv[1])):
        if max(r[5] for r in rr)<8: continue
        lg=max(rr,key=lambda r:r[5])
        P(f'| {wn[i]} {i} | {j} | {len(rr)} | {sum(r[5] for r in rr)} | {lg[5]} | {lg[2]} / {lg[4]} | {lg[6][:80]} |')
    P('\n(Pairs whose longest run is under 8 words are not listed.)\n')


    # (e) Isa 1:5-6
    P('## (e) Isaiah 1:5-6 wherever it is quoted\n')
    P("Vulgate (Clementine, flat file) Is 1:5-6: *"+' '.join(V[('Is',1)][k] for k in (5,6))+"*\n")
    P("Method: every occurrence in the chunks of *plaga tumens* / *plagam tumentem*, of *a planta pedis*, and of *caput languid-* with its column, the words of the quotation as printed, and the locator printed after it (if any). Each hit is a quotation, an echo or a gloss; the stint decides which. Hits are listed in text order.\n")
    P('| chunk | col | context as printed (about 22 words each side, markers stripped, locator kept) | locator printed |'); P('|---|---|---|---|')
    hits=0
    for c,tx in chunks('11544'):
        # keep note locators visible, strip other markers
        tx2=re.sub(r'\[(?:cn|nt|fn|d|sic|var|b|fig)\s*:[^\]]*\]','',tx)
        tx2=re.sub(r'\[n:\s*([^\]]*)\]',lambda m:'{'+m.group(1)+'}',tx2)
        colpos=[(m.start(),m.group(1)) for m in re.finditer(r'\[(\d{4}[A-D])\]',tx2)]
        clean=re.sub(r'\[\d{4}[A-D]\]','',tx2)
        # map positions: simple second pass computing col at match via cumulative offsets
        offs=[]; run=0; last=0
        for m in re.finditer(r'\[\d{4}[A-D]\]',tx2): pass
        def colat(pos_clean):
            # find col of position in clean text by replaying markers
            col=None; o=0; cleanpos=0; prev=0
            for m in re.finditer(r'\[(\d{4}[A-D])\]',tx2):
                cp=m.start()-o
                if cp>pos_clean: break
                col=m.group(1); o+=len(m.group(0))
            return col
        lastm=-999
        for m in re.finditer(r'plaga\w*\s+tument|a planta pedis|caput languid|capitis languid',clean,flags=re.I):
            if m.start()-lastm<260: continue
            lastm=m.start()
            a=max(0,m.start()-170); b=min(len(clean),m.end()+190)
            ctxs=clean[a:b].replace('\n',' ').replace('|','/')
            loc=re.search(r'\{([^}]*)\}',clean[m.end():m.end()+260])
            P(f'| {c} | {colat(m.start()) or "(chunk start)"} | …{ctxs}… | {loc.group(1) if loc else "-"} |'); hits+=1
    P(f'\nHits: {hits} (hits closer than 260 characters to the previous one are merged).\n')
    P('**Wording of the two clauses wherever they are quoted in full, as printed** (the Vulgate has: *omne caput languidum, et omne cor moerens. A planta pedis usque ad verticem, non est in eo sanitas ; vulnus, et livor, et plaga tumens, non est circumligata, nec curata medicamine, neque fota oleo*):\n')
    P('| chunk | col | printed |'); P('|---|---|---|')
    for c,tx in chunks('11544'):
        tx2=re.sub(r'\[(?:cn|nt|fn|d|sic|var|b|fig)\s*:[^\]]*\]','',tx); tx2=re.sub(r'\[n:\s*([^\]]*)\]',lambda m:'{'+m.group(1)+'}',tx2)
        for m in re.finditer(r'(?:[Oo]mne,?(?: enim| inquit,?)? caput languidum[^.]*?\.|[Vv]ulnus,? (?:inquit, )?et livor,? et plaga tumens[^.]{0,120}?(?:oleo|eleo)|[Vv]ulnus,? et livor,? et plaga tumens\.)',tx2.replace('\n',' ')):
            pos=m.start(); col=None
            for mm in re.finditer(r'\[(\d{4}[A-D])\]',tx2.replace('\n',' ')):
                if mm.start()<=pos: col=mm.group(1)
            seg=re.sub(r'\[\d{4}[A-D]\]','',m.group(0)).replace('*','')
            P(f'| {c} | {col or "(chunk start)"} | {seg} |')
    P('')
    # (f) terms by column
    P('## (f) Argument-carrying terms by column\n')
    P('Mechanical stem counts over the chunks (head lines included), case-folded with ae/oe spelled out as the chunks have them; `col:n` where *col* is the column band in effect; a bare number is the total. The stems are broader than the lemma in places and the stint reads each in context: the stem is shown in the first column. *liberum arbitrium* is counted as *arbitri-* after a *liber-* form (within three words).\n')
    def nz(s): return s.lower().replace('œ','oe').replace('æ','ae')
    toks=[(nz(a),cl) for a,cl in words['11544']]
    T=[('impotentia','^impoten'),('infirmitas','^infirm'),('ignorantia','^ignoran'),('error','^err(or|ore|ori|orem|ores|orum|oribus)$'),('concupiscentia','^concupisc'),('malitia','^malitia'),('consilium','^consili'),('voluntas','^volunta[st]|^voluntar'),('affectus','^affect'),('intentio','^intenti[o]'),('languor','^langu'),('dolor','^dolor|^dolore$|^dolent|^dolet$|^doles$|^doleat|^doleas'),('moeror','^moer'),('vulnus','^vuln'),('livor','^livor|^livid'),('plaga','^plag(a|ae|am|as|is|arum)$'),('sanitas','^sanit'),('oleum','^ole(um|i|o|a)$|^olei$'),('medicamen','^medicam'),('circumligare','^circumlig'),('fovere','^(fov(e|ent|ea|er|it)|fot[auio]|foment)'),('institutio','^institut'),('comminatio','^commina'),('promissio','^promiss')]
    P('| term (stem) | total | by column |'); P('|---|---|---|')
    for name,pat in T:
        by=collections.OrderedDict(); n=0
        for a,cl in toks:
            if re.match(pat,a): by[cl]=by.get(cl,0)+1; n+=1
        P(f'| {name} (`{pat}`) | {n} | '+('  '.join(f'{c}:{v}' for c,v in by.items()) or '-')+' |')
    by=collections.OrderedDict(); n=0
    for k,(a,cl) in enumerate(toks):
        if re.match(r'^arbitri',a) and any(re.match(r'^liber',x) for x,_ in toks[max(0,k-3):k+1]):
            by[cl]=by.get(cl,0)+1; n+=1
    P(f'| liberum arbitrium (`liber* ... arbitri*`) | {n} | '+('  '.join(f'{c}:{v}' for c,v in by.items()) or '-')+' |')
    P('')
    open(OUT+'CENSUS.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
main()
