# indents.py: paragraph-indent lines found by OCR geometry on s262 vs <p> openings in the patched TEI
import json,re,html,collections,sys
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c4/sweep-data/'
from common import fold
t=open(S+'patched.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
# TEI paragraph openers: first 3 folded words after <p> (skipping tags)
tei=[]
for m in re.finditer(r'<p>(.*?)(?=<p>|</div|<div)',b,flags=re.S):
    txt=html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))).split()
    if txt: tei.append(' '.join(fold(w) for w in txt[:3] if fold(w)))
teiset=collections.Counter(tei)
rows=[]
for p in range(263,406,2):
    d=json.load(open(S+f'ocr/pl196-s262/c{p:04d}.json'))
    lines=collections.defaultdict(list)
    for w in d['words']: lines[(w['h'],w['b'],w['l'])].append(w)
    for h in (0,1):
        L=[sorted(v,key=lambda w:w['x']) for k,v in lines.items() if k[0]==h]
        xs=[l[0]['x'] for l in L if len(l)>=4]
        if not xs: continue
        c=collections.Counter((x//10)*10 for x in xs); x0=c.most_common(1)[0][0]
        for l in sorted(L,key=lambda l:l[0]['y']):
            if len(l)>=3 and 45<=l[0]['x']-x0<=130:
                words=' '.join(fold(w['t']) for w in l[:3] if fold(w['t']))
                rows.append((p+h,l[0]['y'],words,' '.join(w['t'] for w in l[:5])))
print(len(rows),'indent lines;',len(tei),'TEI <p>')
# match
tl=[x for x in tei]
import difflib
unm=[]
for p,y,words,raw in rows:
    best=max((difflib.SequenceMatcher(None,words,x).ratio() for x in set(tl)),default=0)
    if best<0.6: unm.append((p,y,raw,round(best,2)))
print('indent lines with no TEI paragraph opener:',len(unm))
for u in unm: print(u)
