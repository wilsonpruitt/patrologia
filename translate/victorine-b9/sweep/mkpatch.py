import json,re,sys
ROOT='/Users/wilsonpruitt/patrologia/'
s=open(ROOT+'sources/pl/tei/11087.xml',encoding='utf8').read()
P=[]
def add(col,find,rep,why):
    n=s.count(find)
    if n!=1: sys.exit(f'FIND x{n}: {find[:70]!r}')
    P.append(dict(work='11087 Hugh of St Victor, Eruditionis didascalicae libri septem (PL 176)',col=col,find=find,replace=rep,why=why))
H=lambda t:'<foreign xml:lang="hebrew">'+t+'</foreign>'
# 1 title block
add('0740D','<div1>\n        <head>LIBER PRIMUS - DE STUDIO LEGENDI</head>',
 '<div1>\n        <head>ERUDITIONIS DIDASCALICAE LIBRI SEPTEM</head>\n</div1>\n<div1>\n<pb n="0740D"/>\n        <head>LIBER PRIMUS - DE STUDIO LEGENDI</head>',
 'PLATE p739/740 (b54, bottom of col 740, below the double rule that ends 11084): the work title ERUDITIONIS DIDASCALICAE / LIBRI SEPTEM, a short rule, then LIBER PRIMUS, - DE STUDIO LEGENDI, and "Cujus haec sunt capitula:" with the capitula run in. The TEI starts at LIBER PRIMUS and has no title. Title is a section head of its own (one plain head: the plate sets it on two lines, ERUDITIONIS DIDASCALICAE / LIBRI SEPTEM, joined as 11084 joins its title). The anchor 0740D is the band the block stands in at the foot of col 740.')
# 2 Hebrew
heb=[
('0778D','Hebraei  , <hi>thorath</hi>','Hebraei '+H('תורה')+', <hi>thorath</hi>'),
('0778D','est  , bresith, qui','est '+H('בראשית')+', bresith, qui'),
('0779A','<pb n="0779A"/>,\n <hi>Hellesmoth,</hi>','<pb n="0779A"/>'+H('ואלה שמות')+', <hi>Hellesmoth,</hi>'),
('0779A','tertius \n vajetra, qui','tertius '+H('ויקרא')+' vajetra, qui'),
('0779A','quartus   <hi>Vajedaber,</hi>','quartus '+H('וידבר')+' <hi>Vajedaber,</hi>'),
('0779A','quintus   <hi>Adabarim,</hi>','quintus '+H('אלה הדברים')+' <hi>Adabarim,</hi>'),
('0779A','Primum   <hi>Josue bennun,</hi>','Primum '+H('יהושע בן נון')+' <hi>Josue bennun,</hi>'),
('0779A','secundum   <hi>Sophtim,</hi>','secundum '+H('שפטים')+', <hi>Sophtim,</hi>'),
('0779A','octavum   <hi>Thareasra,</hi>','octavum '+H('תרי עשר')+' <hi>Thareasra,</hi>'),
('0779A','tertius   <hi>Masloth,</hi>','tertius '+H('משלי')+' <hi>Masloth,</hi>'),
('0779B','quartus   <hi>Coelech,</hi>','quartus '+H('קהלת')+' <hi>Coelech,</hi>'),
('0779B','quintus,  , <hi>Sira Sirim,</hi>','quintus, '+H('שיר השירים')+', <hi>Sira Sirim,</hi>'),
('0779B','septimus ,\n <hi>dabra iamin,</hi>','septimus '+H('דברי הימים')+', <hi>dabra iamin,</hi>'),
('0780C','sunt,   <hi>caph,   mem,   nun, \n phe,   sade.</hi>','sunt, '+H('כ')+' <hi>caph,</hi> '+H('ם')+' <hi>mem,</hi> '+H('נ')+' <hi>nun,</hi> '+H('פ')+' <hi>phe,</hi> '+H('צ')+' <hi>sade.</hi>'),
('0780D','Samuel, \n <hi>Malachim,   dabre iamin,</hi>','Samuel, '+H('מלכים')+' <hi>Malachim,</hi> '+H('דברי הימים')+', <hi>dabre iamin,</hi>'),
('0780D','cum   <hi>cynoth,</hi> id est','cum '+H('קינות')+' <hi>cynoth,</hi> id est'),
('0782A','Hebraei  <hi>Josue, \n   bennum,</hi> dicunt','Hebraei '+H('יהושע')+' <hi>Josue,</hi> '+H('בן נון')+' <hi>bennum,</hi> dicunt'),
('0782B','utrumque.   <hi>malach</hi> Hebraice','utrumque. '+H('מלך')+' <hi>malach</hi> Hebraice'),
('0782B','dictus est   <hi>malachim,</hi> pro','dictus est '+H('מלכים')+' <hi>malachim,</hi> pro'),
('0782D','Hebraice  , <hi>nabla,</hi>','Hebraice '+H('נבלא')+', <hi>nabla,</hi>'),
('0783A','docet:  , <hi>Idida,</hi>','docet: '+H('ידידה')+', <hi>Idida,</hi>'),
('0783A','Dominus;  , <hi>Coeleth,</hi>','Dominus; '+H('קהלת')+', <hi>Coeleth,</hi>'),
('0783A','quod Hebraice  , <hi>Massoth,</hi>','quod Hebraice '+H('משל')+', <hi>Massoth,</hi>'),
('0783B','Secundum quod Hebraice  , <hi>Coeleth,</hi>','Secundum quod Hebraice '+H('קהלת')+', <hi>Coeleth,</hi>'),
('0783B','Tertium ,\n <hi>Sira Sirim,</hi>','Tertium '+H('שיר השירים')+', <hi>Sira Sirim,</hi>'),
('0783D','dicitur  , <hi>Dabreiamin,</hi>','dicitur '+H('דברי הימים')+', <hi>Dabreiamin,</hi>'),
]
for col,f,r in heb:
    add(col,f,r,'PLATE (b54, read at 4x): the plate sets the Hebrew word before its transliteration, unpointed, as printed; the TEI dropped every Hebrew word and left a gap ("  ," or three spaces). Restored as printed; a worn or doubtful glyph is flagged in FLAGS.tsv and SETUP.md.')
