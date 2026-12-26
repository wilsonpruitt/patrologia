import re,glob,collections,os
ROOT='/Users/wilsonpruitt/patrologia/'
# build column-tagged token stream from the final chunks
stream=[]  # (word, col, chunk)
for f in sorted(glob.glob(ROOT+'src/latin/11552/0*.md')):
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
T=[('visio','^uisio'),('figura','^figur(?:a|ae|am|is|arum|as|aliter)$'),('signum','^sign(?:um|i|o|a|orum|is)$'),('symbolum/symbolice','^symbol'),('species','^specie(?:s|i|m)$|^speci(?:es|ebus|erum)$'),('similitudo','^similitud'),('anagoge','^anagog'),('imago','^imag(?:o|inis|inem|ine|ines|inum|inibus)$'),('mysterium','^myster'),('sacramentum','^sacrament'),
('sedes','^sed(?:es|is|em|e|ibus|ium)$'),('thronus','^thron'),('sigillum','^sigill'),('tuba','^tub(?:a|ae|am|is|arum|as)$'),('phiala','^phial'),('plaga','^plag(?:a|ae|am|is|arum|as)$'),
('bestia','^best(?:ia|iae|iam|ias|iarum|iis)$'),('draco','^drac(?:o|onis|onem|one|ones|onum|onibus)$'),('meretrix','^meretri'),('Babylon','^babilon|^babylon'),('civitas','^ciuitas$|^ciuitat'),
('praelatus','^prelat'),('praedicator','^predicator|^predicatio|^predicare|^predicat'),('episcopus','^episcop'),('angelus','^angel'),('Ecclesia','^eclesi|^ecclesi'),
('electi','^elect(?:i|os|orum|is)$'),('reprobi','^reprob'),('falsi fratres','FF'),('haeretici','^heretic|^eretic'),('Antichristus','^antichrist'),
('contemplatio','^contemplatio'),('speculatio/speculari','^specul'),('intelligentia','^intelligenti'),('animus','^anim(?:us|um|i|o|orum|is)$'),('mens','^m(?:ens|entis|entem|ente|entes|entium|entibus)$'),
('tribulatio','^tribulatio'),('tentatio','^tentatio'),('persecutio','^persecutio|^persecutor'),
('justitia','^iustiti'),('misericordia','^misericordi'),('gratia','^grati(?:a|am)$'),('poenitentia','^penitenti'),
('litteralis','^liter|^litter'),('historicus','^historic|^historia'),('moralis','^moral'),('mysticus','^mystic|^mistic'),('allegoria','^allegor')]
tc={}
for t,pat in T:
    if pat=='FF': continue
    rx=re.compile(pat); c=collections.Counter()
    for i,f in enumerate(F):
        if rx.search(f): c[(stream[i][1] or '')[:4]]+=1
    tc[t]=c
def phrase(name,seq,loose=False):
    c=collections.Counter(); p=[fold(x) for x in seq.split()]
    for i in range(len(F)-len(p)+1):
        if all(F[i+k]==p[k] or (loose and F[i+k].startswith(p[k][:6])) for k in range(len(p))): c[(stream[i][1] or '')[:4]]+=1
    tc[name]=c
phrase('falsi fratres','falsi fratres'); phrase('falsos fratres','falsos fratres'); phrase('falsis fratribus','falsis fratribus'); phrase('falsorum fratrum','falsorum fratrum'); phrase('pseudo-fratres/pseudodoctores','pseudodoctor',True); phrase('pseudoprophet','pseudoproph',True)
with open('CENSUS-TERMS.tsv','w') as o:
    o.write('term\ttotal\tby_sheet_column(odd col:count)\n')
    for t,c in tc.items():
        o.write(f'{t}\t{sum(c.values())}\t'+' '.join(f'{k}:{v}' for k,v in sorted(c.items()))+'\n')
for t,c in tc.items(): print(t,sum(c.values()))
