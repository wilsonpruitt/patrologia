import sys,json,csv
from sweep import *
CP=['pl196-u0196','pl196-g104','pl196-cur','pl196-s262']
T,fl=run('11552')
cache={}; rows=[]
for n,f in enumerate(fl,1):
    pg=f['page']; i=f['i']
    A=[t for t in T if t['page']==pg]; ai=A.index(T[i])
    reads={}
    for c in CP:
        key=(c,pg)
        if key not in cache:
            B=ocr_tokens(c,pg); cache[key]=match_page(A,B)
        read,ins=cache[key]; r=read[ai]
        txt='(absent)' if (r and r[0]=='del') else (r[1]['t'] if r and r[1] else '?')
        reads[c]=txt+(' (=)' if (r and r[0]=='eq') else '')
    rows.append([f'F{n:03d}','11552',f['col'],f['typ'],f['tei'],f['alt'],f['ncop'],f['eq'],';'.join(x[6:] for x in f['copies']),reads['pl196-u0196'],reads['pl196-g104'],reads['pl196-cur'],reads['pl196-s262'],pg,f['i']])
with open(S+'flags-raw.tsv','w') as o:
    o.write('id\twork\tcol\ttype\ttei\talt\tn_against\tn_agree\twhich\tu0196\tg104\tcur\ts262\tpage\ttokidx\n')
    for r in rows: o.write('\t'.join(map(str,r))+'\n')
from collections import Counter
print(len(rows)); 
sel=[r for r in rows if not r[12].endswith('(=)')]
print('s262 differs from TEI',len(sel), Counter(r[3] for r in sel))
neg=[r for r in rows if r[3]=='neg1']; print('neg1',len(neg))
una=[r for r in rows if r[6]==3 and r[12].endswith('(=)')]; print('3 reprints against, s262=TEI',len(una))
