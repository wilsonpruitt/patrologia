import json,sys
sys.path.insert(0,'.')
import r2
F=json.load(open('work/flag3.json')); it=[];un=[]
for o in sorted(F,key=lambda o:(o['leaf'],o['a'])):
    if o['why']=='unconfirmed': un.append(o); continue
    T=r2.R[o['leaf']]['T']; i=min(o['a'],len(T)-1)
    n=f"scans suggest \"{o['alt']}\"" if o['why']!='insert' else f"scans may print extra words BEFORE this word: \"{o['alt']}\""
    it.append((f"{o['leaf']}.{i}",n))
seen=set(); it=[x for x in it if not (x[0] in seen or seen.add(x[0]))]
idx=r2.build(it,'work/c',pad=1,per=9)
with open('work/in3.txt','w') as f:
    for b in idx:
        f.write(f"\n## {b['bid']} images: {' '.join('work/c/%s_%s.png'%(b['bid'],s) for s in b['imgs'])}\n")
        for x in b['items']: f.write(f"{x['id']}\t{x['ctx']}\t{x['note']}\n")
import csv
S=[r.split('\t') for r in open('/Users/wilsonpruitt/patrologia/translate/eriugena-e9-periphyseon/STINTS-III.tsv').read().splitlines()[1:]]
import common
toks=common.tei_tokens(); by={}
for t in toks: by.setdefault(t['leaf'],[]).append(t)
D='/Users/wilsonpruitt/patrologia/translate/eriugena-e9-periphyseon/'
out={s[0]:[] for s in S}
for o in un:
    ch=int(by[o['leaf']][o['a']]['chunk'])
    for s in S:
        a,b=map(int,s[2].split('-'))
        if a<=ch<=b: out[s[0]].append(f"{o['leaf']}.{o['a']}\t{o['leaf']}/{o['leaf']+1}\t?\tmachine\t{o['tei']}\t\t{o['ctx']}\tno OCR pass of any copy gives this word (often a column edge)")
for k,v in out.items(): open(D+f'SETTLE-{k}.tsv','w').write('id\tcols\tverdict\ttier\ttei\tplate\tcontext\tnote\n'+'\n'.join(v)+'\n')
print(len(it),'items',len(idx),'batches',len(un),'settle',{k:len(v) for k,v in out.items()})
