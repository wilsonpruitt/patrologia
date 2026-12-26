"""apply_rows.py <rows.json> <TAG>: add rows {col,chunk,tei_find,tei_replace,chunk_find,chunk_replace,why} to data/tei-patches/11552.json
after the existing ones (each find once in the TEI as patched so far; result parses) and make the same change in the chunk. Idempotent by TAG."""
import json,sys,xml.dom.minidom
R='/Users/wilsonpruitt/patrologia/'; TP=R+'data/tei-patches/11552.json'; rows=json.load(open(sys.argv[1])); tag=sys.argv[2]
d=json.load(open(TP)); base=[p for p in d['patches'] if not p['why'].startswith(tag+' ')]
cur=open(R+'sources/pl/tei/11552.xml').read()
for p in base: assert cur.count(p['find'])==1,('base',p['col']); cur=cur.replace(p['find'],p['replace'])
out=[]
for p in rows:
    n=cur.count(p['tei_find']); assert n==1,(p['col'],n,p['tei_find'][:60]); cur=cur.replace(p['tei_find'],p['tei_replace'])
    out.append(dict(work=base[0]['work'],col=p['col'],find=p['tei_find'],replace=p['tei_replace'],why=tag+' '+p['why']))
xml.dom.minidom.parseString(cur.encode())
for p in rows:
    f=R+f"src/latin/11552/{int(p['chunk']):04d}.md"; t=open(f).read()
    if t.count(p['chunk_find'])==1: open(f,'w').write(t.replace(p['chunk_find'],p['chunk_replace'])); print('chunk',p['chunk'],p['col'])
    elif p['chunk_replace'] in t: print('already',p['col'])
    else: print('!! chunk',p['chunk'],p['col'],t.count(p['chunk_find']))
d['patches']=base+out; json.dump(d,open(TP,'w'),ensure_ascii=False,indent=1); print(len(base),'+',len(out))
