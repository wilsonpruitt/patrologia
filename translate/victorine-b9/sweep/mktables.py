#!/usr/bin/env python3
# Writes CHUNKS.tsv STINTS.tsv FLAGS.tsv FLAGS-S34..S40.tsv PAGE-MAP.tsv FOOT-INVENTORY.tsv for B18 (11087). Run from repo root.
import json,csv,re,glob,os
R='/Users/wilsonpruitt/patrologia/'; F=R+'translate/victorine-b9/'
m=json.load(open(R+'src/latin/11087/manifest.json'))
BK=[('0740D','I'),('0752A','II'),('0766A','III'),('0778A','IV'),('0790A','V'),('0799A','VI'),('0811','VII')]
def book(c):
    c=c if len(c)==5 else c+'A'
    b='I'
    for s,n in BK:
        if c>=(s if len(s)==5 else s+'A'): b=n
    return b
ch=[]
for c in m['chunks']:
    t=open(R+f"src/latin/11087/{c['chunk']:04d}.md",encoding='utf-8').read().split('---',2)[2]
    body=re.sub(r'\[\d{4}[A-D]?\]','',t); body=re.sub(r'^#+ .*$','',body,flags=re.M); body=' '.join(body.split())
    wl=body.split()
    b1,b2=book(c['colFirst']),book(c['colLast'])
    ch.append(dict(id=f"{c['chunk']:04d}",book=b1 if b1==b2 else b1+'-'+b2,cols=f"{c['colFirst']}-{c['colLast']}",words=c['words'],notes=c['noteCount'],first=' '.join(wl[:6]),last=' '.join(wl[-6:]),heads=c['heads']))
with open(F+'CHUNKS.tsv','w') as o:
    o.write('chunk\tbook\tcols\twords\tnotes\tfirst_words\tlast_words\tfirst_head\tlast_head\tchunker_target\n')
    for c in ch: o.write(f"{c['id']}\t{c['book']}\t{c['cols']}\t{c['words']}\t{c['notes']}\t{c['first']}\t{c['last']}\t{c['heads'][0][:60]}\t{c['heads'][-1][:60]}\t1290\n")
ST=[('S34',0,4,'Book I (all) and Book II Caps. I-X'),
('S35',5,9,'Book II Caps. XI-XXVII, Book III Caps. I-IX (arts, authors, names table)'),
('S36',10,14,'Book III Caps. X-XV, Book IV Caps. I-XIV (canon lists, Hebrew letters, Fathers, councils: totals to be added up)'),
('S37',15,19,'Book IV Cap. XV, Book V (all), Book VI Caps. I-III'),
('S38',20,23,'Book VI Caps. IV-XV (allegoria, tropologia, littera, sensus, sententia; divisions of philosophy, arts, mechanical arts 809C-810D; magic), Book VII opens (0811)'),
('S39',24,28,'Book VII Caps. III-XVIII'),
('S40',29,34,'Book VII Caps. XIX-XXVII, ends 0838D')]
words={c['id']:c['words'] for c in ch}
def cutnote(s,a,b):
    n=ch[b]['heads'][-1][:50]; nx=ch[b+1]['heads'][0][:50] if b+1<len(ch) else 'end of work'
    t=f"cut between chunks {b:04d}|{b+1:04d} (last head {n} / next head {nx}); no chunk ends on a bare head (endcheck.py)"
    if s=='S38': t+='. 4,729 words: 271 under the 5,000 floor; the only way to keep every stint at a chapter/chunk cut and the other six inside 5,000-6,500'
    return t
with open(F+'STINTS.tsv','w') as o:
    o.write('stint\tchunks\tbooks_content\tcols\twords\tcut_note\n')
    for s,a,b,bk in ST:
        ids=[f"{i:04d}" for i in range(a,b+1)]
        cols=ch[a]['cols'].split('-')[0]+'-'+ch[b]['cols'].split('-')[1]
        o.write(f"{s}\t{ids[0]}-{ids[-1]}\t{bk}\t{cols}\t{sum(words[i] for i in ids)}\t{cutnote(s,a,b)}\n")
# flags
fr=list(csv.DictReader(open(R+'raw/scans/victorine-b9/sweep-data/flags-raw.tsv'),delimiter='\t'))
cr=[(c['id'],c['cols'].split('-')[0]) for c in ch]
def chunk_of(col):
    col=col if len(col)==5 else col+'A'
    last=cr[0][0]
    for i,s in cr:
        if (s if len(s)==5 else s+'A')<=col: last=i
    return last
