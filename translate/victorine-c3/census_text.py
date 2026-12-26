import re,glob,collections,os
ROOT='/Users/wilsonpruitt/patrologia/'
# build column-tagged token stream from the final chunks
stream=[]  # (word, col, chunk)
for f in sorted(glob.glob(ROOT+'src/latin/11526/0*.md')):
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

import re
TERMS={}
def stems(*ws): return ws
T=[('affectus','affectus|affectum|affectu|affectuum|affectibus|affectus'),('affectio','affectio|affectionis|affectionem|affectione|affectiones|affectionibus|affectionum'),
('cogitatio','cogitatio|cogitationis|cogitationem|cogitatione|cogitationes|cogitationum|cogitationibus'),('meditatio','meditatio|meditationis|meditationem|meditatione|meditationes|meditationibus'),
('contemplatio','contemplatio|contemplationis|contemplationem|contemplatione|contemplationes|contemplationibus'),('speculatio','speculatio|speculationis|speculationem|speculatione|speculationes'),
('ratio','ratio|rationis|rationem|ratione|rationes|rationum|rationibus'),('sensualitas','sensualitas|sensualitatis|sensualitatem|sensualitate'),
('intelligentia','intelligentia|intelligentiae|intelligentiam'),('intellectus','intellectus|intellectum|intellectu|intellectuum'),
('carnalis','carnalis|carnale|carnalem|carnales|carnalium|carnalibus|carnali'),('spiritualis','spiritualis|spirituale|spiritualem|spirituales|spiritualium|spiritualibus|spirituali'),('animalis','animalis|animale|animalem|animales|animalium|animalibus|animali'),
('concupiscentia','concupiscentia|concupiscentiae|concupiscentiam'),('delectatio','delectatio|delectationis|delectationem|delectatione|delectationes'),('consensus','consensus|consensum|consensu'),('tentatio','tentatio|tentationis|tentationem|tentatione|tentationes|tentationum|tentationibus'),
('timor','timor|timoris|timorem|timore'),('spes','spes|spei|spem'),('amor','amor|amoris|amorem|amore'),('dilectio','dilectio|dilectionis|dilectionem|dilectione'),('charitas','charitas|charitatis|charitatem|charitate'),('desiderium','desiderium|desiderii|desiderio|desideria|desideriorum|desideriis'),
('compunctio','compunctio|compunctionis|compunctionem|compunctione'),('poenitentia','poenitentia|poenitentiae|poenitentiam'),('confessio','confessio|confessionis|confessionem|confessione'),
('superbia','superbia|superbiae|superbiam'),('humilitas','humilitas|humilitatis|humilitatem|humilitate'),('elatio','elatio|elationis|elationem|elatione'),
('virtus','virtus|virtutis|virtutem|virtute|virtutes|virtutum|virtutibus'),('vitium','vitium|vitii|vitio|vitia|vitiorum|vitiis'),('gratia','gratia|gratiae|gratiam'),('meritum','meritum|meriti|merito|merita|meritorum|meritis'),
('daemones','daemon|daemonis|daemonem|daemone|daemones|daemonum|daemonibus'),('malignus spiritus','MAL'),
('mons','mons|montis|montem|monte|montes|montium|montibus'),('collis','collis|collem|colle|colles|collium|collibus'),('nubes','nubes|nubis|nubem|nubibus|nubium'),('tonitruum','tonitruum|tonitrui|tonitruo|tonitrua'),('vox Domini','VD'),
('litteralis','litteralis|litterale|litteraliter|litteram|literalis|literaliter'),('moralis','moralis|morale|moraliter|moralem'),('mysticus','mysticus|mystica|mysticum|mystice|mysticam|mysticis|mysticae|mystici'),('allegoria','allegoria|allegoriae|allegoriam|allegorice|allegoricus|allegorica|allegoricum')]
tc={}
for t,pat in T:
    if pat in ('MAL','VD'): continue
    rx=re.compile('^(?:%s)$'%'|'.join(fold(x) for x in pat.split('|')))
    c=collections.Counter()
    for i,f in enumerate(F):
        if rx.match(f): c[(stream[i][1] or '')[:4]]+=1
    tc[t]=c
def phrase(name,seq,loose=False):
    c=collections.Counter(); p=[fold(x) for x in seq.split()]
    for i in range(len(F)-len(p)+1):
        if all(F[i+k]==p[k] or (loose and F[i+k].startswith(p[k][:6])) for k in range(len(p))): c[(stream[i][1] or '')[:4]]+=1
    tc[name]=c
phrase('malignus spiritus','malignus spiritus',True); phrase('malignus spiritus (inv.)','spiritus maligni',True); phrase('malignus spiritus (pl.)','maligni spiritus',True); phrase('spiritus malignus','spiritus malignus',True)
phrase('vox Domini','vox Domini'); phrase('vocem Domini','vocem Domini'); phrase('vocis Domini','vocis Domini')
with open('CENSUS-TERMS.tsv','w') as o:
    o.write('term\ttotal\tby_sheet_column(odd col:count)\n')
    for t,c in tc.items():
        o.write(f'{t}\t{sum(c.values())}\t'+' '.join(f'{k}:{v}' for k,v in sorted(c.items()))+'\n')
for t,c in tc.items(): print(t,sum(c.values()))
