# addpatchB.py col chunk find replace why  (single-line finds; tests uniqueness in patched.xml and chunk)
import sys,json,os
col,chunk,f,r,why=sys.argv[1:6]
x=open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/sweep-data/patched.xml',encoding='utf-8').read()
import glob
if chunk=='auto':
    hits=[g for g in sorted(glob.glob('/Users/wilsonpruitt/patrologia/src/latin/11526/0*.md')) if open(g,encoding='utf-8').read().count(f)>=1]
    print('chunks',hits); assert len(hits)==1; chunk=os.path.basename(hits[0])[:4]
c=open(f'/Users/wilsonpruitt/patrologia/src/latin/11526/{chunk}.md',encoding='utf-8').read()
print('tei count',x.count(f),'chunk count',c.count(f))
assert x.count(f)==1 and c.count(f)==1
P='/Users/wilsonpruitt/patrologia/translate/victorine-c3/tools/pass2-B.json'
L=json.load(open(P)) if os.path.exists(P) else []
L.append(dict(col=col,chunk=chunk,tei_find=f,tei_replace=r,chunk_find=f,chunk_replace=r,why=why))
json.dump(L,open(P,'w'),ensure_ascii=False,indent=1); print('ok',len(L))
