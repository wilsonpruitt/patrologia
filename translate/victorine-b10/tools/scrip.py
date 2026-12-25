import re,json,html,sys,difflib,unicodedata
from collections import defaultdict
ROOT='/Users/wilsonpruitt/patrologia/'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','e').replace('œ','e').replace('ae','e').replace('oe','e').replace('j','i').replace('v','u')
    s=re.sub(r'[^a-z ]',' ',s); return s.split()
V=[]
for l in open(ROOT+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    r,t=l.rstrip('\n').split('\t',1); V.append((r,norm(t)))
idx=defaultdict(set)
for k,(r,w) in enumerate(V):
    for i in range(len(w)-2): idx[tuple(w[i:i+3])].add(k)
raw=open(ROOT+'sources/pl/tei/11530.xml',encoding='utf-8').read()
cur=raw
for p in json.load(open(ROOT+'data/tei-patches/11530.json'))['patches']: cur=cur.replace(p['find'],p['replace'],1)
body=cur[cur.index('<body'):]
# strip heads
body=re.sub(r'<head[^>]*>.*?</head>','',body,flags=re.S)
col='0887C'; out=[]
pos=0
items=[]
for m in re.finditer(r'<pb n="([^"]+)"/>|<hi>(.*?)</hi>|<note>(.*?)</note>',body,re.S):
    if m.group(1): col=m.group(1); continue
    if m.group(2) is not None:
        inner=m.group(2); nt=re.findall(r'<note>(.*?)</note>',inner,re.S)
        txt=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<note>.*?</note>','',inner,flags=re.S)))
        items.append(['hi',col,re.sub(r'\s+',' ',txt).strip(),re.sub(r'\s+',' ',nt[0]).strip() if nt else None,m.end()])
    elif m.group(3) is not None:
        items.append(['note',col,None,re.sub(r'\s+',' ',m.group(3)).strip(),m.end()])
res=[]
for k,it in enumerate(items):
    if it[0]!='hi': continue
    loc=it[3]
    if loc is None and k+1<len(items) and items[k+1][0]=='note' and items[k+1][4]-it[4]<40: loc=items[k+1][3]
    w=norm(it[2])
    if len(w)<3: continue
    hits=defaultdict(int)
    for i in range(len(w)-2):
        for v in idx.get(tuple(w[i:i+3]),()): hits[v]+=1
    best=sorted(hits.items(),key=lambda a:-a[1])[:6]
    res.append(dict(col=it[1],loc=loc,quote=it[2],words=len(w),best=[(V[v][0],c) for v,c in best],hits={V[v][0]:c for v,c in best}))
json.dump(res,open('/private/tmp/claude-501/s/826141793762/scratchpad/vicB19/scrip.json','w'),ensure_ascii=False,indent=0)
print(len(res), sum(1 for r in res if r['loc']))
