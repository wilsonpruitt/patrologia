import csv,re,glob,os,json,collections,sys
sys.path.insert(0,'sweep')
ROOT='/Users/wilsonpruitt/patrologia/'
S=ROOT+'raw/scans/victorine-c4/sweep-data/'
# column -> chunk (first chunk in which the anchor appears)
colchunk={}
for f in sorted(glob.glob(ROOT+'src/latin/11552/0*.md')):
    ch=os.path.basename(f)[:4]; t=open(f).read()
    for c in re.findall(r'\[(\d{4}[A-D])\]',t): colchunk.setdefault(c,ch)
stint={}
for l in list(csv.reader(open('CHUNKS.tsv'),delimiter='\t'))[1:]: stint[l[0]]=l[4]
def cs(col):
    ch=colchunk.get(col)
    if not ch:
        # nearest earlier anchor
        k=col[:4]
        for suf in 'ABCD':
            if k+suf in colchunk: ch=colchunk[k+suf];break
    return ch,stint.get(ch,'?')
INR=lambda col: col[:4]<='0712'
NOTE={
 'utrosque':('Y','CRUX-RULING: s262 (enlarged 3x) prints "utro:que", a stacked pair of specks where TEI has "s", not a letter; the three 1880 reprints print "utroque". TEI "utrosque" is on no witness. NOT patched (s262 specks); ruling needed (SETUP RULING R7).'),
 'babent':('Y','CRUX: s262 prints b for h (closed bowl, enlarged 2.6x): Migne\'s type, not patched. The 1880 reprints print habent (a different, lighter casting).'),
 'infidelitalis,':('Y','CRUX: s262 and the reprints (hyphen "infideli-/talis") print infidelitalis for infidelitatis: Migne\'s misprint; not patched.'),
 'Palmos':('Y','CRUX-RULING: TEI Palmos (687C), elsewhere Patmos x4. s262 enlarged shows a stem without visible crossbar (1-bit scan); the reprints show Patmos with a bar, but the reprints are a different casting (they also print habent for babent), so they are not proof of what the plate carries. NOT patched (SETUP RULING R8).'),
}
rows=[]
for r in csv.reader(open(S+'flags-raw.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    rows.append(r)
hdr=rows[0]; rows=rows[1:]
out=[]
for r in rows:
    fid,work,col,typ,tei,alt,nag,nagr,which,u,g,c,s,pg,ti=r
    ch,st=cs(col)
    if INR(col):
        viewed='YES'
        v,note=NOTE.get(tei,('N','viewed on s262 crop (flag sheet, 0.7x) and in the line-by-line pass: TEI = plate; reprint/OCR noise'+('' if not alt else '; reprints read "'+alt[:40]+'"')))
        if tei in NOTE and typ not in('letters','nonword'): v,note='N','viewed: TEI = plate'
    else:
        viewed='NO'; v='OPEN'; note='not viewed: s262 OCR %s TEI; reprints differ%s'%('=' if s.endswith('(=)') else 'also differs from',' (3 of 3, one impression)' if nag=='3' else '')
    out.append([fid,col,ch,st,typ,tei,alt,s,viewed,v,note])

sup=json.load(open('/private/tmp/claude-501/s/826141793762/scratchpad/supp2.json'))
for k,f in enumerate(sup,1):
    col=f['col']; ch,st=cs(col)
    if INR(col):
        v,note=NOTE.get(f['tei'],('N','viewed on s262: TEI = plate; reprint OCR noise'))
        viewed='YES'
    else:
        v,note,viewed='OPEN','not viewed: TEI word is not in the vocabulary and %d reprints agree on "%s" (the main sweep cannot flag these: the alternative is not in the vocabulary either)'%(f['ncop'],f['alt'][:40]),'NO'
    out.append(['G%03d'%k,col,ch,st,'nonword-vote',f['tei'],f['alt'],'',viewed,v,note])
# hand rows from the line-by-line pass (not raised by the sweep)
hand=[
 ('M01','0683B','title','no main title in TEI; plate: IN APOCALYPSIM JOANNIS / LIBRI SEPTEM. (large caps) above PRIMUS PROLOGUS','patched (11552.json title section)'),
 ('M02','0683D','bare','stray <pb n="0683"/> with no band letter before 0683D','patched (removed)'),
 ('M03','0685B','anchor','duplicate 0685A and 0686A after the Book I head: plate has the band letter once, upper half','patched (removed)'),
 ('M04','0709A','visilibus','s262 prints "visilibus" (for visibilibus), enlarged 2.3x: Migne\'s type; not patched','CRUX'),
 ('M05','0709D','locator','(Sap. XXXI; Matth. XIII) printed so on s262; Sap has 19 chapters; the lemma Fulgebunt justi is Sap 3:7','CRUX (wrong locator as printed)'),
 ('M06','0706D','locator','(I Cor. XII) printed so on s262; "Caput Christi Deus" is 1 Cor 11:3','CRUX (wrong locator as printed)'),
 ('M07','0708A','locator','(Psal. XIX) printed so on s262; "In omnem terram exivit sonus" is Ps 18:5 in the Vulgate numbering the work otherwise uses','CRUX (wrong locator as printed)'),
 ('M08','0692C','indent','plate starts a new indented paragraph after "Sequitur :" before an italic lemma (692C, 693D, 710D ...); TEI keeps the lemma in the same <p>; layout only, no text change','NOTE'),
]
for fid,col,kind,txt,verd in hand:
    ch,st=cs(col)
    out.append([fid,col,ch,st,'hand',kind,'','', 'YES',verd.split()[0],txt+' -- '+verd])
out.sort(key=lambda r:(r[1],r[0]))
with open('FLAGS.tsv','w') as o:
    o.write('id\tcol\tchunk\tstint\ttype\ttei\treprints_alt\ts262_ocr\tviewed\tverdict\tnote\n')
    for r in out: o.write('\t'.join(x.replace('\t',' ') for x in r)+'\n')
byst=collections.defaultdict(list)
for r in out:
    if r[9]=='OPEN': byst[r[3]].append(r)
for st,rs in byst.items():
    with open('FLAGS-%s.tsv'%st,'w') as o:
        o.write('id\tcol\tchunk\tstint\ttype\ttei\treprints_alt\ts262_ocr\tviewed\tverdict\tnote\n')
        for r in rs: o.write('\t'.join(x.replace('\t',' ') for x in r)+'\n')
print(len(out),collections.Counter(r[9] for r in out),{k:len(v) for k,v in sorted(byst.items())})
