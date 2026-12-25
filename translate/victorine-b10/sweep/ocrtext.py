# usage: ocrtext.py <copy> <odd page> [grep]  -> OCR text lines of the page (two halves) 
import sys,json,re
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b10/sweep-data/ocr/'
c,p=sys.argv[1],sys.argv[2]; g=sys.argv[3] if len(sys.argv)>3 else None
d=json.load(open(S+f'pl196-{c}/c{p}.json')); lines={}
for w in d['words']: lines.setdefault((w['h'],w['b'],w['l']),[]).append(w['t'])
for k in sorted(lines):
    s=' '.join(lines[k])
    if g is None or re.search(g,s): print(k[0],s)
