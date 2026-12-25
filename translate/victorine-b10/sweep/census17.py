#!/usr/bin/env python3
# Census for Victorine tier B (setup 2026-12-24). Mechanical, no lemmatiser. Run from the repo root:
#   python3 translate/victorine-b10/sweep/census.py
import re,json,glob,collections,unicodedata,html,os,sys
R='/Users/wilsonpruitt/patrologia/'
OUT=R+'translate/victorine-b10/'
W=[('B17','11530')]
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
    P('# CENSUS: Victorine bundle B17 (Richard of St Victor, De Emmanuele libri duo, 11530; PL 196 cols 601-666A), setup 2026-12-25\n')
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
    P('## (d) Passages shared with other Victorine TEI on disk\n')
    P("Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between the TEI of 11530 (as downloaded; the patches are letter changes and do not touch a run of this kind) and ALL other Victorine TEI on disk (Hugh 11052-11093, Richard 11526-11556, 11530 itself excluded). Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use, (ii) one work borrowing from or excerpting another, (iii) a real parallel passage that bears on attribution.\n")
    sel=[(os.path.basename(f)[:-4],) for f in sorted(glob.glob(R+'sources/pl/tei/*.xml')) if (11052<=int(os.path.basename(f)[:-4])<=11093 or 11526<=int(os.path.basename(f)[:-4])<=11556)]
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
        f.write('work\tidno\tcol_here\tother_idno\tcol_there\trun_words\tother_live_in_english\tfirst_words\n')
        for r in rows: f.write('\t'.join(map(str,r[:6]))+'\t'+('yes' if os.path.isdir(R+'src/english/'+r[3]) else 'no')+'\t'+r[6]+'\n')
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


    P('## (g) The terms by column\n')
    P('Stem counts over the chunks (case-folded, ae/oe folded), `col:n` by column band as the chunks print it; the stems are broader than the lemma in places and the stint reads each in context. Rendering matters here: Jerome/Andrew/the Jews argue about alma/bethula, virgo/puella/adolescentula.\n')
    def nz(s): return s.lower().replace('\u0153','oe').replace('\u00e6','ae')
    tk=[(nz(a),cl) for a,cl in words['11530']]
    T=[('virgo (virgo, virgin-)','^virgo$|^virgin'),('puella','^puell'),('adolescentula / adolescentia','^adolescent'),('juvencula','^juvencul'),('signum','^sign(um|i|o|a|orum|is)$'),('signare / significare','^signa[rt]|^signific'),('littera / litteralis','^litter'),('historia / historicus','^histor'),('sensus','^sensu|^sensi'),('prophetia','^prophet(i|a)'),('propheta','^propheta$|^prophet(ae|am|arum)$'),('prophetissa','^prophetiss'),('conceptio / concipere','^concept|^concip|^concep'),('partus / parere','^part(us|um|u)$|^partu|^par(it|iet|ere|eret|iat|iens|ientem)$|^peper|^pariendi'),('mater','^mater$|^matr(is|i|em|e)$'),('alma / almah (Hebrew sort)','^alma'),('bethula','^bethul'),('Emmanuel','^emmanuel'),('Judaeus / Judaicus','^judae|^judaic'),('Christianus','^christian'),('Hebraeus / Hebraicus','^hebrae|^hebraic')]
    P('| term (stem) | total | by column |'); P('|---|---|---|')
    for name,pat in T:
        by=collections.OrderedDict(); n=0
        for a,cl in tk:
            if re.search(pat,a): by[cl]=by.get(cl,0)+1; n+=1
        P(f'| {name} (`{pat}`) | {n} | '+('  '.join(f'{c}:{v}' for c,v in by.items()) or '-')+' |')
    P('')
    open(OUT+'CENSUS-AUTO.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
main()
