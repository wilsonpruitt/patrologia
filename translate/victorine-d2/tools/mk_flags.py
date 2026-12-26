# P: FLAGS.tsv from sweep-data/flags.tsv by stated noise rules; adds WERNER 'ours is a non-word' rows; final chunk numbers.
import sys,csv,json,re,collections,bisect
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2')
from lib import *
VOC=json.load(open(SD+'vocab.json'))
VOC={k:v for k,v in VOC.items() if v>=3}
isw=lambda s:fold(s) in VOC and len(fold(s))>0
S=our_stream(); ks=[s[0] for s in S]
colpos=collections.defaultdict(list)
for i,s in enumerate(S): colpos[s[2]].append(i)
def chunk_for(col,ctx,word):
    cand=colpos.get(col)
    if not cand:
        base=col[:4]; cand=[i for c,v in colpos.items() if c[:4]==base for i in v]
    if not cand: return ''
    lo,hi=min(cand)-40,max(cand)+40
    toks=[fold(w) for w in ctx.split()]; toks=[t for t in toks if t]
    wk=fold(word)
    best=None
    for L in (6,4,3,2):
        for st in range(0,max(1,len(toks)-L+1)):
            seq=toks[st:st+L]
            if len(seq)<L: continue
            for i in range(max(0,lo),min(len(ks),hi)):
                if ks[i:i+L]==seq: best=i; break
            if best is not None: break
        if best is not None: break
    if best is None:
        # fall back: the word in the column
        for i in cand:
            if ks[i]==wk: best=i; break
    if best is None: best=cand[0]
    return S[best][3]
END=['issimus','issima','issimum','ibus','orum','arum','ibus','tur','ntur','mus','tis','nt','bat','bant','rit','erit','ris','rum','tum','tus','tas','tis','is','es','as','os','us','um','am','em','ae','em','a','e','i','o','u','s','m','t']
def stem(k):
    for e in sorted(set(END),key=len,reverse=True):
        if k.endswith(e) and len(k)-len(e)>=4: return k[:-len(e)]
    return k
STEMS=set(stem(k) for k in VOC)
rows=list(csv.DictReader(open(SD+'flags.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
NAMEK=set()
for l in open('/Users/wilsonpruitt/patrologia/translate/victorine-d2/NAMES-raw.tsv').read().split('\n')[1:]:
    for x in re.findall(r"[A-Za-z]+",l.split('\t')[0]): NAMEK.add(fold(x))
cnt=collections.Counter(); drop=collections.Counter(); out=[]
for r in rows:
    t=r['type']; cnt[t]+=1
    tei,b,u=r['tei'],r['g135'],r['g37']; bk,uk,tk=fold(b),fold(u),fold(tei)
    rule=None
    numer=bool(re.fullmatch(r'[IVXLC]+[).,:]*',tei)) or tk in ('cap','pars')
    if numer and t!='negative': rule='R1 head / chapter numeral (CAP., PARS, roman numerals): OCR garbles them systematically'
    elif t.startswith('nonword(both OCR agree)'):
        if len(tk)>=6 and stem(tk) in STEMS and stem(tk)!=tk: rule='R9 ours is a non-word of the vocabulary list but an inflection of a stem the list holds; both OCRs agree'
        elif tk in NAMEK or (tei[:1].isupper() and tei[1:].islower() or tei.isupper()): rule='R10 capitalised form (a proper name or heading word) that both OCRs agree with ours; names are listed in NAMES.tsv'
        elif tk in VOC or VOC.get(tk,0)>=1: rule='R11 ours occurs elsewhere in the volume list; both OCRs agree'
    elif t.startswith('nonword') or t.startswith('both-copies-differ') or t.startswith('one-copy-differs'):
        reads=[x for x in (b,u) if x not in ('=','(absent)')]
        rk=[fold(x) for x in reads]
        if t.startswith('both-copies-differ') and rk and all(x and x not in VOC for x in rk) : rule='R2 both OCR tokens are non-words (noise), neither offers a real alternative'
        elif t.startswith('nonword') and rk and all(x not in VOC for x in rk) and not (t=='nonword(a copy reads a word)'): rule='R2 plate OCR token is a non-word and the other copy gives no real alternative'
        elif not rk and (b=='(absent)' or u=='(absent)'): rule='R3 one copy missed the word, the other agrees with ours'
        elif rk and all(len(x)<=2 for x in rk) : rule='R4 OCR token of one or two letters (a fragment)'
        elif rk and all((tk.startswith(x) or tk.endswith(x)) and len(x)<len(tk) for x in rk): rule='R5 OCR token is a prefix or suffix fragment of ours (line break)'
        elif t.startswith('one-copy-differs') and rk and (uk not in VOC if b=='=' else bk not in VOC): rule='R7 the differing token is a non-word (OCR noise), the other copy agrees'
    if rule: drop[rule]+=1; continue
    out.append((r['col'],r['page'],tei,b,u,t,r['ctx']))
res=[]
for col,page,tei,b,u,t,ctx in out:
    res.append((chunk_for(col,ctx,tei),col,tei,b,u,t,ctx))
res.sort(key=lambda r:(r[0],r[1]))
D='/Users/wilsonpruitt/patrologia/translate/victorine-d2/'
with open(D+'FLAGS.tsv','w') as f:
    f.write('chunk\tcolumn\tour_word\tg135_ocr\tg37_ocr\ttype\tcontext\n')
    for r in res: f.write('\t'.join(r)+'\n')
with open(D+'FLAGS-RULES.txt','w') as f:
    f.write(f'candidates from sweep: {len(rows)}\nby type: {dict(cnt)}\n')
    f.write('rules (rows dropped):\n')
    for k,v in drop.most_common(): f.write(f'  {v:5d}  {k}\n')
    f.write(f'dropped total {sum(drop.values())}\nFLAGS.tsv rows: {len(res)}\n')
print(open(D+'FLAGS-RULES.txt').read())
