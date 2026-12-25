import sys,glob,re
d=sys.argv[1]
bad=[]
for f in sorted(glob.glob(d+'/[0-9]*.md')):
    t=open(f).read().split('\n---\n',1)[1].strip()
    last=t.split('\n\n')[-1].strip()
    if last.startswith('## ') or re.match(r'^(⟦p\d+⟧ )?CAP\. [IVXL]+\.? \*',last) or last.endswith('capitula:'):
        bad.append((f.split('/')[-1],last[:60]))
print(d,len(glob.glob(d+'/[0-9]*.md')),'chunks; bad ends:',bad)
