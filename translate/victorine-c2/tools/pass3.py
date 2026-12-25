"""Stint patches for 11091 (P3 rows), applied after the others; TEI row + exact replacement in the chunk."""
import json,re,glob,xml.dom.minidom
R='/Users/wilsonpruitt/patrologia/'; TP=R+'data/tei-patches/11091.json'
d=json.load(open(TP)); base=[p for p in d['patches'] if not p['why'].startswith('PASS3')]
cur=open(R+'sources/pl/tei/11091.xml').read()
for p in base: assert cur.count(p['find'])==1,p['col']; cur=cur.replace(p['find'],p['replace'])
N=[('0074A','sapientiam, falsum erit.\nDeum in omni bono','sapientiam, falsum erit\nDeum in omni bono','falsum erit. Deum in omni bono','falsum erit Deum in omni bono','no stop at the line end on b54 (S59)'),
('0074C','dicunt. Solus Spiritus','dicunt: Solus Spiritus','dicunt. Solus Spiritus','dicunt: Solus Spiritus','colon on b54, upper point worn (S59)'),
('0081C','diceret Lucifer; <hi>Ascendam','diceret Lucifer: <hi>Ascendam','diceret Lucifer; *Ascendam','diceret Lucifer: *Ascendam','colon on b54 (S59)'),
('0082D','Deinde formatis\n<pb n="0083A"/>','Deinde formati,\n<pb n="0083A"/>','Deinde formatis [0083A]','Deinde formati, [0083A]','b54 formati,; 1879 and 10943 formati (S60)'),
('0089C','gurgiti, parlim','gurgiti, partim','gurgiti, parlim','gurgiti, partim','worn italic t on b54 (S60)'),
('0110B','<hi>iris qui','<hi>ilis qui','*iris qui','*ilis qui','b54: broken l, seen by the coordinator; 1879 ilis (S62)'),
('0112D','non faciat (Amos, III)</hi>','non faciat <note>(Amos, III)</note></hi>','non faciat (Amos, III)*','non faciat [n: (Amos, III)]*','locator, as every other (S62)'),
('0130D','ex lib V De\nunico','ex lib. V De\nunico','ex lib V De unico','ex lib. V De unico','stop on b54 (S63)')]
rows=[]
for c,a,b,ca,cb,w in N:
    assert cur.count(a)==1,(c,cur.count(a)); cur=cur.replace(a,b)
    rows.append(dict(work=base[0]['work'],col=c,find=a,replace=b,why='PASS3 PLATE '+w))
    h=[f for f in glob.glob(R+'src/latin/11091/0*.md') if ca in open(f).read()]
    if len(h)==1: t=open(h[0]).read(); assert t.count(ca)==1; open(h[0],'w').write(t.replace(ca,cb)); print(c,h[0][-7:])
    else: print(c,'chunk?',len(h))
xml.dom.minidom.parseString(cur.encode()); d['patches']=base+rows
json.dump(d,open(TP,'w'),indent=4,ensure_ascii=False); print(len(d['patches']))
