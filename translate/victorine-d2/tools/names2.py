# D2: NAMES.tsv from the patched slice. Gazetteer of stems (hand list from reading the capitalised forms), grouped by stem.
import re,json,collections,unicodedata,sys,html
SD='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d2/sweep-data/'
F='/Users/wilsonpruitt/patrologia/translate/victorine-d2/'
toks=json.load(open(SD+'toks.json'))
def fold(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    w=w.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); w=re.sub(r'[^a-z]','',w); return w.replace('ae','e').replace('oe','e')
# (kind, headword, regex over the printed capitalised form)
G=[]
def add(kind,head,*pats):
    for p in pats: G.append((kind,head,re.compile('^(?:'+p+')$')))
P='person';PE='people';PL='place';RV='river';DV='divine';OT='other'
add(DV,'Christus','Christ(?:us|um|i|o)','Jes(?:us|u|um)','Redempt(?:or|oris|orem|ore)','Salvat(?:or|oris|orem)','Conditor(?:is|i|em)?','Creator(?:is|i|em)?','Mediatoris')
add(DV,'Antichristus','Antichrist(?:us|um|i)')
add(P,'Adam','Adam','Adae')
add(P,'Eva','Eva','Evam','Evae')
add(P,'Cain','Cain'); add(P,'Abel','Abel'); add(P,'Seth','Seth'); add(P,'Enos','Enos'); add(P,'Henoch','Henoch')
add(P,'Noe','Noe'); add(P,'Sem','Sem'); add(P,'Cham','Cham'); add(P,'Japheth','Japheth','Japhet')
add(P,'Abraham','Abra(?:ham|hae|m)','ABRAHAM'); add(P,'Sara','Sara(?:m|e)?'); add(P,'Isaac','Isaac'); add(P,'Rebecca','Rebecc(?:a|ae|am)'); add(P,'Jacob','Jacob(?:um)?'); add(P,'Esau','Esau')
add(P,'Lot','Lot'); add(P,'Laban','Laban'); add(P,'Lia','Lia(?:m|e)?'); add(P,'Rachel','Rach(?:el|elem|eli)'); add(P,'Dina','Dina(?:e|m)?'); add(P,'Juda (patriarch)','Juda(?:e|m)?'); add(P,'Thamar','Thamar'); add(P,'Phares','Phares'); add(P,'Zara','Zaram')
add(P,'Joseph','Joseph'); add(P,'Benjamin','Benjamin'); add(P,'Ruben','Ruben'); add(P,'Gad','Gad'); add(P,'Aser','Aser'); add(P,'Dan','Dan'); add(P,'Zabulon','Zabulon'); add(P,'Nephthalim','Nephthalim'); add(P,'Issachar','Issachar'); add(P,'Manasses','Manass(?:e|es)'); add(P,'Ephraim','Ephraim')
add(P,'Moyses','Moy(?:ses|si|sen|sem|se)','MOYSEN'); add(P,'Aaron','Aaron'); add(P,'Josue','Josue','JOSUE'); add(P,'Nave','Nave'); add(P,'Beseleel','Beseleel'); add(P,'Oliab','Oliab'); add(P,'Achan','Achan'); add(P,'Eleazar','Eleazari'); add(P,'Pharao','Pharao(?:nis|ni|ne)?'); add(P,'Og','Og')
add(P,'Debora','Debora'); add(P,'Barach','Barach'); add(P,'Jahel','Jahel'); add(P,'Sisara','Sisar(?:a|am)'); add(P,'Gedeon','Gede(?:on|onis|one)'); add(P,'Abimelech','Abimelech'); add(P,'Jephte','Jephte'); add(P,'Samson','Sams(?:on|onis|one)'); add(P,'Othoniel','Othoniel'); add(P,'Aioth','Aioth'); add(P,'Samgar','Samgar'); add(P,'Joathan','Joathan'); add(P,'Ruth','Ruth','RUTH'); add(P,'Booz','Booz')
add(P,'Elcana','H?elcan(?:a|am)','Elcana','HELCANA'); add(P,'Anna','Ann(?:a|ae|am)'); add(P,'Phenenna','Phenenn(?:a|ae|am)'); add(P,'Heli','Heli(?:m)?'); add(P,'Ophni','Ophni'); add(P,'Phinees','Phinees'); add(P,'Samuel','Samuel(?:is|e|em)?'); add(P,'Ichabod','Ichabod'); add(P,'Eliu','Eliu'); add(P,'Saul','Saul(?:is|e|em)?'); add(P,'Cis','Cis'); add(P,'Abiel','Abiel')
add(P,'David','David','DAVID'); add(P,'Jonathas','Jonath(?:as|a|ae|am|an)'); add(P,'Goliath','Gol(?:ia|iae|iam|iath)'); add(P,'Abigail','Abigail'); add(P,'Nabal','Nabal'); add(P,'Michol','Michol'); add(P,'Abner','Abner'); add(P,'Asael','Asael'); add(P,'Joab','Joab'); add(P,'Isboseth','Isboseth'); add(P,'Remmon','Remmon'); add(P,'Rechab','Rechab'); add(P,'Baana','Baana'); add(P,'Hanon','Hanon'); add(P,'Achis','Achis'); add(P,'Ahiel','Ahiel'); add(P,'Absalon','Absalonis')
add(P,'Salomon','Salomon(?:is|i|em|e)?','SALOMON(?:E|EM)'); add(P,'Hiram','Hiram'); add(P,'Roboam','Roboam'); add(P,'Jeroboam','Jeroboam'); add(P,'Baasa','Baasa'); add(P,'Achab','Achab'); add(P,'Jezabel','Jezabel'); add(P,'Elias','Eli(?:as|ae|am|a)'); add(P,'Eliseus','Elis(?:eus|ei|eo|eum)'); add(P,'Giezi','Giezi'); add(P,'Naaman','Naaman'); add(P,'Benadab','Benada(?:b|d)'); add(P,'Hazael','Hazaelis'); add(P,'Jehu','Jehu'); add(P,'Joas','Joas'); add(P,'Josias','Josi(?:as|a)'); add(P,'Joachim','Joach(?:im|am)'); add(P,'Sedechias','Sedechi(?:as|ae|a)'); add(P,'Nabuzardan','Nabuzardan'); add(P,'Nabuchodonosor','Nabuchodonosor'); add(P,'Mathania','Mathania'); add(P,'Jechonias','Jechoniam')
add(P,'Esdras','Esdr(?:as|a|ae)','ESDRAE'); add(P,'Nehemias','Nehemias'); add(P,'Zorobabel','Zor(?:ob|ab)abel'); add(P,'Sanaballat','Sanaballat'); add(P,'Cyrus','Cy(?:rus|ri|ro)'); add(P,'Assuerus','Assuer(?:us|i|um)'); add(P,'Mardochaeus','Mardochae(?:us|i|um)'); add(P,'Esther','Esther','ESTHER'); add(P,'Vasthi','Vasthi'); add(P,'Aman','Aman'); add(P,'Bagathan','Bagathan'); add(P,'Thares','Thares'); add(P,'Jair','Jair'); add(P,'Semei','Semei'); add(P,'Edissa','Edissa(?:e)?'); add(P,'Mamucha','Mamucha')
add(P,'Tobias','Tobi(?:as|ae|am)','TOBIAE'); add(P,'Raguel','Ragu(?:el|elis|elem)'); add(P,'Raphael','Raphael'); add(P,'Asmodaeus','Asmodaeus'); add(P,'Ananias','Anani(?:as|ae)'); add(P,'Azarias','Azarias'); add(P,'Sennacherib','Sennacherib'); add(P,'Judith','Judith','JUDITH'); add(P,'Holophernes','Holopher(?:nes|nis|nem)'); add(P,'Achior','Achior'); add(P,'Ozias','Ozi(?:as|ae|am)'); add(P,'Arphaxat','Arphaxat'); add(P,'Eliachim','Eliachim'); add(P,'Charmi','Charmi'); add(P,'Antiochus','Antioch(?:us|i)'); add(P,'Mathathias','Mathathias'); add(P,'Alexander','Alexand(?:er|ri|rum)'); add(P,'Philippus (Macedo)','Philippi'); add(P,'Darius','Darium'); add(P,'Job','Job'); add(P,'Daniel','Daniel'); add(P,'Ezechiel','Ezechiel'); add(P,'Jeremias','Jerem(?:ias|iam|iae)'); add(P,'Isaias','Isai(?:as|am|a)','Isai'); add(P,'Habacuc','Habacuc'); add(P,'Jesse','Jesse'); add(P,'Osee','Osee'); add(P,'Raab','Raab'); add(P,'Melchisedech','Melchisedech')
add(P,'Maria','Mari(?:a|ae|am)'); add(P,'Martha','Mart(?:ha|hae|ham)'); add(P,'Lazarus','Lazar(?:us|i|um|o)'); add(P,'Joannes','Joann(?:es|is|em)','JOANNIS'); add(P,'Marcus','Marc(?:us|um|i)','MARCUM'); add(P,'Matthaeus','Matthae(?:us|um|i)','MATTHAEUM'); add(P,'Lucas','Lucam','LUCAM'); add(P,'Paulus','Paul(?:us|i)','PAULI'); add(P,'Petrus','Petr(?:us|um|i)'); add(P,'Jacobus','Jacob(?:us)'); add(P,'Simon','Simon(?:e)?'); add(P,'Thomas','Thomas'); add(P,'Bartholomaeus','Bartholomaeus'); add(P,'Andreas','Andreas'); add(P,'Philippus (apostle)','Philipp(?:us|um)'); add(P,'Judas','Judas'); add(P,'Zacharias','Zachari(?:as|ae)'); add(P,'Zachaeus','Zachae(?:us|o)'); add(P,'Jairus','Jair(?:us|o)'); add(P,'Herodes','Herod(?:es|is)'); add(P,'Barabbas','Barab?rabbam|Barabbam','Barrabbam'); add(P,'Cornelius','Corneli(?:us|i)'); add(P,'Stephanus','Stephanus'); add(P,'Satan','Satan(?:as|ae)'); add(P,'Simon Magus','Magus'); add(P,'Titus','Tit(?:um|o)'); add(P,'Vespasianus','Vespasian(?:um|o)'); add(P,'Octavianus','Octavi(?:i|ani)'); add(P,'Croesus','Croesi'); add(P,'Dionysius','Dionysius'); add(P,'Cyprianus','Cyprianus'); add(P,'Gregorius','Gregori(?:us|o|i)'); add(P,'Hieronymus','Hieronymus'); add(P,'Augustinus','Augustinus'); add(P,'Origenes','Origenes'); add(P,'Josephus','Josephus'); add(P,'Isidorus','Isidori'); add(P,'Ismael','Ismael'); add(P,'Rabbi','Rabbi')
add(PE,'Judaei','Judae(?:i|os|is|orum)','Judaic(?:us|um|i|ae|a|as|o)','Judaeus','Judaeo'); add(PE,'Israel','Israel(?:is|em)?','Israelit(?:ae|as|arum|a|ica|icae|icum|icus|ico|icas|ici)','Israelitic(?:as|um|a|us|o)'); add(PE,'Philisthaei','Philisth(?:iim|aei|inorum|aeis|aeum|aeos)','Philistaei','Philisth(?:ae|aeo)'); add(PE,'Pharisaei','Pharisae(?:i|us|os|orum|is)','Pharisae'); add(PE,'Samaritani','Samarit(?:ani|anos|anis|anorum|ana|anus|anam)'); add(PE,'Amalecitae','Amalecit(?:ae|a|am|as|arum|is)'); add(PE,'Ammonitae','Ammonit(?:arum|es)'); add(PE,'Madianitae','Madianit(?:ae|arum)'); add(PE,'Ismaelitae','Ismaelitae'); add(PE,'Gabaonitae','Gabaonit(?:ae|arum|as)'); add(PE,'Chananaei','Chananae(?:us|um|is|orum|a)'); add(PE,'Hebraei','Hebrae(?:i|a|ae|orum)'); add(PE,'Assyrii','Assyri(?:orum|is)'); add(PE,'Persae','Persarum','Persis'); add(PE,'Medi','Medorum','Medos'); add(PE,'Chaldaei','Chaldae(?:i|orum|is)'); add(PE,'Syri','Syri(?:i|s|orum|o|am|ae)','Syrorum','Syro','Syram','Syriam'); add(PE,'Allophyli','Allophyl(?:us|i|os|orum|is)'); add(PE,'Palaestini','Palaestini'); add(PE,'Romani','Roman(?:is|os|ae)','Romanos'); add(PE,'Graeci','Graeci|Graecorum'); add(PE,'Aethiopes','Aethiopibus'); add(PE,'Alexandrini','Alexandrinis'); add(PE,'Christiani','Christian(?:i|os|orum|um|am|o|itatis)'); add(PE,'Egaei','Egaei'); add(PE,'Jebusaei','Jebusae(?:us|um)'); add(PE,'Sareptani','Sareptan(?:a|am)'); add(PE,'Levitae','Levitae'); add(PE,'Berothitae','Berothitae'); add(PE,'Ephrathaeus','Ephrathaeus'); add(PE,'Nazarenus','Nazarenus'); add(PE,'Sunamitis','Sunamit(?:is|idis|idem)'); add(PE,'Azotii','Azotios'); add(PE,'Sidonii','Sidoniorum'); add(PE,'Ziphaei','Zip(?:hei|heis)'); add(PE,'Corinthii','Corinthios'); add(PE,'Asiani','Asianis|Achaicis')
add(PL,'Hierusalem','Hierusalem','Jerusalem','Hierosolym(?:is|am|orum)','Jerosolymam','Jerosolyma'); add(PL,'Jericho','Jericho','Jerico'); add(PL,'Sion','Sion'); add(PL,'Aegyptus','Aegypt(?:i|o|us|um|iorum|ium|ius)','Aegypus'); add(PL,'Babylon','Babylon(?:is|e|em|iam|ica|ium)?','BABYLONIS'); add(PL,'Sodoma','Sodom(?:a|is)'); add(PL,'Segor','Segor'); add(PL,'Ur','Ur'); add(PL,'Aran','Aran'); add(PL,'Sichem','Sichem'); add(PL,'Bethel','Bethel'); add(PL,'Dothain','Dothain'); add(PL,'Chanaan','Chanaan|Chanaam'); add(PL,'Galaad','Galaad'); add(PL,'Moab','Moab'); add(PL,'Ammon','Ammon'); add(PL,'Edom','Edom'); add(PL,'Sethim','Sethim'); add(PL,'Libanus','Liban(?:o|us)'); add(PL,'Hai','Hai'); add(PL,'Gabaon','Gabaon'); add(PL,'Gabaa','Gabaa'); add(PL,'Gelboe','Gelboe'); add(PL,'Hebron','Hebron'); add(PL,'Rabath','Rabath'); add(PL,'Carith','Carith'); add(PL,'Samaria','Samari(?:a|am|ae)'); add(PL,'Tyrus','Ty(?:ri|rus|ro)'); add(PL,'Sidon','Sidon(?:is|em)?'); add(PL,'Syria','Syri(?:a|ae)'); add(PL,'Judaea','Judae(?:a|am|ae)'); add(PL,'Galilaea','Galilae(?:a|ae|am)'); add(PL,'Cana','Cana'); add(PL,'Capharnaum','Capharnaum'); add(PL,'Decapolis','Decapol(?:is|im|i|eos)'); add(PL,'Bethsaida','Bethsaida'); add(PL,'Sichar','Sichar'); add(PL,'Siloe','Siloe'); add(PL,'Ninive','Ninive'); add(PL,'Cilicia','Cilici(?:a|ae|um)'); add(PL,'Sobal','Sobal'); add(PL,'Bethulia','Bethuli(?:a|am)'); add(PL,'Ragau','Ragau'); add(PL,'Rages','Rages'); add(PL,'Damascus','Damasco'); add(PL,'Carmelus','Carmelo'); add(PL,'Cedar','Cedar'); add(PL,'Esdrelon','Esdrelon'); add(PL,'Mesopotamia','Mesopotami(?:a|ae)'); add(PL,'Libya','Liby(?:a|ae)'); add(PL,'India','India|Indiae|Indis'); add(PL,'Aethiopia','Aethiopi(?:am|ae)'); add(PL,'Armenia','Armeni(?:ae|a)'); add(PL,'Susa','Susis'); add(PL,'Emath','Emath'); add(PL,'Reblatha','Reblatha'); add(PL,'Aphec','Aphec'); add(PL,'Azotus','Azot(?:us|um)'); add(PL,'Geth','Geth'); add(PL,'Bethsames','Bethsames'); add(PL,'Seor','Seor'); add(PL,'Bechorath','Bechorath'); add(PL,'Jemini','Jemini'); add(PL,'Jabes','Jabe(?:s)?'); add(PL,'Sicelech','Sicelech'); add(PL,'Baalsalisa','Baalsalisa'); add(PL,'Ramatha','Ramatha(?:imsophim)?','Ramathaimsophim'); add(PL,'Machmas','Machmas'); add(PL,'Sareth','Sareth'); add(PL,'Aphia','Aphia'); add(PL,'Suph','Suph'); add(PL,'Gaza','Gaza(?:e)?'); add(PL,'Ascalon','Ascalon'); add(PL,'Accaron','Accaron'); add(PL,'Caesarea','Caesarea'); add(PL,'Joppe','Joppen'); add(PL,'Philadelphia','Philadelphia'); add(PL,'Calvaria','Calvariae'); add(PL,'Cethim','Cethim'); add(PL,'Macedonia','Macedo','Graecia'); add(PL,'Melothi','Melothi'); add(PL,'Angae','Angae'); add(PL,'Tharsis','Tharsis'); add(PL,'Oreb','Oreb'); add(PL,'Cison','Cison'); add(PL,'Segoth','Segoth'); add(PL,'Abiram','Abiram')
add(RV,'Jordanis','Jordan(?:is|e|em|icam)'); add(RV,'Euphrates','Euphratem'); add(RV,'Tigris','Tigris'); add(OT,'Mare Rubrum','Rubrum|Rubro')
add(OT,'Mariae canticum','Canticum'); add(P,'Naas','Naas'); add(P,'Saphat','Saphat'); add(DV,'Dagon (idol)','Dagon'); add(DV,'Baal (idol)','Baal'); add(OT,'Cherubim','Cherubim'); add(OT,'Hebraice','Hebraice')
def key(w): return w
rows=collections.OrderedDict()
cap=collections.defaultdict(lambda:[0,collections.Counter(),[]])   # (kind,head) -> count, forms, occurrences
unmatched=collections.Counter()
for idx,(w,c) in enumerate(toks):
    if w=='¶': continue
    core=re.sub(r'^[\W_]+|[\W_]+$','',w)
    if not core or not core[0].isupper(): continue
    for kind,head,rx in G:
        if rx.match(core):
            e=cap[(kind,head)]; e[0]+=1; e[1][core]+=1; e[2].append((idx,c)); break
    else: unmatched[core]+=1
