"""Second-pass patches for 11091 (cols 81-174A). Reads pass2-patches.json (list of dicts: col, find, replace, why, chunk, cfind, creplace).
Rebuilds the PASS2 rows of data/tei-patches/11091.json (rows whose why starts 'PASS2') after the first-pass rows;
each find must match exactly once in the TEI as already patched by the earlier rows; the result must parse as XML.
Then applies the same change by exact single replacement in src/latin/11091/<chunk>.md (never chunks 0000-0010)."""
import json,re,sys,xml.dom.minidom
R='/Users/wilsonpruitt/patrologia/'
TP=R+'data/tei-patches/11091.json'
d=json.load(open(TP,encoding='utf-8'))
base=[p for p in d['patches'] if not p['why'].startswith('PASS2')]
cur=open(R+'sources/pl/tei/11091.xml',encoding='utf-8').read()
for p in base:
    assert cur.count(p['find'])==1,('base',p['col'],p['find'][:60],cur.count(p['find']))
    cur=cur.replace(p['find'],p['replace'])
new=json.load(open(R+'translate/victorine-c2/tools/pass2-patches.json',encoding='utf-8'))
rows=[]
for p in new:
    n=cur.count(p['find']); assert n==1,(p['col'],p['find'][:70],n)
    cur=cur.replace(p['find'],p['replace'])
    rows.append(dict(work=base[0]['work'],col=p['col'],find=p['find'],replace=p['replace'],why='PASS2 '+p['why']))
xml.dom.minidom.parseString(cur.encode('utf-8'))
d['patches']=base+rows
json.dump(d,open(TP,'w',encoding='utf-8'),indent=4,ensure_ascii=False)
print('TEI patches: base',len(base),'pass2',len(rows))
for p in new:
    if not p.get('chunk'): continue
    n=int(p['chunk']); assert 11<n<=55,p['chunk']
    f=R+f'src/latin/11091/{n:04d}.md'; t=open(f,encoding='utf-8').read()
    if t.count(p['cfind'])==1:
        open(f,'w',encoding='utf-8').write(t.replace(p['cfind'],p['creplace'])); print('chunk',n,'patched',p['col'])
    elif t.count(p['creplace'])>=1 and t.count(p['cfind'])==0: print('chunk',n,'already',p['col'])
    else: sys.exit(f'chunk {n} find x{t.count(p["cfind"])}: {p["cfind"][:60]}')
