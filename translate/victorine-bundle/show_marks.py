"""show_marks.py <idno> <first> <last> [chars]: every mark of the English in its place, with the Latin round it."""
import re,sys
i,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); w=int(sys.argv[4]) if len(sys.argv)>4 else 420
C=lambda s:re.sub(r'\s+',' ',re.sub(r'\[\d{4}[A-D]?\]',' ',s))
for c in range(a,b+1):
    e=C(open(f'src/english/{i}/{c:04}.md').read()); l=C(open(f'src/latin/{i}/{c:04}.md').read())
    for m in re.finditer(r'\[(cj|var|sic|d): ([^\]]*)\]',e):
        print(f'#### {c:04}',e[max(0,m.start()-w):m.end()+w//2]); q=re.search(r'\*([^*]+)\*',m[2]); k=l.replace('*','').find(q[1]) if q and m[1]!='var' else -1
        if k>=0: L=l.replace('*',''); print('   LA:',L[max(0,k-w):k+w//2])
        print()
