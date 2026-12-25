import sys,json,re,glob,os
from sweep import *
NEGS={'non','nec','ne','neque','nihil','nil','nullus','nulla','nullum','nunquam','numquam','haud','nemo','nullo','nulli','nullam','nullius','nullos','nullas','nulla','nullis','nusquam','neminem','nequaquam','nondum','neutiquam','nullatenus','nihilominus','neminis','nemini'}
T,fl=run('11529')
# patched? use plain TEI tokens as sweep does
chunkof={}
for f in sorted(glob.glob(ROOT+'src/latin/11529/0*.md')):
    c=os.path.basename(f)[:4]; t=open(f).read()
    for m in re.finditer(r'\[(0\d{3}[A-D]?)\]',t): chunkof.setdefault(m.group(1),c)
ks=sorted(chunkof)
def chunk(col):
    if col in chunkof: return chunkof[col]
    p=[k for k in ks if k<=col]; return chunkof[p[-1]] if p else '0000'
cache={}
res={}  # chunk -> counts
bad=[]
for i,t in enumerate(T):
    k=fold(t['t'])
    if k not in NEGS: continue
    pg=t['page']; A=[x for x in T if x['page']==pg] if pg not in cache else None
    if pg not in cache:
        B=ocr_tokens('pl196-s262',pg); cache[pg]=(A,match_page(A,B))
    A,(read,ins)=cache[pg]
    ai=A.index(t)
    r=read[ai]
    ok = r and r[0]=='eq'
    # allow near-equal
    got='(absent)' if (r and r[0]=='del') else (r[1]['t'] if r and r[1] else '?')
    c=chunk(t['col'])
    d=res.setdefault(c,{'n':0,'eq':0,'cnt':{}})
    d['n']+=1; d['eq']+=1 if ok else 0; d['cnt'][k]=d['cnt'].get(k,0)+1
    if not ok: bad.append((c,t['col'],t['t'],got))
json.dump(dict(res=res,bad=bad),open('/private/tmp/claude-501/s/826141793762/scratchpad/vicB17/negs.json','w'))
print(sum(d['n'] for d in res.values()),sum(d['eq'] for d in res.values()),len(bad))
from PIL import Image,ImageDraw
crops=[]
for n,(c,col,tei,got) in enumerate(bad,1):
    # locate again
    pass
