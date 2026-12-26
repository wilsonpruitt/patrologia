# P: apply data/tei-patches/11082.json to the ORIGINAL TEI in order (each find exactly once) -> sweep-data/patched.xml (never touches mkpatches)
import json,sys
R='/Users/wilsonpruitt/patrologia/'
t=open(R+'sources/pl/tei/11082.xml',encoding='utf-8').read()
p=json.load(open(R+'data/tei-patches/11082.json',encoding='utf-8'))
for i,x in enumerate(p['patches']):
    n=t.count(x['find'])
    if n!=1: sys.exit(f'patch {i} col {x["col"]}: find matches {n}')
    t=t.replace(x['find'],x['replace'])
open(R+'raw/scans/victorine-c5/sweep-data/patched.xml','w',encoding='utf-8').write(t)
print(len(p['patches']),'patches applied; patched.xml',len(t))
