# s262diff.py: places where the s262 (control, 1855) OCR differs from our (patched) file. -> sweep-data/s262diff.tsv
import sys,json,re,csv
from sweep import *
def run():
    T=tei_tokens('11552')
    for t in T: t['k']=fold(t['t'])
    T=[t for t in T if t['k']]
    pages=sorted(set(t['page'] for t in T)); rows=[]
    for pg in pages:
        idx=[i for i,t in enumerate(T) if t['page']==pg]
        A=[T[i] for i in idx]; n=len(A)
        try: B=ocr_tokens('pl196-s262',pg)
        except Exception as e: print('noocr',pg); continue
        read,ins=match_page(A,B)
        eqs=[i for i,r in enumerate(read) if r and r[0]=='eq']
        lo,hi=(eqs[0],eqs[-1]) if eqs else (0,n)
        def nbeq(i):
            a=read[i-1] if i>0 else None; b=read[i+1] if i+1<n else None
            return bool(a and b and a[0]=='eq' and b[0]=='eq')
        for i,r in enumerate(read):
            ka=A[i]['k']
            if r is None or r[0]=='eq': continue
            ctx=' '.join(a['t'] for a in A[max(0,i-4):i+5])
            if r[0]=='rep':
                kb=r[1]['k']
                real=VOC.get(kb,0)>=2; tnon=VOC.get(ka,0)<2
                if (real and not (conf(kb)==conf(ka) and VOC.get(ka,0)>3*VOC.get(kb,0))) or tnon or ka in NEG or kb in NEG:
                    rows.append(['rep',A[i]['col'],pg,idx[i],A[i]['t'],r[1]['t'],'real' if real else 'nonword',ctx])
            elif r[0]=='del' and lo<=i<=hi and nbeq(i) and (len(ka)>=2) and not re.fullmatch(r'[ivxlcdm\d]+',ka):
                rows.append(['del',A[i]['col'],pg,idx[i],A[i]['t'],'','',ctx])
        for pos,lst in ins.items():
            if lo<pos<=hi+1 and len(lst)<=2 and all(VOC.get(b['k'],0)>=2 for b in lst) and pos>0 and pos<n and read[pos-1] and read[pos-1][0]=='eq' and read[pos] and read[pos][0]=='eq':
                rows.append(['ins',A[pos-1]['col'],pg,idx[pos-1],A[pos-1]['t'],' '.join(b['t'] for b in lst),'',' '.join(a['t'] for a in A[max(0,pos-4):pos+4])])
    return T,rows
if __name__=='__main__':
    T,rows=run()
    with open(S+'s262diff.tsv','w') as o:
        w=csv.writer(o,delimiter='\t'); w.writerow(['type','col','page','tokidx','tei','s262ocr','kind','ctx']); w.writerows(rows)
    from collections import Counter
    print(len(T),len(rows),Counter(r[0] for r in rows))
