# Sort WERNER.tsv (rewritten by werner.py to the final chunks): ours-non-words first, then real variants of sense, forms, particles, order; his omissions/additions apart.
import re,sys,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
from lib import fold,F
PART=set('et ut autem enim vero quoque etiam quia quod sed ergo igitur ita tamen nam namque itaque vel aut sicut quasi ac atque que si quidem tunc nunc ibi hic haec hoc id ea est sunt sit esse erat quae qui quo quam cum dum quem quoniam ne nec neque non in ad de ex a ab per pro'.split())
rows=[l.rstrip('\n').split('\t') for l in open(F+'WERNER.tsv')][1:]
def parse(r):
    m=re.search(r'\[\[(.*?)\]\]',r[2]); ours=m.group(1).split() if m else []
    ctx=re.sub(r'\[\[.*?\]\]','',r[2]).strip()
    his=r[3].split()
    return ours,his,ctx
out=[]
pending=[]
P=[]
for idx,r in enumerate(rows):
    ours,his,ctx=parse(r); P.append((ours,his))
# order pairs: ours-has-more [[X]] and his-has-more [[X']] nearby with same folded bag
used=set()
for i,r in enumerate(rows):
    if r[5]!='ours-has-more': continue
    fo=sorted(fold(w) for w in P[i][0])
    for j in range(max(0,i-6),min(len(rows),i+7)):
        if j!=i and j not in used and rows[j][5]=='his-has-more' and rows[j][0][:4]==r[0][:4]:
            fh=sorted(fold(w) for w in P[j][1])
            if fh==fo: used.add(i);used.add(j); break
def classify(i,r):
    ours,his=P[i]; kind=r[5]; cls=r[6]
    neg='[NEGATIVE]' in cls
    if any(w in ('CAP.','PARS','LIBER') for w in ours): return ('K','chapter-head words in ours (his text has none)')
    if i in used: return ('F','order of words (moved words)')
    if 'ours has a non-word' in cls: return ('A','OURS IS A NON-WORD (check the plate first)')
    if 'his has a non-word' in cls: return ('G','his non-word (his error; ours construes)')
    if 'both-odd' in cls: return ('H','both odd (non-words on both sides)')
    if kind=='ours-has-more': return ('I','his omission (ours has more)'+(' [NEGATIVE]' if neg else ''))
    if kind=='his-has-more': return ('J','his addition (he has more)'+(' [NEGATIVE]' if neg else ''))
    fo=[fold(w) for w in ours]; fh=[fold(w) for w in his]
    if sorted(fo)==sorted(fh): return ('F','order of words')
    if all(w in PART for w in fo+fh): return ('E','particles / function words')
    if len(fo)==len(fh) and all(a[:4]==b[:4] or a[:5]==b[:5] for a,b in zip(fo,fh)): return ('D','same word, other form (ending, number, tense, case)')
    return ('B0' if neg else 'B','VARIANT OF SENSE'+(' [NEGATIVE]' if neg else ''))
res=[]
for i,r in enumerate(rows):
    k,lab=classify(i,r); res.append((k,lab,r))
order={'A':0,'B0':1,'B':2,'D':3,'E':4,'F':5,'K':5.5,'G':6,'H':7,'I':8,'J':9}
res.sort(key=lambda x:(order[x[0]],x[2][1],x[2][0]))
with open(F+'WERNER.tsv','w') as o:
    o.write('sort\tour_chunk\tour_col\tour_words (context; differing words in [[ ]])\this_words\this_col (PL 157)\tkind\tclass\n')
    for k,lab,r in res: o.write('\t'.join([k+' '+lab,r[1],r[0],r[2],r[3],r[4],r[5],r[6]])+'\n')
c=collections.Counter(k for k,_,_ in res); print(sorted(c.items(),key=lambda x:order[x[0]]))
open(F+'WERNER-SUMMARY.txt','a').write('sorted (werner_sort.py): '+str(sorted(c.items(),key=lambda x:order[x[0]]))+'\nA ours-non-word, B0 sense with a negative, B sense, D form, E particles, F order, K chapter heads, G his non-word, H both odd, I his omission, J his addition\n')
