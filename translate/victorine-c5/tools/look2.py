"""look2.py 0024 0025 ...: every [cj:]/[var:]/[d:] with its surroundings; look2.py -p 0026 b|m|e [chars]: a passage of the chunk, Latin then English (beginning, middle, end)"""
import re,sys
R='/Users/wilsonpruitt/patrologia/src/'
def body(l,n): s=open(f'{R}{l}/11082/{n}.md').read(); return s[s.index('\n---\n',4)+5:]
if sys.argv[1]=='-p':
    n,w=sys.argv[2:4]; k=int(sys.argv[4]) if len(sys.argv)>4 else 2600
    for l,q in (('latin',k),('english',int(k*1.22))):
        s=body(l,n); i=0 if w=='b' else (len(s)-q)//2 if w=='m' else len(s)-q; print('##',l,'\n',s[max(0,i):max(0,i)+q],'\n')
else:
    for n in sys.argv[1:]:
        s=body('english',n)
        for m in re.finditer(r'\[(cj|var|d):[^\]]*\]',s): print(n,'...',s[max(0,m.start()-300):m.end()+170].replace('\n',' '),'\n')
