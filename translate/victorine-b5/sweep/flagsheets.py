import sys,json,csv
from sweep import *
CP=['pl175-g135','pl175-g37','pl175-u175','pl175-uv175']
rows=[]; n=0
for idno in WORKS:
    T,fl=run(idno); cache={}
    for f in fl:
        n+=1; fid=f'F{n:03d}'; pg=f['page']; i=f['i']
        A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
        reads={}
        for c in CP:
            key=(c,pg)
            if key not in cache:
                cache[key]=match_page(A,ocr_tokens(c,pg))
            read,ins=cache[key]; r=read[ai]
            txt='(absent)' if (r and r[0]=='del') else (r[1]['t'] if r and r[1] else '?')
            reads[c]=txt if not (r and r[0]=='eq') else txt+' (=)'
        rows.append([fid,idno,f['col'],f['typ'],f['tei'],f['alt'],f['ncop'],f['eq'],';'.join(x[6:] for x in f['copies'])]+[reads[c] for c in CP])
with open(S+'flags-raw.tsv','w') as o:
    o.write('id\twork\tcol\ttype\ttei\talt\tn_against\tn_agree\twhich\tg135\tg37\tu175\tuv175\n')
    for r in rows: o.write('\t'.join(map(str,r))+'\n')
print(n)
