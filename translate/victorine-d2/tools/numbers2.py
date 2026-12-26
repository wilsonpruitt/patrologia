# D2: NUMBERS.tsv = every number word of the patched slice, with the print check on BOTH copies (g135, g37 OCR of the same token).
import sys,re,json,unicodedata
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2'); sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2/sweep')
from lib import SD,F,our_stream
import sweeplib
src=open(F+'tools/numbers1.py').read(); exec(src[:src.index('rows=[]')].split("toks=json.load")[0]+"\n"+src[src.index('def fold'):src.index('rows=[]')])
T=sweeplib.tei_tokens('90021'); TS=json.load(open(SD+'tokstat.json'))
S=our_stream(); 
import collections
rows=[]
for i,t in enumerate(T):
    f=fold(t['t'])
    if not rx.match(f): continue
    st=TS.get(str(i))
    if not st: continue
    a=st[0].split(':',1); b=st[1].split(':',1)
    def show(x): return {'eq':'agrees','del':'(not read)'}.get(x[0],'prints/reads '+x[1])
    if a[0]=='eq' and b[0]=='eq': verdict='print agrees (both copies)'
    elif (a[0]=='eq' and b[0]=='del') or (b[0]=='eq' and a[0]=='del'): verdict='print agrees (one copy; the other OCR missed it)'
    else:
        ra=a[1] if a[0]=='rep' else ''; rb=b[1] if b[0]=='rep' else ''
        rr=[x for x in (ra,rb) if x]
        okr=[x for x in rr if rx.match(fold(x))]
        verdict='print OK, OCR noise in a copy (g135 '+show(a)+' / g37 '+show(b)+')'
        same=ra and rb and fold(ra)==fold(rb) and fold(ra)!=f
        if any(rx.match(fold(x)) and fold(x)!=f for x in rr) or (same and len(fold(ra))>=5 and re.fullmatch(r'[A-Za-z]+[.,;:]?',ra) and abs(len(fold(ra))-len(f))<=2):
            verdict='CHECK: g135 '+show(a)+' / g37 '+show(b)
        OVR={('0728C','quadringenti'):'DIFFERS ON THE PRINT (seen enlarged, g135 PDF p443, sheet 727/728 crop): the print reads quadraginti decem (1 Esdr. i, Vulgate quadringenti decem); ours quadringenti kept (construes; RULING: variant listed, VARIANTS.tsv)'}
        verdict=OVR.get((t['col'],t['t'].strip('.,;:()')),verdict)
    ctx=' '.join(x['t'] for x in T[max(0,i-6):i])+' [['+t['t']+']] '+' '.join(x['t'] for x in T[i+1:i+8])
    unit=' '.join(x['t'] for x in T[i+1:i+3])
    rows.append((t['col'],t['t'].strip('.,;:()'),cls(f),unit,verdict,ctx))
with open(F+'NUMBERS.tsv','w') as o:
    o.write('column\tword as printed in our file\tclass\tunit (next two words)\tprint check (g135 + g37 OCR)\tcontext\n')
    for r in rows: o.write('\t'.join(r)+'\n')
c=collections.Counter(r[4].split(' (')[0].split(':')[0] for r in rows); print(len(rows),c)
