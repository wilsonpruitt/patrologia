import re,glob,collections
ROOT='/Users/wilsonpruitt/patrologia/'
txt=''
for f in sorted(glob.glob(ROOT+'src/latin/11091/0*.md')):
    txt+=open(f).read().split('\n---\n',1)[-1]+'\n'
txt=re.sub(r'\[\d{4}[A-D]?\]\s*','',txt)
txt=re.sub(r'\[cn:[^\]]*\]|\[n:[^\]]*\]','',txt)
def norm(s): return re.sub(r'\s+',' ',s.replace('*','')).strip(' .')
# split by tract starts: paragraphs containing '--CAP.' are lists
paras=txt.split('\n\n')
lists=[p for p in paras if p.count('--CAP.')>=3 or p.count('CAP.')>=5 and '--' in p]
heads=[]
for l in txt.split('\n'):
    m=re.match(r'^##+ (CAP[.,]? ?[IVXLC]+[.,])\s*(.*)',l)
    if m and '(cont.)' not in l: heads.append((m.group(1),norm(m.group(2))))
# tract boundaries: head numbering resets at CAP. I
tr=[];cur=None
for h in heads:
    if re.fullmatch(r'CAP[.,]? ?I[.,]',h[0]): cur=[];tr.append(cur)
    cur.append(h)
print(len(lists),len(tr),[len(t) for t in tr])
out=open('LIST-VS-HEADS.tsv','w')
out.write('tractatus\tcap\tlist_title\thead_title\tdifference\n')
for n,(L,H) in enumerate(zip(lists,tr),1):
    items=[x for x in re.split(r'\s*--\s*',L) if x.strip()]
    li=[]
    for it in items:
        m=re.match(r'\s*CAP\.? ?([IVXLC]+)\.?\s*(.*)',it,re.S)
        if m: li.append((m.group(1),norm(m.group(2))))
    hd={re.sub(r'[^IVXLC]','',h[0][3:]):h[1] for h in H}
    ld={}
    for c,t in li: ld[c]=t
    ds=0
    for c in list(dict.fromkeys([c for c,_ in li]+list(hd))):
        a,b=ld.get(c),hd.get(c)
        if a is None: out.write(f'{n}\t{c}\t-\t{b}\tnot in list\n');ds+=1
        elif b is None: out.write(f'{n}\t{c}\t{a}\t-\tno head\n');ds+=1
        elif a.lower().rstrip('.')!=b.lower().rstrip('.'): out.write(f'{n}\t{c}\t{a}\t{b}\twording\n');ds+=1
    print(n,len(li),len(hd),ds)
