"""apply_pass.py <idno> <pass2.json> <label> [skip cols, comma]: append a line reader's patches to data/tei-patches/<idno>.json"""
import json,sys
idno,f,lab=sys.argv[1:4]; skip=set((sys.argv[4] if len(sys.argv)>4 else '').split(','))
p=f'data/tei-patches/{idno}.json'; d=json.load(open(p)); L=d if isinstance(d,list) else d['patches']; k=set(L[0]); 
A=json.load(open(f)); A=A if isinstance(A,list) else A['patches']; n=0
for r in A:
    if r['col'] in skip: print('SKIP',r['col']); continue
    q={"col":r['col'],"find":r['tei_find'],"replace":r['tei_replace'],"why":f"{lab}: "+r['why']}
    if 'work' in k: q={"work":idno,**q}
    if any(x['find']==q['find'] for x in L): print('ALREADY',r['col']); continue
    L.append(q); n+=1; print(r['col'],'|',' '.join(q['find'].split())[:90],'>',' '.join(q['replace'].split())[:90])
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+'\n'); print(n,'added,',len(L),'in all')
