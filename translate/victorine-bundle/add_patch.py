"""add_patch.py <idno> <tei.xml> <label>  < lines 'COL | regex | old | new': find the place by regex (must be single), swap old for new in it once."""
import json,re,sys
idno,x,lab=sys.argv[1:4]; s=open(x).read(); p=f'data/tei-patches/{idno}.json'; d=json.load(open(p)); L=d if isinstance(d,list) else d['patches']
for l in sys.stdin:
    if not l.strip(): continue
    col,rx,a,b=[t.strip() for t in l.rstrip('\n').split(' | ')]
    m=[y.group(0) for y in re.finditer(rx.replace(' ',r'\s+'),s)]
    if len(m)==1:
        q=re.findall(re.escape(a).replace('\\ ',r'\s+'),m[0])  # a line break may stand inside the old words
        if len(q)==1 and q[0]!=a: b=b.replace(' ','\n',1) if '\n' in q[0] else b; a=q[0]
    if len(m)!=1 or m[0].count(a)!=1: print('!!',col,m[:3]); continue
    L.append({**({"work":idno} if 'work' in L[0] else {}),"col":col,"find":m[0],"replace":m[0].replace(a,b),"why":lab}); print(col,repr(m[0]),'->',repr(L[-1]['replace']))
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+'\n')
