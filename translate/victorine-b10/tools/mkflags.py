import re,glob,json,csv,collections
R='/Users/wilsonpruitt/patrologia/';F=R+'translate/victorine-b10/'
m=json.load(open(R+'src/latin/11530/manifest.json'))
ranges=[(c['chunk'],c['colFirst'],c['colLast']) for c in m['chunks']]
txt={}
for f in sorted(glob.glob(R+'src/latin/11530/0*.md')):
    t=open(f).read(); txt[int(f[-7:-3])]=t.split('\n---\n',1)[1] if '\n---\n' in t else t
def chunk_of(col):
    for c,a,b in ranges:
        if a<=col<=b: return c
    for c,t in txt.items():
        if '['+col+']' in t: return c
def loc(s):
    for c,t in txt.items():
        i=t.find(s)
        if i>=0:
            cols=re.findall(r'\[(\d{4}[A-D])\]',t[:i])
            return c,(cols[-1] if cols else m['chunks'][c]['colFirst'])
    return None,None
verd={}
for l in open(F+'verdicts.tsv'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=2: verd[p[0]]=(p[1],p[2] if len(p)>2 else '')
rows=list(csv.reader(open(R+'raw/scans/victorine-b10/sweep-data/flags-raw.tsv'),delimiter='\t'))
h=rows[0]
vt={'N':'N noise','V':'V reprint-only variant (listed, not patched)','M':"M Migne's own (crux, not patched)",'P':'P patched'}
out=[];openrows=[]
for r in rows[1:]:
    d=dict(zip(h,r)); c,n=verd[d['id']]
    ch=chunk_of(d['col']); chs='%04d'%ch if ch is not None else '?'
    out.append([d['id'],d['col'],chs,d['type'],d['tei'],d['alt'],d['u0196'],d['g104'],d['cur'],d['s262'],vt[c],n])
    if c in('M','V') or d['id']=='F526':
        ins={'M':"translate ours (= the plate); Pattern 7 crux; no marker without a plate read",'V':"translate ours (= s262); the reprint reading is a printing variant, no marker",'P':"patched on reprint vote with s262 ambiguous: re-read the plate at 990C before any marker"}[c]
        openrows.append([d['id'],chs,d['col'],d['type'],d['tei'],d['alt'],'open - '+n,ins])
X=[('X01','magnitudinem ad mensuram, et eo ipso','s262 prints "magnitudinem ad mensuram, et eo ipso immensum esse deprehenditur"; the syntax wants "non habere"; all four copies agree'),
('X02','esse convencitur','s262 prints "convencitur"; all copies agree'),
('X03','deesse et qui','s262 prints "impossibile est eum deesse et qui cui exhibere"; the clause does not construe; all four agree'),
('X04','in illa vera dignitate','s262 prints "in illa vera dignitate" (sense wants divinitate?); all copies agree'),
('X05','Ad nomen','s262 prints "Ad nomen autem personae proprietas individualis, singularis, incommunicabilis" with no verb; all copies agree'),
('X06','geminae quaestionis solutionem habemus, quas','s262 prints "quas" (quae?); all copies agree'),
('X07','sic accipere quasi si hoc','s262 prints "quasi si hoc in illa indifferenti aequalitate sit"; all copies agree'),
('X08','transumere. possumus','s262 prints a full stop after "transumere" and lower-case "possumus"; all copies agree'),
('X09','Filius ab uno solo procedit','s262 prints "Filius ab uno solo procedit" (indicative where an infinitive is wanted); all copies agree'),
('X10','inspiratur. ut illi','s262 prints a full stop before "ut illi"; all copies agree'),
('X11','existens de existendi','s262 prints "existens de existendi secundum naturalem operationem produci"; all copies agree'),
('X12','unde a divinorum','s262 prints "unde a divinorum intelligentiam sublevari" (a for ad); all copies agree'),
('X13','una eademque sapientia Nam','s262 prints no stop before "Nam" at 990B; all copies agree')]
xr=[]
for xid,s,note in X:
    c,col=loc(s); assert c is not None,(xid,s)
    xr.append((xid,c,col,s,note))
    openrows.append([xid,'%04d'%c,col,'crux (eye pass)',s,'','open - '+note,'translate ours (= the plate); Pattern 7 crux, no marker without a plate read'])
with open(F+'FLAGS.tsv','w') as o:
    o.write('id\tcol\tchunk\ttype\tours(TEI)\talt\tu0196\tg104\tcur\ts262\tverdict\tnote\n')
    for l in out: o.write('\t'.join(l)+'\n')
    for xid,c,col,s,note in xr:
        o.write(f"{xid}\t{col}\t{c:04d}\tcrux (eye pass)\t{s}\t\t\t\t\t(plate)\tM Migne's own (crux, not patched)\t{note}\n")
stints=[('S41',0,4),('S42',5,9),('S43',10,14),('S44',15,20),('S45',21,25),('S46',26,30),('S47',31,36)]
sid={c:s for s,a,b in stints for c in range(a,b+1)}
for s,a,b in stints:
    with open(F+f'FLAGS-{s}.tsv','w') as o:
        o.write('id\tchunk\tcol\ttype\tours (in chunk)\tother reading\tstatus\tinstruction\n')
        for r in openrows:
            if sid[int(r[1])]==s: o.write('\t'.join(r)+'\n')
print(len(out),len(openrows),collections.Counter(sid[int(r[1])] for r in openrows))
cw=[c['words'] for c in m['chunks']]
for s,a,b in stints: print(s,a,b,sum(cw[a:b+1]),m['chunks'][a]['colFirst'],m['chunks'][b]['colLast'])