json.dump({'unmatched':unmatched},open(SD+'names-unmatched.json','w'))
# glosses: whole clause (to the next full stop, at most 60 words) around every interpretat* word, attached to every name inside it;
# plus 'Name, id est / dictus est / dicitur / vocatur ...' within 3 words of a name.
ws=[t[0] for t in toks]
INT=re.compile(r'^(interpretatur|interpretantur|interpretatio|interpretatione|interpretationem)\W*$',re.I)
OTH=re.compile(r'^(dicitur|dictus|dicta|vocatur|vocabitur|vocavit|vocata|vocabulum|nominatur|nominatus)\W*$',re.I)
where={}   # token index -> (kind,head)
for k,(kind,head,rx) in enumerate(G): pass
occ_by_idx={}
for (kind,head),(n,forms,occ) in cap.items():
    for i,c in occ: occ_by_idx[i]=(kind,head,c)
gl=collections.defaultdict(list); seen=set()
def clause(i):
    a=i
    while a>0 and ws[a-1]!='¶' and not re.search(r'[.]$',ws[a-1]) and i-a<40: a-=1
    b=i
    while b<len(ws)-1 and ws[b]!='¶' and not re.search(r'[.]$',ws[b]) and b-i<20: b+=1
    return a,b
for i,w in enumerate(ws):
    if w=='¶': continue
    isint=bool(INT.match(w)); isoth=False
    if not isint and OTH.match(w):
        # a name within 4 tokens before, or the word 'nomen' before
        if any(j in occ_by_idx for j in range(max(0,i-4),i)) or any(re.match(r'^nomen',ws[j]) for j in range(max(0,i-3),i)): isoth=True
    if not isint and w.lower().strip(',;')=='id' and i+1<len(ws) and ws[i+1].startswith('est') and any(j in occ_by_idx for j in range(max(0,i-2),i)): isoth=True
    if not(isint or isoth): continue
    a,b=clause(i)
    key=(a,b)
    if key in seen: continue
    seen.add(key)
    text=' '.join(x for x in ws[a:b+1] if x!='¶')
    names={occ_by_idx[j][:2] for j in range(max(0,a-1),b+1) if j in occ_by_idx}
    col=toks[i][1]
    for nm in names: gl[nm].append(f"{col}: {text}")
out=[]
def stem(f):
    f=fold(f)
    for e in ('ibus','orum','arum','ae','am','as','is','os','um','em','us','i','o','a','e','s','m'):
        if f.endswith(e) and len(f)-len(e)>=3: return f[:-len(e)]
    return f
for (kind,head),(n,forms,occ) in sorted(cap.items(),key=lambda x:(x[0][0],x[0][1])):
    cols=sorted({c[:4].lstrip('0') for i,c in occ},key=int)
    stems=collections.Counter()
    for f,k in forms.items(): stems[stem(f)]+=k
    var='; '.join(f'{s}({k})' for s,k in stems.most_common()) if len(stems)>1 else ''
    out.append((kind,head,n,'; '.join(f'{f}:{k}' for f,k in forms.most_common()),var,' '.join(cols),' || '.join(gl.get((kind,head),[]))))
with open(F+'NAMES-raw.tsv','w') as o:
    o.write('kind\theadword\tcount\tforms as printed in our file (form:count)\tspelling stems if more than one\tcolumns\tthe author\'s gloss of the name, our Latin (column: clause)\n')
    for r in out: o.write('\t'.join(map(str,r))+'\n')
print(len(out),sum(r[2] for r in out),sum(1 for r in out if r[6]))
