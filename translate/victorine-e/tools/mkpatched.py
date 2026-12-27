# writes raw/scans/victorine-e/sweep-data/patched.xml = sources/pl/tei/11103.xml with data/tei-patches/11103.json applied (each find exactly once)
import json,os,sys
R='/Users/wilsonpruitt/patrologia/'
t=open(R+'sources/pl/tei/11103.xml',encoding='utf-8').read()
p=R+'data/tei-patches/11103.json'
n=0
if os.path.exists(p) and '--raw' not in sys.argv:
    for x in json.load(open(p))['patches']:
        c=t.count(x['find'])
        if c!=1: print('PATCH NOT ONCE',c,x['find'][:60]); continue
        t=t.replace(x['find'],x['replace']); n+=1
open(R+'raw/scans/victorine-e/sweep-data/patched.xml','w',encoding='utf-8').write(t)
print(len(t),n,'patches')
