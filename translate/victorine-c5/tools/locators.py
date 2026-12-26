"""Citation corrections for 11082: finds each printed locator in the Latin near its column and writes rows into data/citation-corrections.json (--write)."""
import re,glob,json,sys
C=[('0190A','Eccle','Sir.18.1'),('0195A','Joan. III','John.1.3'),('0197A','Joan','1John'),('0320D','Gen. III','Gen.4.12'),('0323A','Psal. LXXI','Ps.135.4'),('0327C','Hebr. XII','Heb.11.1'),('0336D','Num. II','Num.11.29'),('0337B','Matth. II','Matt.11.11'),('0341C','Hebr. II','Heb.11.6'),('0344C','Gen. XVIII','Gen.28.20'),('0378A','I Cor. XXI','1Cor.2.14'),('0384A','Luc. III','Luke.2.52'),('0414A','II Reg. II','2Kgs.2.9'),('0434C','Luc. V','Luke.12.35'),('0481C','I Cor. I','1Cor.11.7'),('0481C','Gen. II','Gen.1.28'),('0487D','I Cor. XI','2Cor.11.2'),('0527D','Joan. XI','John.14.28'),('0535C','I Cor. XI','1Cor.12.31'),('0551B','Matth. XIX','Matt.9.2'),('0547D','Matth. I','?'),('0556D','Hebr. X','Heb.6.4-Heb.6.6'),('0566B','Ezech. XXXI','Sir.31.9'),('0568C','I Cor. II','1Cor.11.29'),('0579D','Psal','Ps.138.16'),('0592B','I Cor. VI','1Cor.7.33'),('0599A','Joan. IV','John.14.21'),('0604B','Sap. XV','Wis.9.15'),('0614B','Apoc. XX','Rev.1.7')]
T=[]; col=None
for f in sorted(glob.glob('src/latin/11082/0*.md')):
    s=open(f).read(); fm=s[:s.index('\n---\n',4)]; b=s[s.index('\n---\n',4)+5:]; m=re.search(r'colContext: "(\w+)"',fm); col=m[1] if m else col
    p=0
    for m in re.finditer(r'\[(\d{4}[A-D]?)\]|\[n: \(([^\]]*)\)\]',b):
        if m[1]: col=m[1]
        else: T.append((col,m[2],re.sub(r'\[[^\]]*\]|\*','',b[max(0,m.start()-170):m.start()]).replace('\n',' ')))
rows=[]
for c,d,k in C:
    h=[t for t in T if t[0]==c and t[1].startswith(d)]
    print(c,d,k,len(h),[(x[1],x[2][-110:]) for x in h])
    if len(h)>=1: rows.append((c,h[0],k))
SKIP={'0551B','0547D','0614B','0556D'}  # compound notes, or a second right one with the same words in the column
OUT=[]
for c,d,k in C:
    if c in SKIP: continue
    h=[t for t in T if t[0]==c and re.match(re.escape(d)+r'(?![IVXLC])',t[1])]
    if c in('0190A','0197A','0579D'): h=[t for t in T if t[0]==c and t[1].startswith(d)]
    assert len(h)==1,(c,d,len(h)); k={'1John':'1John.4.1'}.get(k,k)
    q=re.sub(r'\s+',' ',h[0][2]).strip().split(' '); q=' '.join(q[-7:])
    OUT.append(dict(idno='11082',column=c.lstrip('0').lower(),refDisplay=h[0][1],refKey=k,quote=q,note=f'Migne prints ({h[0][1]}); the locus is {k} (Vulgate numbering). Victorine C5, 2026-12-26.'))
print(len(OUT))
if '--write' in sys.argv:
    p='data/citation-corrections.json'; s=open(p).read(); d=json.loads(s); d['corrections']=[x for x in d['corrections'] if str(x['idno'])!='11082']+OUT
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n' if s.endswith('\n') else '')