# 3 letter fixes
add('0761B','materia, luto, latore, lapide','materia, luto, latere, lapide','PLATE (b54 p381, zoomed): "luto, latere, lapide, ligno" (building materials: mud, brick, stone); the TEI has latore, a non-word here, a digitization slip.')
add('0762B','bu <hi>t</hi> yrum','butyrum','PLATE (b54): the word is printed butyrum; the TEI split it into bu / italic t / yrum (a font change on one letter in the digitization).')
add('0793D','saltus oberans','saltus oberrans','PLATE (b54, zoomed): "ober-|rans" across the line break (oberrans, as u0176 also reads); the TEI lost one r.')
add('0795D','ad affiictionem','ad afflictionem','PLATE (b54): afflictionem; the TEI has a doubled i (ffi to ffii), a digitization slip.')
add('0796B','Lectionem esse incipientum, opus','Lectionem esse incipientium, opus','PLATE (b54, zoomed): CAP. VIII head prints incipientium (as the capitula list does).')
add('0808C','sed cum sensu, ut dictum est,','sed cum in sensu, ut dictum est,','PLATE (b54): "sed cum in sensu, ut dictum est, multa inveniantur contraria"; the TEI omits "in" (u0176 and g05 read it too).')
add('0810C','creditur Zoroastros','creditur Zoroastres','PLATE (b54, zoomed): the final syllable is a worn e (like the e of "rex" below); u0176 and g05 read Zoroastres.')
add('0818D','soli Deo posibilia','soli Deo possibilia','PLATE (b54): "pos-|sibilia" across the line; the TEI dropped one s.')
# 4 Book VII
add('0811','<head>LIBER SEPTIMUS</head>\n\n<div2>\n          <head>[CAPITULA]</head>\n<pb n="0811"/>\n<p>Hunc in Didascalico','<head>LIBER SEPTIMUS</head>\n\n<div2>\n<p>Hunc in Didascalico',
 'PLATE p811/812 (b54): below a rule across both columns the plate heads this book only "LIBER SEPTIMUS." (no "De tribus diebus" title), then in roman type the editor\'s sentence "Hunc in Didascalico non comperi ... Haec sunt capitula :" and the capitula I-XXVII run in. The TEI has an invented head [CAPITULA] (not on the plate) and a stray bare <pb n="0811"/> inside the block (the anchors 0811C and 0811D that follow are right). Both dropped; words untouched.')
# 5 head/pb order at column starts
for col in ['0768A','0782A','0797A','0799A','0833A','0835A']:
    pbs='<pb n="'+col+'"/>'
    assert s.count(pbs)==1,col
    j=s.index(pbs); k=s.rfind('<head',0,j); e=s.index('</head>',k)+7
    assert s[e:j].strip()=='',(col,repr(s[e:j]))
    g=s[k:j+len(pbs)]
    add(col,g,pbs+'\n'+s[k:e],'PLATE (b54): this chapter head is the first line of column '+col[:4]+' (band A); the TEI sets the column anchor after the head, so the head would fall in the previous column. Anchor moved before the head; no words touched.')
json.dump(dict(note='Corrections to the Corpus Corporum TEI for 11087 (Hugh of St Victor, Eruditionis didascalicae, PL 176), applied by chunk-work.mjs BEFORE the transform. 2026-12-25 Victorine bundle setup (translate/victorine-b9/SETUP.md): (1) the work title block from the plate (b54), (2) ~32 Hebrew words/letters the TEI dropped, restored as printed, (3) nine letter-level digitization slips, (4) Book VII head, (5) six column-start heads moved after their anchor. Where b54 itself prints a fault (Qnam 0772C, sensnum, claruissset, oncupiscentia, numurus, arithemeticam, Qnae, simitudinem, laborinutilis, moralitatis pen stroke, divinum lectorum, requaeritur, scructator, honoruscopa, tra-cones, Scripturarum 0822D, the doubled sentence 0823D, Pater quod 0826C, oportet confiteamur, veli retribui, voleat) the Migne reading stays; see translate/victorine-b9/ISSUES.tsv and SETUP.md. Reprint-only variants are not patched.',patches=P),open(ROOT+'data/tei-patches/11087.json','w'),ensure_ascii=False,indent=4)
print(len(P),'patches written')
