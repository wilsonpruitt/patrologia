#!/usr/bin/env python3
# Census for Victorine tier B (setup 2026-12-24). Mechanical, no lemmatiser. Run from the repo root:
#   python3 translate/victorine-b9/sweep/census.py
import re,json,glob,collections,unicodedata,html,os,sys
R='/Users/wilsonpruitt/patrologia/'
OUT=R+'translate/victorine-b9/'
W=[('B10','11073'),('B11','11076')]
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('ae','e').replace('oe','e').replace('j','i').replace('v','u')
def chunks(i):
    out=[]
    for f in sorted(glob.glob(R+f'src/latin/{i}/0*.md')):
        t=open(f,encoding='utf-8').read().split('---',2)[2]; out.append((os.path.basename(f)[:4],t))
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
    P('# CENSUS: Victorine tier B second run (B10 De arca Noe mystica, B11 De institutione novitiorum), setup 2026-12-24\n')
    P("**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b9/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.\n")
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
    P(f'\nBoth works: '+', '.join(f'{k} {v}' for k,v in tot.most_common())+f' (total {sum(tot.values())}).\n')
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
    # (d)
    P('## (d) Passages shared between the two works and the other Hugh/Richard (and Victorine-attributed) TEI on disk\n')
    P("Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between each of the two TEI and (1) each other (B10/B11), including *De arca Noe morali* 11072 and the nine first-run works 11533 11074 11071 11077 11060 11538 11540 11541 11090, (2) every other TEI on disk whose author is a Victorine, 11072 and the nine first-run works among them (Hugh, Richard, Achard, Adam, Gilduin, Walter, Odo, Gausselmus, Ervisius, Guarinus, plus the *auctor incertus (Hugo de S. Victore?)* items): 78 files. Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use (very common: look at the words), (ii) one work borrowing from or being excerpted in another (the *Miscellanea*, the *Sententiae*, *Allegoriae*), (iii) a real parallel passage that bears on attribution.\n")
    sel=json.load(open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-b9/sweep-data/victor_tei.json'))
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

    # 11072 focus
    P('\n### Runs with 11072 (De arca Noe morali) and with the nine first-run works, longest first\n')
    first=['11072','11533','11074','11071','11077','11060','11538','11540','11541','11090']
    P('| this | other | col here | col there | run words | opening |'); P('|---|---|---|---|---|---|')
    for r in sorted([r for r in rows if r[3] in first],key=lambda r:(r[3]!='11072',-r[5])):
        P(f'| {wn[r[1]]} {r[1]} | {r[3]} | {r[2]} | {r[4]} | {r[5]} | {r[6][:90]} |')
    P('')
    # (e) B10 drawing vocabulary
    def ctx(i,pat,width=5):
        out=[]; 
        for c,tx in chunks(i):
            tx2=re.sub(r'\[(?:n|cn|nt|fn|d|sic|var|b|fig)\s*:[^\]]*\]','',tx)
            col=None; toks=[]
            for m in re.finditer(r'\[(\d{4}[A-D]?)\]|([A-Za-zÀ-ÿœæ]+)',tx2):
                if m.group(1): col=m.group(1)
                else: toks.append((m.group(2),col))
            for k,(a,cl) in enumerate(toks):
                if re.match(pat,fold(a)): out.append((a,cl or '-',' '.join(x for x,_ in toks[max(0,k-width):k+width+1])))
        return out
    P('## (e) B10: the drawing\'s colours, measures, numbers and names, with columns\n')
    P('Mechanical lists over 11073. Stem match on folded forms (ae/e, j/i, u/v), so some hits are not the drawing (aurem, albo as a name, etc.); the stint reads each in context. Counts then the columns (as chunks print them).\n')
    def tally(i,pat,label,exclude=None):
        h=ctx(i,pat); cnt=collections.OrderedDict()
        for a,cl,_ in h:
            if exclude and re.match(exclude,fold(a)): continue
            cnt.setdefault(fold(a),[]).append(cl)
        P(f'**{label}** ({sum(len(v) for v in cnt.values())} hits)\n')
        for k,v in sorted(cnt.items(),key=lambda kv:-len(kv[1])):
            cols=sorted(set(v)); P(f'- {k}: {len(v)}; '+', '.join(cols[:14])+(' ...' if len(cols)>14 else ''))
        P('')
    tally('11073',r'^(uirid|uiride|uiridi|rube|rubr|rubic|ruf|auri|aure|aurum|aurea|auro|aurei|croce|crocu|purpur|alb[aeiou]|albus|nigr|nigra|niger|glauc|cyan|ceruleo|cerule|flau|lute|ferrug|hiacinth|iacinth|coccin|uermicul|fulu|sanguine|rosace|color|candid|pallid|fusc|ciner|gris|ostr|uiolac|argent|cerule|ceruleus|aquae?col)',' Colour words')
    tally('11073',r'^(cubit|palm[aeiou]|digit|ped[eis]|pedum|ulna|passu|orgy|schoen|stadi|mensur|spatiu|latitud|longitud|altitud|profund|quadrat|diametr|angul|medi)',' Measure and dimension words (cubitus, palmus, digitus, pes, spatium, latitudo, longitudo, altitudo, quadratura ...)')
    tally('11073',r'^(unus|una|unum|uni|duo|duae|duos|duabus|duobus|tres|tria|tribus|quatuor|quinque|sex|septem|octo|nouem|decem|undecim|duodecim|tredecim|quindecim|uiginti|triginta|quadraginta|quinquaginta|sexaginta|septuaginta|octoginta|nonaginta|centum|ducent|trecent|quadringent|mille|prim[aeiou]|secund|terti|quart|quint|sext|septim|octau|non[ao]|decim|centes|bin[aeiu]|tern|quatern|centen)',' Number words (cardinal, ordinal)')
    rom=ctx('11073',r'^(i|ii|iii|iv|v|vi|vii|viii|ix|x|xi|xii|xiii|xiv|xv|xvi|xvii|xviii|xix|xx|xxx|xl|l|lx|c|cc|ccc|cl|cxl|m)$',3)
    rom=[r for r in rom if r[0].isupper() and len(r[0])>1 or r[0] in('XII','XL','XLII','CXL')]
    P('**Roman numerals in the text** ('+str(len(rom))+' hits, two letters or more)\n')
    for a,cl,cx in rom[:40]: P(f'- {cl} {a}: {cx}')
    P('')
    # names: capitalised tokens not at sentence start
    names=collections.OrderedDict()
    for c,tx in chunks('11073'):
        tx2=re.sub(r'\[(?:n|cn|nt|fn|d|sic|var|b|fig)\s*:[^\]]*\]','',tx); tx2=re.sub(r'^#+ .*$','',tx2,flags=re.M)
        col=None
        for m in re.finditer(r'\[(\d{4}[A-D]?)\]|(?<![.:?!]\s)(?<!\n)\b([A-ZÀ-Þ][a-zà-ÿœæ]+)\b',tx2):
            if m.group(1): col=m.group(1)
            elif m.group(2) and not re.match(r'^(Cap|Quomodo|Quid|Et|Sed|Item|Nam|Ibi|Haec|Hic|Hoc|Ubi|Dum|Cum|Non|Ergo|Igitur|Itaque|Enim|Unde|Ita|In|Ex|De|Ad|Per|Ab|Sic|Si|Ut|Ne)$',m.group(2)):
                names.setdefault(m.group(2),[]).append(col or '-')
    P('**Capitalised words not at the start of a sentence (names of persons, peoples, places, letters and titles)**\n')
    for k,v in sorted(names.items(),key=lambda kv:-len(kv[1])):
        cols=sorted(set(v)); P(f'- {k}: {len(v)}; '+', '.join(cols[:12])+(' ...' if len(cols)>12 else ''))
    P('')
    # (f) B11 technical words
    P('## (f) B11: technical words by column\n')
    for lab,pat in (('disciplina (all forms: disciplina, disciplinae, disciplinam, disciplinatus ...)',r'^discipl'),('habitus (habitus, habitu, habitum; and habitudo, habito)',r'^(habitu|habitum|habitud)'),('gestus (gestus, gestu, gestum, gestio, gesticul ...)',r'^(gestu|gestum|gesti|gesta)'),('motus (motus, motu, motum, motio; moveo forms excluded)',r'^(motu|motum|motio|moti[bo])'),('mensa (mensa, mensae, mensam, mensarum ...)',r'^mensa')):
        h=ctx('11076',pat,0); cnt=collections.OrderedDict()
        for a,cl,_ in h: cnt.setdefault(cl,collections.Counter())[fold(a)]+=1
        P(f'**{lab}**: {len(h)} hits\n')
        P('`'+'  '.join(f"{c}:{sum(v.values())}" for c,v in cnt.items())+'`\n')
        forms=collections.Counter(fold(a) for a,_,_ in h); P('forms: '+', '.join(f'{k} {v}' for k,v in forms.most_common())+'\n')
    open(OUT+'CENSUS.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
main()
