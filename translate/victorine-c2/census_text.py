import re,glob,collections,os
ROOT='/Users/wilsonpruitt/patrologia/'
# build column-tagged token stream from the final chunks
stream=[]  # (word, col, chunk)
for f in sorted(glob.glob(ROOT+'src/latin/11091/0*.md')):
    ch=os.path.basename(f)[:4]
    t=open(f).read().split('\n---\n',1)[-1]
    t=re.sub(r'\[cn:[^\]]*\]','',t); t=re.sub(r'\[n:[^\]]*\]','',t)
    col=None
    for tok in re.findall(r'\[\d{4}[A-D]?\]|\S+',t):
        m=re.fullmatch(r'\[(\d{4}[A-D]?)\]',tok)
        if m: col=m.group(1); continue
        stream.append((tok.replace('*',''),col,ch))
words=[s[0] for s in stream]
def fold(s):
    import unicodedata
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); return re.sub(r'[^a-z]','',s).replace('ae','e').replace('oe','e')
F=[fold(w) for w in words]
NEG={'non','nec','ne','neque','nisi','nihil','nullus','nulla','nullum','nunquam','numquam','nemo','nullo','nulli','nullam','nullius','haud'}
negc=collections.Counter(); 
for (w,c,ch),f in zip(stream,F):
    if f in NEG: negc[ch]+=1
tot=collections.Counter(s[2] for s in stream)
with open('CENSUS-NEGATIVES.tsv','w') as o:
    o.write('chunk\twords\tnegatives(non,nec,ne,neque,nisi,nihil,nullus..,nunquam,nemo,haud)\n')
    for ch in sorted(tot): o.write(f'{ch}\t{tot[ch]}\t{negc[ch]}\n')
# authorities
AUTH=[('Augustinus','augustinus|augustinum|augustini'),('Gregorius','gregorius|gregorii|gregorium'),('Ambrosius','ambrosius|ambrosii|ambrosium'),('Hieronymus','hieronymus|hieronymi'),('Isidorus','isidorus|isidori'),('Beda','beda'),('Origenes','origenes'),('Dionysius','dionysius'),('Leo papa','leo papa|leonis papae'),('Boetius','boetius|boethius'),('Gillebertus','gillebertus'),('Fulgentius','fulgentius'),('Prosper','prosper'),('Orosius','orosius'),('Anastasius','anastasii|anastasius'),('Cyprianus','cyprianus'),('Rabanus','rabanus'),('Eusebius papa','eusebius'),('Innocentius','innocentius'),('Coelestinus','coelestinus'),('Nicolaus papa','nicolaus'),('Hermes (Pastor)','hermes'),('Deusdedit papa','deusdedit'),('Melciades papa','melciades'),('Haimo','haimo'),('Chrysostomus','chrysostomus'),('Plato / philosophi','plato|philosophi|philosophus'),('Macharius / synodus','macharius|synodo|synodus'),('Concilium Lugdunense','lugdunensi'),('Concilium Caesariense','caesariensis'),('Symbolum','symbolo|symbolum'),('Hilarius','hilarius')]
rows=[]
for name,pat in AUTH:
    rx=re.compile(r'^(?:%s)$'%pat)
    for i,f in enumerate(F):
        if rx.match(f):
            # skip when preceded by 'ad' of person addressed? keep all
            # quotation start: after first ':' within 14 words, else after verb
            j=i+1; start=None
            for k in range(i+1,min(i+16,len(words))):
                if words[k-1].endswith(':') or fold(words[k-1]) in ('dicit','ait','inquit','scribens','dixit') or words[k-1].endswith('rit:'):
                    start=k; break
            if start is None: start=i+1
            ctx=' '.join(words[i:i+3]); q=' '.join(words[start:start+6])
            rows.append((name,stream[i][1] or '0041B',ctx,q))
rows.sort(key=lambda r:(r[0],r[1] or ''))
with open('CENSUS-AUTHORITIES.tsv','w') as o:
    o.write('authority\tcol\tcontext(3 words)\tfirst_six_words_of_quotation\n')
    for r in rows: o.write('\t'.join(r)+'\n')
print(collections.Counter(r[0] for r in rows).most_common())
# opponents
OPP=['quidam dicunt','quidam volunt','quidam concedunt','quidam tamen dicunt','aliqui dicunt','alii dicunt','alii volunt','solet quaeri','quaeritur','quaeri potest','objicitur','objiciunt','opponitur','opponunt','solet opponi','solutio','ad hoc dicimus','ad quod dicimus','ad quod potest dici','ad quod dicendum','sed contra','respondetur','ad hoc respondetur','potest opponi','hic potest opponi','probatur']
txtflat=' '.join(words)
colat=[]
rowsO=[]
low=[fold(w) for w in words]
for pat in OPP:
    p=[fold(x) for x in pat.split()]
    for i in range(len(low)-len(p)+1):
        if low[i:i+len(p)]==p: rowsO.append((pat,stream[i][1] or '0041B',' '.join(words[i:i+10])))
