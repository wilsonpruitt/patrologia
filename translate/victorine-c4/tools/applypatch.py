import json
R='/Users/wilsonpruitt/patrologia/'
x=open(R+'sources/pl/tei/11552.xml').read()
for p in json.load(open(R+'data/tei-patches/11552.json'))['patches']:
    assert x.count(p['find'])==1,p['col']
    x=x.replace(p['find'],p['replace'])
open(R+'raw/scans/victorine-c4/sweep-data/patched.xml','w').write(x)
print('patched.xml written')
