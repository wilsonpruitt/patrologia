# P: PACKAGES.tsv + FLAGS2-A..F.tsv from FLAGS.tsv
import csv,sys,re,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
from lib import *
F='/Users/wilsonpruitt/patrologia/translate/victorine-c5/'
fl=list(csv.DictReader(open(F+'FLAGS.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
W=list(csv.DictReader(open(F+'WERNER.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
wk=collections.defaultdict(list)
for w in W:
    ctx=w['our_words (context; differing words in [[ ]])']
    for m in re.finditer(r'\[\[(.*?)\]\]',ctx):
        for x in m.group(1).split(): wk[(w['our_col'][:4],fold(x))].append(f"{w['sort'][:1]}: his '{w['his_words']}' [{w['kind']}]")
P=[('A',187,262),('B',263,316),('C',317,362),('D',373,450),('E',451,532),('F',533,618)]
words=collections.Counter()
for k,w,c,ch in our_stream(): 
    if c: words[int(c[:4])]+=1
chunks=collections.defaultdict(set)
for k,w,c,ch in our_stream():
    if c: chunks[int(c[:4])].add(ch)
pk=lambda n:[p for p,a,b in P if a<=n<=b+1 and not (n==b+1 and False)]
def pack(n):
    for p,a,b in P:
        if a<=n<=b: return p
    return None
rows=[]; stats={p:dict(flags=0,words=0,chunks=set()) for p,_,_ in P}
for n,c in words.items():
    p=pack(n)
    if p: stats[p]['words']+=c; stats[p]['chunks']|=chunks[n]
for r in fl:
    p=pack(int(r['column'][:4]))
    if p: stats[p]['flags']+=1
with open(F+'PACKAGES.tsv','w') as f:
    f.write('package\tfirst_col\tlast_col\tsheets\tchunks\twords\tflags\n')
    for p,a,b in P:
        s=stats[p]; ch=sorted(s['chunks'])
        f.write(f"{p}\t{a:04d}\t{b:04d}\t{(b-a+1)//2+ (1 if (b-a+1)%2 else 0)}\t{ch[0]}-{ch[-1]} ({len(ch)})\t{s['words']}\t{s['flags']}\n")
for p,a,b in P:
    with open(F+f'FLAGS2-{p}.tsv','w') as f:
        f.write('column\tchunk\tour_words\tb54_ocr\treprint_ocr\twerner\tverdict\n')
        for r in fl:
            n=int(r['column'][:4])
            if pack(n)!=p: continue
            ww='; '.join(wk.get((r['column'][:4],fold(r['our_word'])),[]))
            f.write('\t'.join([r['column'],r['chunk'],(r['our_word']+' :: '+(r.get('context') or '')),(r['b54_ocr'] or ''),(r['reprint_ocr'] or ''),ww,''])+'\n')
print(open(F+'PACKAGES.tsv').read())
