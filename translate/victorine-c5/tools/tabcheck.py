# P: table check. ours: CAP items per column marker in patched.xml (list items); plate: OCR lines whose first token looks like CAP. 
import re,json,sys,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5/sweep')
t=open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/sweep-data/patched.xml',encoding='utf-8').read()
body=t[t.index('<body'):]
# split by pb, track items
cur=None; cnt=collections.OrderedDict(); seq=collections.OrderedDict()
for part in re.split(r'(<pb n="[^"]*"/>)',body):
    m=re.fullmatch(r'<pb n="([^"]*)"/>',part)
    if m: cur=m.group(1); continue
    if cur is None: continue
    for it in re.findall(r'<item>(.*?)</item>',part,re.S):
        mm=re.match(r'\s*(?:<[^>]+>)*CAP\.\s*([IVXLC]+)\.',it)
        if mm: cnt[cur]=cnt.get(cur,0)+1; seq.setdefault(cur,[]).append(mm.group(1))
pages=collections.OrderedDict()
for c,n in cnt.items():
    p=int(re.match(r'\d+',c).group()); p=p if p%2 else p-1
    pages[p]=pages.get(p,0)+n
import subprocess
for p,n in pages.items():
    if not (175<=p<=181 or 363<=p<=373): continue
    d=json.load(open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/sweep-data/ocr/b54/c{p:04d}.json'))
    k=0
    for half in (0,1):
        ws=sorted([w for w in d['words'] if w['h']==half],key=lambda w:w['y']+w['ht']/2)
        lines=[];cur2=[]
        for w in ws:
            c=w['y']+w['ht']/2
            if cur2 and abs(c-sum(x['y']+x['ht']/2 for x in cur2)/len(cur2))>14: lines.append(cur2);cur2=[]
            cur2.append(w)
        if cur2: lines.append(cur2)
        for l in lines:
            l=sorted(l,key=lambda x:x['x'])
            toks=[w['t'] for w in l]
            for i,tk in enumerate(toks[:6]):
                if re.fullmatch(r'(?:C|G)[a-z]?[pvr»i]\.?|C[a-z]{1,2}\.?|Ci».|Ca».',tk) and i+1<len(toks) and re.fullmatch(r'[IVXLCHMl|]+[.,]?',toks[i+1]):
                    k+=1;break
    print(p,'ours',n,'plate OCR lines',k)
print('---- numeral sequences')
def plate(p):
    d=json.load(open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/sweep-data/ocr/b54/c{p:04d}.json'))
    out=[]
    for half in (0,1):
        ws=sorted([w for w in d['words'] if w['h']==half],key=lambda w:w['y']+w['ht']/2)
        lines=[];cur2=[]
        for w in ws:
            c=w['y']+w['ht']/2
            if cur2 and abs(c-sum(x['y']+x['ht']/2 for x in cur2)/len(cur2))>14: lines.append(cur2);cur2=[]
            cur2.append(w)
        if cur2: lines.append(cur2)
        for l in lines:
            l=sorted(l,key=lambda x:x['x']); toks=[w['t'] for w in l]
            for i,tk in enumerate(toks[:6]):
                if re.fullmatch(r'(?:C|G)[a-z]?[pvr»i]\.?|C[a-z]{1,2}\.?|Ci».|Ca».',tk) and i+1<len(toks) and re.fullmatch(r'[IVXLCHMl|]+[.,]?',toks[i+1]):
                    out.append(toks[i+1].strip('.,')); break
    return out
oursp=collections.OrderedDict()
for c,s in seq.items():
    p=int(re.match(r'\d+',c).group()); p=p if p%2 else p-1; oursp.setdefault(p,[]).extend(s)
for p in oursp:
    if not (175<=p<=181 or 363<=p<=373): continue
    a=oursp[p]; b=plate(p)
    print(p,'OURS ',' '.join(a)); print(p,'PLATE',' '.join(b))
