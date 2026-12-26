# CENSUS-APOC.tsv : every italic lemma (<hi>) of the TEI that renders Apocalypse text, in order, matched to the Clementine verse
import re,html,collections,unicodedata
ROOT='/Users/wilsonpruitt/patrologia/'
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')
    s=re.sub(r'[^a-z]','',s); return s.replace('ae','e').replace('oe','e')
AP=[]
for l in open(ROOT+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    ref,txt=l.rstrip('\n').split('\t',1)
    m=re.match(r'Apc (\d+):(\d+)',ref)
    if m: AP.append((int(m.group(1)),int(m.group(2)),txt,[fold(x) for x in txt.split() if fold(x)]))
t=open(ROOT+'raw/scans/victorine-c4/sweep-data/patched.xml',encoding='utf-8').read()
body=t[t.index('<body'):]
pos=[(m.start(),m.group(1)) for m in re.finditer(r'<pb n="(\d+[A-D]?)"/>',body)]
def colat(p):
    c=None
    for s,n in pos:
        if s<=p: c=n
        else: break
    return c
# book tracking by heads
heads=[(m.start(),re.sub(r'<[^>]+>','',m.group(1))) for m in re.finditer(r'<head[^>]*>(.*?)</head>',body,re.S)]
def headat(p):
    c=''
    for s,h in heads:
        if s<=p: c=re.sub(r'\s+',' ',h).strip()
        else: break
    return c
rows=[]
for m in re.finditer(r'<hi>(.*?)</hi>',body,re.S):
    if re.match(r'\s*$',m.group(1)): continue
    start=m.start()
    # skip italics inside heads
    if any(s<=start<s+400 and body[s:start].count('</head>')==0 and body[s:start].count('<head')>=1 for s,_ in heads): continue
    txt=html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))); txt=re.sub(r'\s+',' ',txt).strip()
    q=[fold(x) for x in txt.split() if fold(x)]
    if len(q)<3: continue
    qs=set(q)
    # candidate verses by overlap
    best=None
    for ch,v,vt,w in AP:
        ws=set(w)
        sh=len(qs&ws)/len(qs)
        run=0
        for i in range(len(q)):
            for j in range(len(w)):
                k=0
                while i+k<len(q) and j+k<len(w) and q[i+k]==w[j+k]: k+=1
                run=max(run,k)
        sc=sh*0.5+min(run,len(q))/len(q)*0.5
        if best is None or sc>best[0]: best=(sc,ch,v,vt,run,sh)
    sc,ch,v,vt,run,sh=best
    if sc<0.45: continue
    nxt=re.match(r'\s*(?:\{)?\s*<note>(.*?)</note>',body[m.end():m.end()+80],re.S)
    loc=re.sub(r'\s+',' ',nxt.group(1)) if nxt else ''
    exact='exact' if run==len(q) else ('differs' if sc>=0.6 else 'weak-match (probably not an Apoc lemma)')
    rows.append((colat(start),headat(start)[:38],f'{ch}:{v}',txt,vt,f'{sc:.2f}',f'run {run}/{len(q)}',exact,loc))
with open('CENSUS-APOC.tsv','w') as o:
    o.write('col\thead_context\tapoc_verse\tricahrd_words\tclementine\tscore\trun\tstatus\tlocator_in_note\n'.replace('ricahrd','richard'))
    for r in rows: o.write('\t'.join(r)+'\n')
print(len(rows),collections.Counter(r[7] for r in rows))
