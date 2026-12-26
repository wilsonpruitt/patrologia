import sys,csv,re
from sweep import *
T=tei_tokens('11552')
rows={r['id']:r for r in csv.DictReader(open(S+'flags-raw.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
for fid in sys.argv[1:]:
    r=rows[fid]; i=int(r['tokidx'])
    # tokens list here includes empty-fold tokens? run() filters; replicate
    TT=[t for t in T if fold(t['t'])]
    print(fid,r['col'],r['type'],'TEI=',r['tei'],'alt=',r['alt'],'|',' '.join(t['t'] for t in TT[max(0,i-9):i+10]))
