# sweep: OCR of a54 (control) and g79 (reprint) against the patched TEI, sheet by sheet. -> sweep-data/flags.tsv
import sys,json,re,csv,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sweeplib import *
T=tei_tokens('90031')                       # uses sweep-data/patched.xml
for i,t in enumerate(T): t['k']=fold(t['t']); t['i']=i
T=[t for t in T if t['k']]
pages=sorted(set(t['page'] for t in T)); copies=['a54','g79']
if os.environ.get('PAGES'): pages=[int(x) for x in os.environ['PAGES'].split(',')]
OUT=os.environ.get('OUT','flags.tsv')
rows=[]; skipped=[]; tokstat={}
for pg in pages:
    A=[t for t in T if t['page']==pg]; n=len(A)
    per={}
    for c in copies:
        try: B=ocr_tokens(c,pg)
        except Exception as e: B=None
        if B is None: continue
        per[c]=match_page(A,B)+(set(b['k'] for b in B),)
    if 'a54' not in per: skipped.append(pg); continue
    def coord(c,i):
        if c not in per: return ''
        read=per[c][0]
        for j in range(i,-1,-1):
            r=read[j]
            if r and r[0] in('eq','rep'):
                w=r[1]; return f"{w['x']},{w['y']},{w['w']},{w['ht']}"
        return ''
    for i,a in enumerate(A):
        ka=a['k']; st={}
        for c,(read,ins,bag) in [(c,(v[0],v[1],v[2])) for c,v in per.items()]:
            r=read[i]
            if r is None: st[c]=('?','')
            elif r[0]=='eq': st[c]=('eq','')
            elif r[0]=='rep': st[c]=('rep',r[1]['t'],r[1]['k'])
            else: st[c]=('del','')
        b=st.get('a54',('?','')); u=st.get('g79',('?',''))
        tokstat[a['i']]=[b[0]+':'+(b[1] if len(b)>1 else ''),u[0]+':'+(u[1] if len(u)>1 else '')]
        typ=None
        def real(x): return VOC.get(x,0)>=2
        tnon=VOC.get(ka,0)<2 and not re.fullmatch(r'[ivxlcdm\d]+',ka)
        if b[0]=='rep' and (real(b[2]) or tnon) and not (conf(b[2])==conf(ka) and VOC.get(ka,0)>3*VOC.get(b[2],0)):
            typ='a54-differs'+('+g79-same' if u[0]=='rep' and u[2]==b[2] else '')
        elif tnon and b[0] in('rep','del') : typ='nonword'
        elif tnon and u[0]=='rep' and real(u[2]): typ='nonword(g79 reads a word)'
        elif ka in NEG and (b[0]!='eq' or u[0]!='eq') and (b[0]=='rep' or u[0]=='rep' or b[0]=='del' and u[0]=='del'): typ='negative'
        elif u[0]=='rep' and real(u[2]) and b[0]=='eq' and ka in SMALL|{'et'}: typ=None
        elif u[0]=='rep' and b[0]=='eq' and real(u[2]) and not real(ka): typ='g79-only(nonword in TEI)'
        if typ is None and tnon and b[0]=='eq' and not re.fullmatch(r'[ivxlcdm\d]+',ka): typ='nonword(plate OCR agrees)'
        if typ is None and u[0]=='rep' and b[0]=='eq' and real(u[2]) and ka not in SMALL and VOC.get(ka,0)>=2 and u[2]!=ka: typ='g79-differs(ours a word)'
        if typ is None and b[0]=='del' and u[0]=='del' and len(ka)>=3 and not re.fullmatch(r'[ivxlcdm\d]+',ka):
            read=per['a54'][0]
            if i>0 and i+1<n and read[i-1] and read[i+1] and read[i-1][0]=='eq' and read[i+1][0]=='eq': typ='tei-extra-word(absent in both)'
        if typ:
            ctx=' '.join(x['t'] for x in A[max(0,i-4):i+5])
            rows.append([a['col'],pg,a['i'],a['t'],b[1] if b[0]=='rep' else ('(absent)' if b[0]=='del' else '='),u[1] if u[0]=='rep' else ('(absent)' if u[0]=='del' else '='),typ,ctx,coord('a54',i),coord('g79',i)])
    # plate has words our file lacks: inserts agreed by both copies
    if 'g79' in per:
        for pos in range(1,n):
            agg={}
            for c in copies:
                read,ins,bag=per[c]
                if pos in ins and 0<pos<n and read[pos-1] and read[pos-1][0]=='eq' and read[pos] and read[pos][0]=='eq':
                    k=' '.join(x['k'] for x in ins[pos]); agg[c]=(k,' '.join(x['t'] for x in ins[pos]))
            if len(agg)==2 and agg['a54'][0]==agg['g79'][0] and all(VOC.get(x,0)>=2 for x in agg['a54'][0].split()) and len(agg['a54'][0].split())<=4:
                rows.append([A[pos-1]['col'],pg,A[pos-1]['i'],A[pos-1]['t'],'+'+agg['a54'][1],'+'+agg['g79'][1],'plate-has-words-TEI-lacks',' '.join(x['t'] for x in A[max(0,pos-4):pos+4]),'',''])
with open(S+OUT,'w') as o:
    w=csv.writer(o,delimiter='\t'); w.writerow(['col','page','tokidx','tei','a54','g79','type','ctx','a54xy','g79xy']); w.writerows(rows)
print(len(T),len(rows),collections.Counter(r[6] for r in rows),'skipped pages',skipped)
json.dump(tokstat,open(S+'tokstat.json','w'))
