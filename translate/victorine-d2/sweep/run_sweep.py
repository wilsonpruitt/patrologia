# D2 sweep: OCR of g135 and g37 (two copies of the 1879 printing; no control) against the patched slice, sheet by sheet.
# -> sweep-data/flags.tsv (candidates) and sweep-data/tokstat.json (per token: status in each copy), used also by NAMES and NUMBERS.
import sys,json,re,csv,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sweeplib import *
T=tei_tokens('90021')
for i,t in enumerate(T): t['k']=fold(t['t']); t['i']=i
T=[t for t in T if t['k']]
pages=sorted(set(t['page'] for t in T)); copies=['g135','g37']
if os.environ.get('PAGES'): pages=[int(x) for x in os.environ['PAGES'].split(',')]
OUT=os.environ.get('OUT','flags.tsv')
rows=[]; skipped=[]; tokstat={}
def real(x): return VOC.get(x,0)>=2
for pg in pages:
    A=[t for t in T if t['page']==pg]; n=len(A)
    per={}
    for c in copies:
        try: B=ocr_tokens(c,pg)
        except Exception as e: B=None
        if B is None: continue
        per[c]=match_page(A,B)
    if len(per)<2: skipped.append(pg); continue
    for i,a in enumerate(A):
        ka=a['k']; st={}
        for c in copies:
            r=per[c][0][i]
            if r is None: st[c]=('?','','')
            elif r[0]=='eq': st[c]=('eq',r[1]['t'],ka)
            elif r[0]=='rep': st[c]=('rep',r[1]['t'],r[1]['k'])
            else: st[c]=('del','','')
        tokstat[a['i']]=[st[c][0]+':'+st[c][1] for c in copies]
        x,y=st['g135'],st['g37']
        tnon=VOC.get(ka,0)<2 and not re.fullmatch(r'[ivxlcdm\d]+',ka)
        typ=None
        repx=x[0]=='rep' and (real(x[2]) or tnon); repy=y[0]=='rep' and (real(y[2]) or tnon)
        okx=not(x[0]=='rep' and conf(x[2])==conf(ka) and VOC.get(ka,0)>3*VOC.get(x[2],0)); oky=not(y[0]=='rep' and conf(y[2])==conf(ka) and VOC.get(ka,0)>3*VOC.get(y[2],0))
        if x[0]=='rep' and y[0]=='rep' and x[2]==y[2] and (real(x[2]) or tnon) and (okx or oky): typ='both-copies-differ(same reading)'
        elif x[0]=='rep' and y[0]=='rep' and (real(x[2]) or real(y[2])) and (okx and oky): typ='both-copies-differ(readings differ)'
        elif tnon and (x[0]=='rep' and real(x[2]) or y[0]=='rep' and real(y[2])): typ='nonword(a copy reads a word)'
        elif tnon and x[0]=='eq' and y[0]=='eq' and not re.fullmatch(r'[ivxlcdm\d]+',ka): typ='nonword(both OCR agree)'
        elif tnon and (x[0] in('rep','del') or y[0] in('rep','del')): typ='nonword'
        elif ka in NEG and (x[0]!='eq' or y[0]!='eq') and (x[0]=='rep' or y[0]=='rep' or x[0]=='del' and y[0]=='del'): typ='negative'
        elif (x[0]=='rep' and real(x[2]) and okx and y[0]=='eq' and VOC.get(ka,0)>=2 and ka not in SMALL) or (y[0]=='rep' and real(y[2]) and oky and x[0]=='eq' and VOC.get(ka,0)>=2 and ka not in SMALL): typ='one-copy-differs(ours a word)'
        if typ is None and x[0]=='del' and y[0]=='del' and len(ka)>=3 and not re.fullmatch(r'[ivxlcdm\d]+',ka):
            rd=per['g135'][0]
            if i>0 and i+1<n and rd[i-1] and rd[i+1] and rd[i-1][0]=='eq' and rd[i+1][0]=='eq': typ='tei-extra-word(absent in both)'
        if typ:
            ctx=' '.join(q['t'] for q in A[max(0,i-4):i+5])
            f=lambda s: s[1] if s[0]=='rep' else ('(absent)' if s[0]=='del' else '=')
            rows.append([a['col'],pg,a['i'],a['t'],f(x),f(y),typ,ctx])
    for pos in range(1,n):
        agg={}
        for c in copies:
            read,ins=per[c]
            if pos in ins and read[pos-1] and read[pos-1][0]=='eq' and read[pos] and read[pos][0]=='eq':
                k=' '.join(q['k'] for q in ins[pos]); agg[c]=(k,' '.join(q['t'] for q in ins[pos]))
        if len(agg)==2 and agg['g135'][0]==agg['g37'][0] and all(VOC.get(q,0)>=2 for q in agg['g135'][0].split()) and len(agg['g135'][0].split())<=4:
            rows.append([A[pos-1]['col'],pg,A[pos-1]['i'],A[pos-1]['t'],'+'+agg['g135'][1],'+'+agg['g37'][1],'plate-has-words-TEI-lacks',' '.join(q['t'] for q in A[max(0,pos-4):pos+4])])
with open(S+OUT,'w') as o:
    w=csv.writer(o,delimiter='\t'); w.writerow(['col','page','tokidx','tei','g135','g37','type','ctx']); w.writerows(rows)
json.dump(tokstat,open(S+'tokstat.json','w'))
print(len(T),len(rows),collections.Counter(r[6] for r in rows),'skipped pages',skipped)
