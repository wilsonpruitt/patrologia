# P: FLAGS.tsv from sweep-data/flags.tsv by stated noise rules; adds WERNER 'ours is a non-word' rows; final chunk numbers.
import sys,csv,json,re,collections,bisect
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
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
cnt=collections.Counter(); drop=collections.Counter(); out=[]
HEADS={'cap','pars','prima','secunda','tertia','quarta','quinta','sexta','septima','octava','nona','decima'}
for r in rows:
    t=r['type']; cnt[t]+=1
    tei,b,u=r['tei'],r['b54'],r['u176']; bk,uk,tk=fold(b),fold(u),fold(tei)
    rule=None
    if t.startswith('b54-differs') or t=='negative':
        if tk in ('cap','pars') or re.fullmatch(r'[IVXLC]+[).,]*',tei): 
            if t!='negative': rule='R1 head / chapter numeral (CAP., PARS, roman numerals): OCR garbles them systematically'
        if not rule and b not in ('(absent)','=') and bk and bk not in VOC and (u=='=' or uk==tk or (uk not in VOC) or u=='(absent)'):
            rule='R2 plate OCR token is a non-word and the reprint gives no real alternative'
        if not rule and b=='(absent)' and (u=='=' or uk==tk):
            rule='R3 plate OCR missed the word, the reprint agrees with ours'
        if not rule and b not in ('(absent)','=') and bk and len(bk)<=2 and tk!=bk and tk.startswith(bk[:1]) and u in ('=',) :
            rule='R4 plate OCR token of one or two letters (a fragment), reprint agrees'
        if not rule and b not in ('(absent)','=') and bk and (tk.startswith(bk) or tk.endswith(bk)) and len(bk)<len(tk) and u in ('=',):
            rule='R5 plate OCR token is a prefix or suffix fragment of ours (line break), reprint agrees'
    elif t.startswith('u176-differs'):
        if u=='(absent)' : rule='R6 reprint OCR missed the word, plate OCR agrees'
        elif uk and uk not in VOC: rule='R7 reprint token is a non-word (reprint OCR noise), plate OCR agrees'
        elif uk and (tk.startswith(uk) or tk.endswith(uk)) and len(uk)<len(tk) and len(uk)<=3: rule='R8 reprint token is a short fragment of ours'
    elif t.startswith('nonword(plate OCR agrees)'):
        k=tk
        if len(k)>=6 and stem(k) in STEMS and stem(k)!=k: rule='R9 ours is a non-word of the vocabulary list but an inflection of a stem the list holds; both OCRs agree'
    if rule: drop[rule]+=1; continue
    out.append((r['col'],r['page'],tei,b,u,t,r['ctx']))
# WERNER
W=list(csv.DictReader(open('/Users/wilsonpruitt/patrologia/translate/victorine-c5/WERNER.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
wn=[w for w in W if w['sort'].startswith('A OURS IS A NON-WORD')]
have={(o[0],fold(o[2])) for o in out}
added=0; werner_by={}
for w in wn:
    m=re.search(r'\[\[(.*?)\]\]',w['our_words (context; differing words in [[ ]])'])
    seg=m.group(1) if m else ''
    ctx=re.sub(r'\[\[|\]\]','',w['our_words (context; differing words in [[ ]])'])
    werner_by[(w['our_col'],fold(seg.split()[0]) if seg else '')]=w
    nonw=[x for x in seg.split() if not isw(x)]
    word=nonw[0] if nonw else (seg.split()[0] if seg else '')
    if (w['our_col'],fold(word)) in have:
        continue
    out.append((w['our_col'],str((int(w['our_col'][:4])//2)*2+1),word,'','','werner-nonword (his words: '+w['his_words']+')',ctx)); added+=1
res=[]
for col,page,tei,b,u,t,ctx in out:
    res.append((chunk_for(col,ctx,tei),col,tei,b,u,t,ctx))
res.sort(key=lambda r:(r[0],r[1]))
with open('/Users/wilsonpruitt/patrologia/translate/victorine-c5/FLAGS.tsv','w') as f:
    f.write('chunk\tcolumn\tour_word\tb54_ocr\treprint_ocr\ttype\tcontext\n')
    for r in res: f.write('\t'.join(r)+'\n')
with open('/Users/wilsonpruitt/patrologia/translate/victorine-c5/FLAGS-RULES.txt','w') as f:
    f.write(f'candidates from sweep: {len(rows)}\nby type: {dict(cnt)}\n')
    f.write('rules (rows dropped):\n')
    for k,v in drop.most_common(): f.write(f'  {v:5d}  {k}\n')
    f.write(f'dropped total {sum(drop.values())}\nWERNER "ours is a non-word" rows: {len(wn)}, added as new rows: {added}, already in flags: {len(wn)-added}\n')
    f.write(f'FLAGS.tsv rows: {len(res)}\n')
print(open('/Users/wilsonpruitt/patrologia/translate/victorine-c5/FLAGS-RULES.txt').read())
