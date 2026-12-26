# D3: NAMES.tsv: proper names of the patched slice (persons, peoples, places, divine names, titles of persons), every spelling with its columns.
import re,json,collections,sys
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d3')
from lib import fold
SD='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d3/sweep-data/'; F='/Users/wilsonpruitt/patrologia/translate/victorine-d3/'
toks=json.load(open(SD+'toks.json'))
G=[]
def add(kind,head,*pats):
    for p in pats: G.append((kind,head,re.compile('^(?:'+p+')$')))
P='person';PE='people';PL='place';DV='divine';OT='other'
add(DV,'Christus','Christ(?:us|um|i|o)','Jes(?:us|u|um)','Emmanuel(?:is|em)?','Redempt(?:or|oris|orem|ore)','Salvat(?:or|oris|orem|ori)','Mediat(?:or|oris|orem)','Paraclitus')
add(DV,'Antichristus','Antichrist(?:us|um|i)')
add(DV,'Deus/Dominus (capitalised as a name; not tabulated, see CENSUS-TERMS)','(?!x)x')
add(P,'Adam','Adam'); add(P,'Cain','Cain'); add(P,'Abel','Abel'); add(P,'Abraham','Abra(?:ham|hae)'); add(P,'Isaac','Isaac'); add(P,'Jacob','Jacob'); add(P,'Esau','Esau'); add(P,'Joseph','Joseph'); add(P,'Lia','Lia'); add(P,'Rachel','Rachel'); add(P,'Lot','Lot'); add(P,'Thamar','Thamar'); add(P,'Benjamin','Benjamin'); add(P,'Ismael','Ismael')
add(P,'Moyses','Moy(?:ses|si|sen|sem|se)'); add(P,'Pharao','Pharao(?:nis|ni|nem|nes)?'); add(P,'Balac','Balac'); add(P,'Balaam','Balaam'); add(P,'Beor','Beor'); add(P,'Phinees','Phinees'); add(P,'Gedeon','Gede(?:on|onis|one)'); add(P,'Melchisedech','Melchisedech')
add(P,'David','David','DAVID'); add(P,'Salomon','Salomon(?:is|em)?'); add(P,'Saul','Saulo'); add(P,'Amnon','Amnon'); add(P,'Eliab','Eliab'); add(P,'Isboseth','Isboseth'); add(P,'Achaz','Achaz'); add(P,'Elias','Eli(?:as|ae|a)'); add(P,'Jezabel','Jezabel|Jesabel'); add(P,'Job','Job'); add(P,'Joel','Joel'); add(P,'Isaias','Isai(?:as|am|a)'); add(P,'Jeremias','Jeremias'); add(P,'Iasub','Iasub'); add(P,'Psalmista','Psalmist(?:a|ae|am)')
add(P,'Maria','Mari(?:a|ae)'); add(P,'Martha','Martha'); add(P,'Lazarus','Lazarum'); add(P,'Joannes','Joann(?:es|is|em|e)','JOANNI'); add(P,'Paulus','Paul(?:us|i)'); add(P,'Petrus','Petr(?:us|um|i|o)'); add(P,'Simon','Simon'); add(P,'Simeon','Simeonis'); add(P,'Judas','Judas'); add(P,'Pilatus','Pilatus'); add(P,'Herodes','Herodi'); add(P,'Satan','Satan(?:as|a)','Satana')
add(P,'Hugo','HUGO','Hugon(?:is|e)'); add(P,'Ranulphus de Mauriaco','RANULPHO','Ranulphum','Mauriaco'); add(P,'Joannes Hispalensis','Hispalensium','Hispalensem'); add(P,'Jupiter','Jovi'); add(P,'Antiochus','Antiocho')
add(PE,'Judaei','Judae(?:i|is|o|os|orum|us)'); add(PE,'Israel','Israel'); add(PE,'Pharisaei','Pharisae(?:i|us)'); add(PE,'Aegyptii','Aegypti(?:os|us)'); add(PE,'Chaldaei','Chaldaeorum'); add(PE,'Graeci','Graec(?:a|is|o|orum|us)'); add(PE,'Romani','Romanos'); add(PE,'Latini','Latini'); add(PE,'Samaritani','Samaritan(?:a|us)'); add(PE,'Moabitae','Moabitarum'); add(PE,'Gabaonitae','Gabaonitarum'); add(PE,'Christiani','Christian(?:a|e|o|us)'); add(PE,'Pagani','Pagani'); add(PE,'Gentiles','Gentiles'); add(PE,'Hebraei','Hebraeo|Hebraeos')
add(PL,'Jerusalem','Jerusalem'); add(PL,'Sion','Sion'); add(PL,'Aegyptus','Aegypt(?:o|us)'); add(PL,'Babylon','Babylon(?:is|e|em)?'); add(PL,'Moab','Moab'); add(PL,'Jordanis','Jordan(?:is|em)'); add(PL,'Jericho','Jericho'); add(PL,'Galgala','Galgalam'); add(PL,'Setim','Setim'); add(PL,'Hermon','Hermon(?:ii|ium)?'); add(PL,'Libanus','Libani'); add(PL,'Judaea','Judaea'); add(PL,'Galilaea','Galilaea(?:e)?'); add(PL,'Capharnaum','Capharnaum'); add(PL,'Bethsaida','Bethsaida'); add(PL,'Corozaim','Corozaim'); add(PL,'Cana','Cana'); add(PL,'Emmaus','Emmaus'); add(PL,'Tyrus','Tyro'); add(PL,'Sidon','Sidone'); add(PL,'Ur','Ur'); add(PL,'Cyprus','Cypri'); add(PL,'Sion/Thau (Hebrew letter?)','Thau')
add(OT,'Scriptura (capitalised)','Scriptur(?:a|ae|am|arum|as|is)'); add(OT,'Evangelium','Evangeli(?:um|o)'); add(OT,'Testamentum','Testament(?:i|o)'); add(OT,'Ecclesia','Ecclesia'); add(OT,'Synagoga','Synagoga'); add(OT,'Apostolus','Apostolus'); add(OT,'Magister','Magister'); add(OT,'Decalogus','Decalogi'); add(OT,'Trinitas','Trinitas'); add(OT,'Virgo (Maria)','Virgin(?:e|em|is)'); add(OT,'Psalmi','PSALMOS')
cap=collections.defaultdict(lambda:[0,collections.Counter(),collections.Counter()])
unm=collections.Counter(); skip={'TIT','CAP','LIBER','TITULUS','PROLOGUS'}
for w,c in toks:
    if w=='¶': continue
    core=re.sub(r'^[\W_]+|[\W_]+$','',w)
    if not core or not core[0].isupper() or core in skip: continue
    for kind,head,rx in G:
        if rx.match(core): cap[(kind,head)][0]+=1; cap[(kind,head)][1][core]+=1; cap[(kind,head)][2][(c or '')[:4]]+=1; break
rows=sorted(cap.items(),key=lambda x:(x[0][0],-x[1][0]))
with open(F+'NAMES.tsv','w') as o:
    o.write('kind\theadword\toccurrences (capitalised forms, any position)\tspellings as printed in our file (form:count)\tcolumns (band letters dropped; column:count)\n')
    for (kind,head),(n,f,cc) in rows:
        if n==0: continue
        o.write(f"{kind}\t{head}\t{n}\t{' '.join(f'{k}:{v}' for k,v in f.most_common())}\t{' '.join(f'{k}:{v}' for k,v in sorted(cc.items()))}\n")
print(len(rows),sum(r[1][0] for r in rows))
