import re,glob,csv,collections,sys
sys.argv=['x','--dry']; src=open('translate/palestine-p2/diacritics.py').read().split('rows=[]\nfor p')[0].replace("rows=[]\n",''); exec(src)
M=collections.defaultdict(str)
for r in csv.DictReader(open('translate/palestine-p2/IMAGE-CHECK.tsv'),delimiter='\t'):
    if r['verdict'] in 'MP': M[r['tag']]+=' '+r['printed']+' '+r['reading']
kb=collections.Counter()
for w,n in C.items(): kb[base(w)]+=n
AB='αβγδεζηθικλμνξοπρστυφχψω'; seen=collections.Counter(); T=[]
import difflib
for p in range(720,935):
    L=open(K%p).read().split('\n')
    # join hyphens
    for i,l in enumerate(L):
        for m in WORD.finditer(N(l)):
            w=m[0]; b=base(w); e=m.end(); 
            if e<len(N(l)) and N(l)[e]=='-' and i+1<len(L): 
                n2=WORD.match(N(L[i+1])); 
                if n2: b+=base(n2[0]); w=w+'-'+n2[0]
            elif m.start()==0 and i and L[i-1].rstrip().endswith('-'): continue
            if m.start()==0 and i==0: continue
            seen[b]+=1; T.append((p,i+1,w,b,l))
out=[]
for p,i,w,b,l in T:
    if len(b)<4 or kb[b] or seen[b]>2 or base(w.replace('-','')) in base(M.get(f'p{p:04d}.{i:02d}','')): continue
    if not re.search('[α-ωά-ώἀ-ῼ]',w): continue
    c={}
    for j in range(len(b)):
        for a in AB:
            x=b[:j]+a+b[j+1:]
            if kb[x]>=6: c[x]=kb[x]
        x=b[:j]+b[j+1:]
        if len(x)>3 and kb[x]>=12: c[x]=kb[x]
    for j in range(len(b)+1):
        for a in AB:
            x=b[:j]+a+b[j:]
            if kb[x]>=12: c[x]=kb[x]
    if c: t=sorted(c,key=lambda x:-c[x])[:2]; out.append((f'{p}.{i:02d}',w,'/'.join(t),l.strip()))
print(len(out))
for o in out:
    k=o[3].find(o[1].split('-')[0]); print(o[0],o[1],'->',o[2],'|',o[3][max(0,k-16):k+len(o[1])+12])
