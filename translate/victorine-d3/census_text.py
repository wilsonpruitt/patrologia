# CENSUS: negatives per chunk, term table by column, named authorities, unnamed opinions, from the FINAL chunks.
import re,collections,sys,os
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d3')
from lib import *
S=[(k,w,(c or '0469C'),ch) for (k,w,c,ch) in our_stream()]
F_=[s[0] for s in S]
tot=collections.Counter(s[3] for s in S)
NEGW={'non':'non','nec':'nec','neque':'neque','nisi':'nisi','ne':'ne','minus':'minus','sine':'sine','nunquam':'nunquam','numquam':'nunquam','nemo':'nemo','nemini':'nemo','neminem':'nemo','nullus':'nullus','nulla':'nullus','nullum':'nullus','nullo':'nullus','nulli':'nullus','nullam':'nullus','nullius':'nullus','nullos':'nullus','nullas':'nullus','nullis':'nullus','nulle':'nullus','nullorum':'nullus'}
order=['non','nec','neque','nisi','ne','minus','sine','nullus','nunquam','nemo']
c=collections.defaultdict(collections.Counter)
for (k,w,col,ch) in S:
    if k in NEGW: c[ch][NEGW[k]]+=1
with open(F+'CENSUS-NEGATIVES.tsv','w') as o:
    o.write('chunk\twords\t'+'\t'.join(order)+'\ttotal\tper_1000\n')
    for ch in sorted(tot):
        t=sum(c[ch].values()); o.write(f'{ch}\t{tot[ch]}\t'+'\t'.join(str(c[ch][x]) for x in order)+f'\t{t}\t{1000*t/tot[ch]:.1f}\n')
# terms
T=[('amor','^amor|^amat|^amare|^amant|^amatur|^amand|^amabil|^amic'),('dilectio','^dilecti'),('diligere','^dilig'),('charitas','^car(?:it|itas)|^charit'),('affectus','^affect'),('affectio','^affecti'),('desiderium','^desider'),('voluntas','^volunt'),('meditatio','^meditat|^meditar'),('contemplatio','^contemplat'),('cogitatio','^cogitat'),('theophania','^teofani|^theophani'),('apparitio','^apparit|^apparet|^apparu'),('similitudo','^similitud'),('imago','^imagin|^imago'),('conscientia','^conscienti'),('intellectus','^intellect|^intellig'),('ratio','^rati(?:o|onis|oni|onem|one|ones|onum|onibus)$'),('rationalis','^rational'),('sapientia','^sapienti'),('scientia','^scienti|^cognitio|^cognosc'),('fides','^fid(?:es|ei|em|e)$'),('spes','^spes$|^spei$|^spem$'),('humilitas','^humilit'),('superbia','^superbi'),('vitium','^viti(?:um|i|o|a|orum|is|s)$'),('virtus','^virtu(?:s|t)'),('peccatum','^pecc(?:atum|ati|ato|ata|atorum|atis|ator)'),('gratia','^grati(?:a|ae|am|is)$'),('libertas/liberum arbitrium','^libert|^arbitri'),('timor','^timor|^timer|^timet'),('Ecclesia','^eclesi|^ecclesi'),('Christus','^christ'),('Deus','^de(?:us|i|o|um)$'),('Spiritus','^spiritus$|^spiritu$|^spiritum$|^spiritui$'),('anima','^anim(?:a|ae|am|arum)$'),('mens','^ment(?:is|em|e|es)$|^mens$'),('cor','^cor(?:de|dis|da|dium)?$'),('sacramentum','^sacrament'),('Scriptura','^scriptur')]
PH=[('secundum allegoriam',['allegorice','allegoria']),('moraliter',['moraliter']),('id est',['id est']),('hoc est',['hoc est']),('significat',['significat','significant','significatur']),('per ... designatur',['designatur','designantur','designat']),('liberum arbitrium',['liberum arbitrium','liberi arbitrii','libero arbitrio','liberi arbitrii']),('amor Dei',['amor Dei','amorem Dei','amoris Dei']),('dilectio Dei',['dilectio Dei','dilectionem Dei']),('charitas Dei',['charitas Dei','charitatem Dei']),('theophania',['theophania','theophaniae','theophaniam'])]
tc={}; TCH=collections.defaultdict(collections.Counter)
for t,pat in T:
    rx=re.compile(pat); cc=collections.Counter()
    for i,f in enumerate(F_):
        if rx.search(f): cc[(S[i][2] or '')[:4]]+=1; TCH[t][S[i][3]]+=1
    tc[t]=cc
for name,forms in PH:
    cc=collections.Counter(); ps=[[fold(w) for w in f.split()] for f in forms]
    for i in range(len(F_)-1):
        for p in ps:
            if F_[i:i+len(p)]==p: cc[(S[i][2] or '')[:4]]+=1; TCH[name][S[i][3]]+=1
    tc[name]=cc
