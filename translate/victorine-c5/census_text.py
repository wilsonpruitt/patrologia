# CENSUS: negatives per chunk, term table by column, named authorities, unnamed opinions, from the FINAL chunks.
import re,collections,sys,os
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
from lib import *
S=[(k,w,(c or '0173'),ch) for (k,w,c,ch) in our_stream()]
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
T=[('sacramentum','^sacrament'),('signum','^sign(?:um|i|o|a|orum|is|e)$'),('similitudo','^similitud'),('institutio','^institu(?:t|e)'),('sanctificatio','^sanctificat'),('dispensatio','^dispens'),('remedium','^remedi'),('observantia','^observant'),('elementum','^element'),('species','^speci(?:es|ei|ebus|erum|em|e)$'),
('conditio','^condition|^condit(?:io|ione)$'),('creatio','^creati'),('restauratio','^restaurat'),('reparatio','^reparat'),('primordialis','^primordial'),
('beneplacitum','^beneplacit'),('permissio','^permissi'),('praeceptio','^precepti(?:o|onis|one|onem)$'),('prohibitio','^prohibiti'),
('potentia','^potenti(?:a|am|ae|is)$'),('potestas','^potest(?:as|atis|atem|ate|ates)$'),('virtus','^virtu(?:s|t)'),('facultas','^facultas|^facultat'),
('arbitrium','^arbitri'),('justitia','^iustiti'),('appetitus','^appetit'),('affectus','^affect(?:us|um|u|ui|ibus|uum)$'),('concupiscentia','^concupisc'),('ignorantia','^ignorant'),('vitium','^viti(?:um|i|o|a|orum|is|s)$'),('culpa','^culp(?:a|ae|am)$'),('poena','^pen(?:a|ae|am|is|arum)$'),('reatus','^reat'),
('fides','^fid(?:es|ei|em|e)$'),('cognitio','^cognition'),('persona','^person(?:a|ae|am|as|arum|is)$'),('natura','^natur(?:a|ae|am|is|arum)$'),('substantia','^substanti'),('assumptus','^assumpt'),
('ecclesia','^eclesi|^ecclesi'),('participatio','^participat'),
('conjugium','^coniugi'),('matrimonium','^matrimoni'),('nuptiae','^nupti'),('consensus','^consens'),('societas','^societ'),('desponsatio','^desponsat|^sponsal'),('votum','^vot(?:um|i|o|a|orum|is)$'),('promissio','^promissi'),
('timor','^timor'),('amor','^amor'),('dilectio','^dilecti'),('charitas','^car(?:it|itas)|^charit'),('compunctio','^compunct'),('poenitentia','^penitenti'),('confessio','^confessi'),('satisfactio','^satisfact'),('remissio','^remissi'),('claves','^clav(?:es|ium|ibus|is|em)$')]
PH=[('res sacramenti',['res sacramenti','rei sacramenti','rem sacramenti','re sacramenti']),('virtus sacramenti',['virtus sacramenti','virtutem sacramenti','virtute sacramenti','virtutis sacramenti']),('causa primordialis',['causa primordialis','causae primordiales','causas primordiales','causis primordialibus','causarum primordialium','causis primordialibus']),('liberum arbitrium',['liberum arbitrium','liberi arbitrii','libero arbitrio','libertas arbitrii']),('homo assumptus',['homo assumptus','hominem assumptum','homine assumpto','hominis assumpti']),('corpus Christi',['corpus christi','corporis christi','corpore christi','corpori christi']),('opus restaurationis',['opus restaurationis','opera restaurationis','operum restaurationis']),('opus conditionis',['opus conditionis','opera conditionis','operum conditionis'])]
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