patched={'latore','yrum,','bu','oberans','affiictionem','incipientum','Zoroastros','posibilia','cum'}
crux={'sensnum','claruissset','oncupiscentia','numurus','arithemeticam','Qnae','simitudinem','laborinutilis','requaeritur','scructator','Chal','honoruscopa','tracones','Qnam'}
rows=[]
for r in fr:
    tei=r['tei'].rstrip(',.;:')
    b54eq=r['b54'].endswith('(=)')
    if tei in crux or (tei=='Chal'):
        v='CRUX: plate prints it (b54 viewed)'; op=True
    elif r['id'] in ('F129','F134','F135','F305','F317','F322','F383') or (tei in patched and r['type']=='letters' and not b54eq):
        v='PATCHED (TEI fault, plate prints the corrected form; see tei-patches/11087.json)'; op=False
    elif b54eq: v='ours = b54 plate on the strip viewed; reprint difference is OCR noise or a reprint variant (not patched)'; op=False
    else: v='ours = b54 plate on the strip viewed; OCR noise, hyphen or line-break fragment'; op=False
    rows.append((r,chunk_of(r['col']),v,op))
hdr='id\tcol\tchunk\ttype\tours(TEI)\talt\tu0176\tg05\tu176\tb54\tverdict\tviewed_on_image\n'
def line(r,c,v): return '\t'.join([r['id'],r['col'],c,r['type'],r['tei'],r['alt'],r['u0176'],r['g05'],r['u176'],r['b54'],v,'yes (b54 strip)'])+'\n'
with open(F+'FLAGS.tsv','w') as o:
    o.write(hdr)
    for r,c,v,op in rows: o.write(line(r,c,v))
sc={s:(a,b) for s,a,b,_ in ST}
iss=[l.rstrip('\n').split('\t') for l in open(F+'ISSUES.tsv')]
cx=[i for i in iss if i[0] in ('X1','X2','X3','X4','X5','X6','X7','X8','X9','X10','X11','X12','X13','X14','X15','X16','X19','X20','X30','X31','L1')]
cx+= [['X26','0766B','crux','Chal','Chal','plate prints "Chal" (reader ink adds daei in the margin); TEI wraps 766B-C in a LACUNA tag, text matches the plate'],['X27','0772C','crux','Qnam','Qnam','plate prints Qnam; Migne own'],['X28','0790A','crux','requaeritur','requaeritur','plate prints it'],['X29','0774C','crux','scructator','scructator','plate prints it']]
for s,(a,b) in sc.items():
    with open(F+f'FLAGS-{s}.tsv','w') as o:
        o.write(hdr)
        for r,c,v,op in rows:
            if op and a<=int(c)<=b: o.write(line(r,c,v))
        o.write('# eye-pass cruxes (b54 prints the fault; not patched) in this stint:\n')
        for i in cx:
            if a<=int(chunk_of(i[1].split(',')[0].split('-')[0]))<=b: o.write('#'+'\t'.join(i[:6])+'\n')
print(len(rows),sum(1 for x in rows if x[3]))
# page map
with open(F+'PAGE-MAP.tsv','w') as o:
    o.write('col_odd\tcols\tb54_pdf_page\tnote\n')
    for p in range(370,420):
        co=2*p-1
        n=''
        if p==370: n='title; Book I opens at 740D (first plate col 739/740 carries the end of the preceding work)'
        if p==385: n='foot note key (7*) 770C'
        if p==406: n='Book VII, LIBER SEPTIMUS 811'
        if p==419: n='work ends 838D'
        o.write(f'{co}\t{co}/{co+1}\t{p}\t{n}\n')
with open(F+'FOOT-INVENTORY.tsv','w') as o:
    o.write('page_cols\tfoot_notes\tother_marginalia\n')
    o.write('769/770\t(7*) Capituli hujus partem priorem ... Mabillonius Veterum Analectorum editionis novae, pag. 132, ex ms. codice monasterii S. Taurini apud Ebroicas (key at CAP. VIII, 770C; recovered to data/plate-notes/11087.tsv)\t-\n')
    o.write('all other pages 739-838\tnone\tprinter signatures at feet of 746, 777/778, 809/810; a reader pencil strike-through of a doubled sentence at 823D; reader ink "daei" after "Chal" 766B\n')
