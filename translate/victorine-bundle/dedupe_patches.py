"""dedupe_patches.py <idno> <tei.xml>: apply the patches in order on a copy; drop a later one whose place an earlier one has already put right; report any that fails otherwise."""
import json,sys,re
idno,x=sys.argv[1:3]; s=open(x).read(); p=f'data/tei-patches/{idno}.json'; d=json.load(open(p)); L=d if isinstance(d,list) else d['patches']; K=[]
for r in L:
    n=s.count(r['find'])
    if n==1: s=s.replace(r['find'],r['replace']); K.append(r)
    elif n==0 and s.count(r['replace'])>=1: print('dropped, already right:',r['col'],' '.join(r['replace'].split())[:70])
    else: print('!! LOOK',n,r['col'],r['find'][:80]); K.append(r)
L[:]=K; open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+'\n'); print(len(K),'stand')
