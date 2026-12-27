# SHARED-SUMMARY.tsv: how many words of 11103 stand word for word (runs of 8+) in a work that is live in English; union of positions, each word counted once, priority order.
import sys,json,collections,os
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-e')
from lib import *
A=tei_tokens(SD+'patched.xml'); N=len(A)
rows=json.load(open(SD+'shared-rows.json'))
raw=collections.defaultdict(list)
for l in open(SD+'shared-raw.jsonl'):
    x=json.loads(l); raw[x['idno']].append((x['i'],x['n'],x['bcol']))
import re
def live(r,bc):
    i=r['idno']
    if i=='11052' and 633<=bc<=827 and os.path.isdir(ROOT+'src/english/90021'): return '90021'
    if i=='11093' and 469<=bc<=633 and os.path.isdir(ROOT+'src/english/90031'): return '90031'
    if os.path.isdir(ROOT+'src/english/'+i): return i
    return None
cov=collections.defaultdict(set); anyl=set(); allsh=set()
for r in rows:
    for (i,n,bcol) in raw[r['idno']]:
        if r['i0']<=i<r['i1']:
            m=re.match(r'\d+',bcol or ''); bc=int(m.group()) if m else 0
            L=live(r,bc); S=set(range(i,i+n)); allsh|=S
            if L: cov[L]|=S; anyl|=S
order=['90021','11082','11101','90031','11552','11526','11536','11527','11544','11087','11088','11065','11057']+sorted(k for k in cov if k not in ('90021','11082','11101','90031','11552','11526','11536','11527','11544','11087','11088','11065','11057'))
seen=set(); out=[]
for k in order:
    if k not in cov: continue
    S=cov[k]-seen; seen|=cov[k]
    out.append((k,len(cov[k]),len(S)))
with open(F+'SHARED-SUMMARY.tsv','w') as o:
    o.write('work live in English (idno)\twords of ours in runs of 8+ with it\twords counted once (priority order)\n')
    for k,a,b in out: o.write(f'{k}\t{a}\t{b}\n')
    o.write(f'TOTAL live-in-English union\t{len(anyl)}\t{len(anyl)}\nall shared with ANY pl file (runs>=8, not mere Scripture)\t{len(allsh)}\t\nwords of 11103 (tokens)\t{N}\t\n')
print(open(F+'SHARED-SUMMARY.tsv').read())
