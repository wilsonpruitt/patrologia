"""blind_apply.py <report.md> <idno> <skip: comma list of 'chunk col' or chunk:n>: apply 'English' -> 'Replace' of each finding, exactly once each."""
import re,sys
rep,idno,skip=sys.argv[1],sys.argv[2],set(filter(None,sys.argv[3].split(',')))
s=open(rep).read(); s=s[s.index('## A.'):]; s=s[:s.index('\n## B')] if '\n## B' in s else s
n=0
for blk in re.split(r'\n(?=\*\*\d{4} )',s)[1:]:
    c=blk[2:6]; col=re.search(r'\((\d{4}[A-D]?)',blk); col=col[1] if col else '?'
    e=re.search(r'^- English[^`]*: `(.*)`\s*$',blk,re.M); r=re.search(r'^- Replace[^`]*: `(.*)`',blk,re.M)
    if f'{c}:{col}' in skip: print('SKIP',c,col); continue
    if not e or not r: print('NO CHANGE / BY HAND',c,col,blk.split(chr(10))[0][:100]); continue
    p=f'src/english/{idno}/{c}.md'; t=open(p).read(); k=t.count(e[1])
    if k!=1: print('!! ',c,col,k,e[1][:80]); continue
    open(p,'w').write(t.replace(e[1],r[1])); n+=1
print('applied',n)
