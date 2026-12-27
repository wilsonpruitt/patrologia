# SERMONS.tsv: per sermon: head, columns, words, address, first person, house words, named authorities, shared words with 11101 / 90021 / 11082 / 90031 / other Victorine / 10602 / others
import sys,json,re,collections,csv
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-e')
from lib import *
A=tei_tokens(SD+'patched.xml'); N=len(A)
starts=[i for i,a in enumerate(A) if a[1]=='SERMO' ]
heads=[]
t=open(SD+'patched.xml',encoding='utf-8').read()
H=[re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h)).strip() for h in re.findall(r'<head[^>]*>(.*?)</head>',t,re.S)]
H=[h for h in H if h.startswith('SERMO ')]
assert len(starts)==len(H),(len(starts),len(H))
ends=starts[1:]+[N]
rows=json.load(open(SD+'shared-rows.json'))
def cat(r):
    i=r['idno']; bc=int(m.group()) if (m:=re.match(r'\d+',r['bcol'] or '')) else 0
    if i=='11101': return '11101'
    if i=='11052': return '90021' if 633<=bc<=827 else '11052-rest'
    if i=='11082': return '11082'
    if i=='11093': return '90031' if 469<=bc<=633 else '11093-rest'
    if i=='10602': return 'Werner'
    if r['grp'].startswith(('0-','1-')): return 'otherVic/live'
    return 'other'
cats=['11101','90021','11052-rest','11082','90031','11093-rest','otherVic/live','Werner','other']
share=[collections.Counter() for _ in starts]
raw=collections.defaultdict(list)
for l in open(SD+'shared-raw.jsonl'):
    x=json.loads(l); raw[x['idno']].append((x['i'],x['n']))
POS=[collections.defaultdict(set) for _ in starts]
import bisect
for r in rows:
    for p in range(r['i0'],r['i1']): pass
    # distribute matched words by the sermon of the stretch start (stretches rarely cross a sermon)
    c=cat(r)
    for (i,n) in raw[r['idno']]:
        if r['i0']<=i<r['i1']:
            for q in range(i,i+n):
                kk=bisect.bisect_right(starts,q)-1
                if kk>=0: POS[kk][c].add(q)
for k in range(len(starts)):
    for c,v in POS[k].items(): share[k][c]=len(v)
AD={'fratres':r'^fratr','charissimi':r'^char[iy]ss|^carissim','dilectissimi':r'^dilectissim','dilecti':r'^dilecti$','o homo':r'^homo$','vos':r'^vos$|^vobis$|^vestr','nos':r'^nos$|^nobis$|^nostr'}
FP=r'^(?:dixi|vidi|scripsi|dico|dicam|diximus|dicimus|vidimus|loquimur|scribimus|legimus|audivimus|collegi|proposui|promisi|promisimus|ego|mihi|mea|meus|mei|me)$'
HOUSE=r'^(?:claustr\w*|monast\w*|monach\w*|canonic\w*|regul\w*|ordin\w*|cenob\w*|conuent\w*|abbat\w*|abbas|prior\w*|Victor\w*|Victoris)$'
AUTH={'Augustinus':'^augustin','Gregorius':'^gregori','Hieronymus':'^hieronym','Ambrosius':'^ambrosi','Beda':'^beda$|^bedae$','Isidorus':'^isidor','Bernardus':'^bernard','Hugo':'^hugo|^hugon','Richardus':'^richard','Origenes':'^origen','Dionysius':'^dionysi','Boetius':'^boeti','Josephus':'^josephus'}
out=open(F+'SERMONS.tsv','w')
cols=['no','head','col_first','col_last','words']+['addr:'+k for k in AD]+['first_person','house_words','authorities named']+['shared:'+c for c in cats]
out.write('\t'.join(cols)+'\n')
for k,(s,e) in enumerate(zip(starts,ends)):
    seg=A[s:e]; w=len(seg)
    cnt=collections.Counter()
    for kk,ww,c in seg:
        for n,p in AD.items():
            if re.search(p,kk): cnt[n]+=1
    fp=sum(1 for kk,ww,c in seg if re.match(FP,ww.lower()))
    hw=collections.Counter(ww.lower() for kk,ww,c in seg if re.match(HOUSE,ww,re.I))
    au=collections.Counter()
    for kk,ww,c in seg:
        for n,p in AUTH.items():
            if re.search(p,ww.lower().replace('j','i')): au[n]+=1
    out.write('\t'.join(map(str,[k+1,H[k],seg[0][2],seg[-1][2],w]+[cnt[n] for n in AD]+[fp,';'.join(f'{a}:{b}' for a,b in hw.most_common(4)),';'.join(f'{a}:{b}' for a,b in au.most_common())]+[share[k][c] for c in cats]))+'\n')
out.close(); print('ok',len(starts))
