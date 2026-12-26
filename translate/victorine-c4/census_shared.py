import re,html,os,sys,collections
sys.path.insert(0,'sweep')
ROOT='/Users/wilsonpruitt/patrologia/'
def fold(s):
    import unicodedata
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')
    s=re.sub(r'[^a-z]','',s); return s.replace('ae','e').replace('oe','e')
def toks(idno,patched=None):
    t=open(ROOT+f'sources/pl/tei/{idno}.xml',encoding='utf-8').read()
    b=t[t.index('<body'):] if '<body' in t else t
    b=re.sub(r'<note>.*?</note>',' ',b,flags=re.S)
    out=[];col=None
    for p in re.split(r'(<pb n="[^"]*"/>)',b):
        m=re.fullmatch(r'<pb n="(\d+[A-D]?)"/>',p)
        if m: col=m.group(1); continue
        for w in html.unescape(re.sub(r'<[^>]+>',' ',p)).split():
            k=fold(w)
            if k: out.append((k,w,col))
    return out
A=toks('11552')
NAME={'8490':'Bede Explanatio Apoc.','9078':'Haymo Expositio in Apoc.','10724':'Anselm Laon Enarrationes in Apoc.','8977':'Glossa Apocalypsis','8677':'Alcuin Comm. in Apoc.','7896':'Primasius','6801':'Victorinus','10882':'Rupert','10813':'Bruno Astensis','11740':'Martin of Leon','7014':'auctor incertus 7014','7316':'auctor incertus 7316','7223':'Jerome'}
K=8
idx=collections.defaultdict(list)
for i in range(len(A)-K+1):
    idx[tuple(a[0] for a in A[i:i+K])].append(i)
ids=[str(i) for i in list(range(11052,11094))+list(range(11552,11557))]+['8490','9078','10724','8977','8677','7896','6801','10882','10813','11740','7014','7316','7223']
ids=[i for i in ids if i!='11552' and os.path.exists(ROOT+f'sources/pl/tei/{i}.xml')]
res=[]
for idno in ids:
    B=toks(idno)
    diag={}
    runs=[]
    last={}
    for j in range(len(B)-K+1):
        key=tuple(b[0] for b in B[j:j+K])
        for i in idx.get(key,()):
            d=i-j
            if d in last and last[d][1]==j-1:
                last[d][1]=j
            else:
                if d in last: runs.append((d,last[d][0],last[d][1]))
                last[d]=[j,j]
    for d,v in last.items(): runs.append((d,v[0],v[1]))
    for d,j0,j1 in runs:
        n=j1-j0+K; i0=j0+d
        res.append((n,idno,A[i0][2],B[j0][2],' '.join(a[1] for a in A[i0:i0+10])))
res.sort(key=lambda r:-r[0])
live=lambda i:'live' if os.path.isdir(ROOT+f'src/english/{i}') else 'not live'
with open('CENSUS-SHARED.tsv','w') as o:
    o.write('words\tother_idno\tname\tcol_in_11552\tcol_in_other\tfirst_10_words\tother_in_src/english\n')
    for n,idno,c1,c2,txt in res: o.write(f'{n}\t{idno}\t{NAME.get(idno,"Victorine")}\t{c1}\t{c2}\t{txt}\t{live(idno)}\n')
cnt=collections.Counter(r[1] for r in res)
print(len(res),cnt.most_common(12)); print(res[:6])
