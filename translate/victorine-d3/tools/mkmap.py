# D3: map PDF pages -> odd sheet column by overlap of OCR words with the TEI words of each sheet. out: pagemap-<copy>.tsv
import sys,json,re,glob,os,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d3/sweep')
from sweeplib import *
T=tei_tokens('90031')
sheets=collections.defaultdict(set)
for t in T:
    k=fold(t['t'])
    if len(k)>=4: sheets[t['page']].add(k)
for copy in sys.argv[1:]:
    rows=[]
    for f in sorted(glob.glob(S+f'ocrp/{copy}/p*.json')):
        p=int(re.search(r'p(\d+)',f)[1]); d=json.load(open(f))
        ws=set(fold(w['t']) for w in d['words'] if len(fold(w['t']))>=4)
        sc=sorted(((len(ws&v)/max(1,len(ws)),pg) for pg,v in sheets.items()),reverse=True)[:2]
        rows.append((p,sc[0][1],round(sc[0][0],2),sc[1][1],round(sc[1][0],2),len(ws)))
    with open(S+f'pagemap-{copy}.tsv','w') as o:
        o.write('pdfpage\tbest_sheet\tscore\tsecond\tscore2\tnwords\n')
        for r in rows: o.write('\t'.join(map(str,r))+'\n')
    print(copy,len(rows))
