# D3: FLAGS.tsv = FLAGS-RAW.tsv + chunk (found by the 9-word context in the FINAL chunks) + listed_or_view + verdict columns (setup verdicts from v.txt)
import csv,sys,collections,re
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-e')
from lib import *
S=our_stream(); ks=[s[0] for s in S]
idx=collections.defaultdict(list)
for i,k in enumerate(ks): idx[k].append(i)
CH=[dict(n=r['chunk'],c0=r['colFirst'],c1=r['colLast']) for r in csv.DictReader(open(F+'CHUNKS.tsv'),delimiter='\t')]
raw=list(csv.DictReader(open(F+'FLAGS-RAW.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
V={}
import os
vp='/private/tmp/claude-501/s/826141793762/scratchpad/e-setup/v.txt'
if os.path.exists(vp):
    for l in open(vp):
        p=l.rstrip('\n').split('\t'); V[p[0]]=(p[1],p[2])
out=[];miss=0
for r in raw:
    ctx=[fold(w) for w in r['context'].split()]; ctx=[c for c in ctx if c]
    ours=fold(r['our_word']); ch=None
    for st in range(0,max(1,len(ctx)-3)):
        seq=ctx[st:st+4]
        if len(seq)<4: break
        cands=[i for i in idx.get(seq[0],[]) if ks[i:i+4]==seq]
        cands=[i for i in cands if (S[i][2] or '')[:4]==r['column'][:4] or abs(int((S[i][2] or '0000')[:4])-int(r['column'][:4]))<=1]
        if cands: ch=S[cands[0]][3]; break
    if not ch:
        miss+=1
        cc=[(c['n']) for c in CH if c['c0'][:4]<=r['column'][:4]<=c['c1'][:4]]
        ch=cc[0] if cc else '????'
    v=V.get(r['id']); 
    t=r['type']
    lv='view' if t in ('a54-differs+g79-same','nonword(g79 reads a word)','nonword','plate-has-words-TEI-lacks','negative','tei-extra-word(absent in both)') else 'listed'
    out.append([r['id'],r['column'],ch,r['sheet'],r['our_word'],r['a54_ocr'],r['g79_ocr'],t,r['context'],lv+(' (setup viewed)' if v else ''),(v[0]+': '+v[1]) if v else ''])
with open(F+'FLAGS.tsv','w') as o:
    o.write('id\tcolumn\tchunk\tsheet\tour_word\ta54_ocr\tg79_ocr\ttype\tcontext\tlisted_or_view\tsetup_verdict\tverdict\n')
    for x in out: o.write('\t'.join(c.replace('\t',' ') for c in x)+'\t\n')
print(len(out),'no chunk',miss,collections.Counter(x[9] for x in out))