with open(F+'CENSUS-TERMS.tsv','w') as o:
    o.write('term\ttotal\tby chunk (chunk:count)\tby column (column:count; band letters dropped; counts of stems, not of every inflexion)\n')
    for t,cc in tc.items(): o.write(f'{t}\t{sum(cc.values())}\t'+' '.join(f'{k}:{v}' for k,v in sorted(TCH[t].items()))+'\t'+' '.join(f'{k}:{v}' for k,v in sorted(cc.items()))+'\n')
# named authorities
AU=[('Augustinus','Augustin'),('Hieronymus','Hieronym'),('Gregorius','Gregori'),('Ambrosius','Ambrosi'),('Isidorus','Isidor'),('Beda','Bed(?:a|ae)$'),('Origenes','Origen'),('Cyprianus','Cyprian'),('Leo (papa)','^Leo$|^Leonis$'),('Dionysius','Dionysi'),('Boetius','Boeti'),('Cassiodorus','Cassiodor'),('Chrysostomus','Chrysostom'),('Hilarius','Hilari'),('Joannes Damascenus','Damascen'),('Gelasius','Gelasi'),('Innocentius','Innocenti'),('Alexander (papa)','Alexandr'),('Evaristus','Evarist'),('Urbanus','Urban'),('Ignatius','Ignati'),('Clemens','Clement'),('Anacletus','Anaclet'),('Cyrillus','Cyrill'),('Basilius','Basili'),('Fulgentius','Fulgenti'),('Prosper','Prosper'),('Rabanus','Raban'),('Eusebius','Euseb'),('Cassianus','Cassian'),('Hermes/Pastor','Hermae|Pastor'),('Apostolus','Apostol'),('Philosophus','Philosoph'),('Moyses/Moses','Moys|Mos[ei]s'),('Josephus','Joseph(?:us|i)\\b'),('Plato','Plato'),('Aristoteles','Aristot'),('Eusebius Emisenus','Emisen'),('Papias','Papia'),('Theodorus','Theodor'),('Orosius','Orosi'),('Sedulius','Sedul'),('Victorinus','Victorin'),('Sixtus','Sixt'),('Stephanus (papa)','Stephan'),('Nicolaus','Nicola'),('Telesphorus','Telesphor'),('Hyginus','Hygin'),('Pelagius','Pelagi'),('Faustus','Faust'),('Cassiodorus','Cassiod')]
nm=collections.defaultdict(collections.Counter); nmc=collections.defaultdict(collections.Counter)
for (k,w,col,ch) in S:
    for name,pat in AU:
        if re.search(pat,w): nm[name][(col or '')[:4]]+=1; nmc[name][ch]+=1
with open(F+'CENSUS-AUTHORITIES.tsv','w') as o:
    o.write('named authority (the word as set, any case)\ttotal\tby chunk\tby column\n')
    for name,cc in sorted(nm.items(),key=lambda x:-sum(x[1].values())): o.write(f'{name}\t{sum(cc.values())}\t'+' '.join(f'{k}:{v}' for k,v in sorted(nmc[name].items()))+'\t'+' '.join(f'{k}:{v}' for k,v in sorted(cc.items()))+'\n')
OP=[('quidam','^quidam$|^quaedam$|^quoddam$|^quorumdam$|^quibusdam$|^quosdam$|^quasdam$|^cuidam$|^quemdam$'),('quaeritur','^quaeritur$|^quaeri$|^quaerunt$|^quaerimus$|^quaerit$|^quaestio'),('dicunt','^dicunt$|^dicit$|^dicis$|^aiunt$|^asserunt$|^inquiunt$|^putant$|^arbitrantur$|^existimant$|^dicitur$'),('objicitur','^obiicitur$|^obicitur$|^objicitur$|^obiiciunt$|^obiicis$|^objicis$|^obiicitur$|^obiectio'),('respondeo','^respondeo$|^respondetur$|^respondemus$|^respondent$|^solutio$|^solvitur$'),('alii','^alii$|^aliqui$|^alios$|^aliis$')]
oc=collections.defaultdict(collections.Counter); occ=collections.defaultdict(collections.Counter)
for (k,w,col,ch) in S:
    for name,pat in OP:
        if re.search(pat,w.lower().replace('j','i') if name!='objicitur' else w.lower()) or re.search(pat,k):
            oc[name][(col or '')[:4]]+=1; occ[name][ch]+=1
with open(F+'CENSUS-OPPONENTS.tsv','w') as o:
    o.write('marker of an unnamed opinion\ttotal\tby chunk\tby column\n')
    for name,cc in oc.items(): o.write(f'{name}\t{sum(cc.values())}\t'+' '.join(f'{k}:{v}' for k,v in sorted(occ[name].items()))+'\t'+' '.join(f'{k}:{v}' for k,v in sorted(cc.items()))+'\n')
print({n:sum(c.values()) for n,c in oc.items()}, len(nm))
