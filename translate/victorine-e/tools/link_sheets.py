# From pagemap-<copy>.tsv (OCR overlap of each rendered PDF page with the TEI sheets) make: PAGE-MAP.tsv; raw/scans/victorine-e/<copy>/c<odd>.png (hard link of the PDF-page PNG) and sweep-data/ocr/<copy>/c<odd>.json.
import csv,os,sys,json,collections,shutil
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-e/'; F='/Users/wilsonpruitt/patrologia/translate/victorine-e/'
ALL=list(range(899,1211,2))
res={}
for copy in [c for c in ('a54','g79') if os.path.exists(R+f'sweep-data/pagemap-{c}.tsv')]:
    rows=list(csv.DictReader(open(R+f'sweep-data/pagemap-{copy}.tsv'),delimiter='\t'))
    pages=[(int(r['pdfpage']),int(r['best_sheet']),float(r['score']),int(r['nwords'])) for r in rows]
    pm={p:(s,sc,nw) for p,s,sc,nw in pages}
    hits=collections.defaultdict(list)       # sheet -> [(pdfpage,score)]
    for p,(s,sc,nw) in pm.items():
        if sc>=0.45: hits[s].append((p,sc))
    # sparse sheets (title page, last sheet): infer from neighbours
    for p,(s,sc,nw) in sorted(pm.items()):
        if sc<0.45 and p-1 in pm and p+1 in pm and pm[p-1][1]>=0.45 and pm[p+1][1]>=0.45 and pm[p+1][0]-pm[p-1][0]==4 and pm[p-1][0]+2 not in hits:
            hits[pm[p-1][0]+2].append((p,0.0)); 
    for s_ in (899,1209):
        if not hits.get(s_):
            nb=s_+2 if s_==899 else s_-2
            if hits.get(nb):
                pnb=max(hits[nb],key=lambda x:(x[1],-x[0]))[0]; cand=pnb-1 if s_==899 else pnb+1
                if cand in pm and pm[cand][1]<0.45: hits[s_].append((cand,0.0))
    res[copy]=hits
    # also the sheet just before the first and after the last printed page
    os.makedirs(R+copy,exist_ok=True); os.makedirs(R+f'sweep-data/ocr/{copy}',exist_ok=True)
rows=[]; miss={'a54':[], 'g79':[]}; rep={'a54':[], 'g79':[]}
for s in ALL:
    line=[str(s),f'{s}/{s+1}']; rem=[]
    for copy in [c for c in ('a54','g79') if c in res]:
        h=sorted(res[copy].get(s,[]),key=lambda x:(-x[1],x[0]))
        # first occurrence in the sequence is the one used (a repeat comes later in the PDF)
        hs=sorted(res[copy].get(s,[]),key=lambda x:x[0])
        if not h: line+=['-','-']; miss[copy].append(s); rem.append(f'MISSING FROM {copy}'); continue
        use=max(hs,key=lambda x:(x[1],-x[0]))[0] if len(hs)>1 else hs[0][0]
        if len(hs)>1: rep[copy].append((s,[p for p,_ in hs])); rem.append(f'{copy} REPEATS: PDF pages '+','.join(str(p) for p,_ in hs)+f' (used {use})')
        K=2*use-s
        line+=[str(use),str(K)]
        src=R+f'pdfp/{copy}/p{use:03d}.png'; dst=R+f'{copy}/c{s:04d}.png'
        if not os.path.exists(dst) and os.path.exists(src): os.link(src,dst)
        oj=R+f'sweep-data/ocrp/{copy}/p{use:03d}.json'; dj=R+f'sweep-data/ocr/{copy}/c{s:04d}.json'
        if os.path.exists(oj) and not os.path.exists(dj): shutil.copy(oj,dj)
    line.append('; '.join(rem)); rows.append(line)
with open(F+'PAGE-MAP.tsv','w') as o:
    o.write('sheet(odd col)\tcols\ta54_pdf_page\ta54_K\tg79_pdf_page\tg79_K\tremark\n')
    for r in rows: o.write('\t'.join(r)+'\n')
open(R+'PAGE-MAP.tsv','w').write(open(F+'PAGE-MAP.tsv').read())
json.dump({'miss':miss,'rep':rep},open(R+'sweep-data/mapsummary.json','w'))
open(R+'sweep-data/a54-missing.txt','w').write(','.join(map(str,miss['a54'])) or '0')
print('a54 missing',miss['a54'],'repeats',rep['a54']); print('g79 missing',miss['g79'],'repeats',rep['g79'])