rowsO.sort(key=lambda r:(r[1] or '',r[0]))
with open('CENSUS-OPPONENTS.tsv','w') as o:
    o.write('formula\tcol\tfirst_ten_words\n')
    for r in rowsO: o.write('\t'.join(r)+'\n')
print(collections.Counter(r[0] for r in rowsO).most_common())
# term table
TERMS={'fides':'fides|fidei|fidem|fide','spes':'spes|spei|spem','charitas':'charitas|charitatis|charitatem|charitate','dilectio':'dilectio|dilectionis|dilectionem|dilectione','amor':'amor|amoris|amorem|amore',
'persona':'persona|personae|personam|personas|personarum|personis','substantia':'substantia|substantiae|substantiam|substantiis','essentia':'essentia|essentiae|essentiam','proprietas':'proprietas|proprietatis|proprietates|proprietatem','hypostasis':'hypostasis|ypostasis',
'potentia':'potentia|potentiae|potentiam','sapientia':'sapientia|sapientiae|sapientiam','bonitas':'bonitas|bonitatis|bonitatem',
'praescientia':'praescientia|praescientiae|praescientiam','praedestinatio':'praedestinatio|praedestinationis|praedestinationem','reprobatio':'reprobatio|reprobationis','voluntas':'voluntas|voluntatis|voluntatem|voluntate','beneplacitum':'beneplacitum|beneplaciti','praeceptum':'praeceptum|praecepti|praecepta|praeceptis','permissio':'permissio|permissionis',
'gratia':'gratia|gratiae|gratiam','liberum arbitrium':'LA','peccatum originale':'PO','concupiscentia':'concupiscentia|concupiscentiae|concupiscentiam','fomes':'fomes|fomitis','culpa':'culpa|culpae|culpam','poena':'poena|poenae|poenam|poenas','reatus':'reatus|reatum',
'sacramentum':'sacramentum|sacramenti|sacramento|sacramenta|sacramentorum|sacramentis','res sacramenti':'RS','res et sacramentum':'RES','signum':'signum|signi|signo|signa','forma':'forma|formae|formam','materia':'materia|materiae|materiam','intentio':'intentio|intentionis|intentionem','character':'character|characteris',
'contritio':'contritio|contritionis|contritionem','confessio':'confessio|confessionis|confessionem','satisfactio':'satisfactio|satisfactionis|satisfactionem','claves':'claves|clavium|clavibus','ligare':'ligare|ligat|ligaveris|ligandus|ligatum|ligent|ligant','solvere':'solvere|solvit|solveris|solvendus|solutum|solvunt',
'conjugium':'conjugium|conjugii|conjugio|conjugia|conjugiis','matrimonium':'matrimonium|matrimonii|matrimonio|matrimonia','consensus':'consensus|consensu|consensum','sponsalia':'sponsalia|sponsalium|sponsalibus','desponsatio':'desponsatio|desponsationis|desponsatione','divortium':'divortium|divortii|divortio','cognatio':'cognatio|cognationis|cognatione|cognationem','affinitas':'affinitas|affinitatis|affinitate'}
tc={}
for t,pat in TERMS.items():
    if pat in ('LA','PO','RS','RES'): continue
    rx=re.compile('^(?:%s)$'%'|'.join(fold(x) for x in pat.split('|')))
    c=collections.Counter()
    for i,f in enumerate(F):
        if rx.match(f): c[(stream[i][1] or '')[:4]]+=1
    tc[t]=c
# phrases
def phrase(name,seq):
    c=collections.Counter(); p=[fold(x) for x in seq.split()]
    for i in range(len(F)-len(p)+1):
        if F[i:i+len(p)]==p or (len(p)==2 and F[i]==p[0] and F[i+1].startswith(p[1][:6])): c[(stream[i][1] or '')[:4]]+=1
    tc[name]=c
phrase('liberum arbitrium','liberum arbitrium'); phrase('peccatum originale','peccatum originale'); phrase('res sacramenti','res sacramenti'); phrase('res et sacramentum','res et sacramentum')
for nm in ('peccatum originale','originale peccatum'):
    pass
cols=sorted(set(k for c in tc.values() for k in c))
with open('CENSUS-TERMS.tsv','w') as o:
    o.write('term\ttotal\tby_sheet_column(odd col:count)\n')
    for t,c in tc.items():
        o.write(f'{t}\t{sum(c.values())}\t'+' '.join(f'{k}:{v}' for k,v in sorted(c.items()))+'\n')
for t,c in tc.items(): print(t,sum(c.values()))
