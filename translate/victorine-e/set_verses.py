"""Set the first verse of a couplet on its own line (both prints have it so), same place in Latin and English. Args: chunk numbers."""
import re,sys
for c in sys.argv[1:]:
    n=[]
    for l in('latin','english'):
        p=f'src/{l}/11103/{c}.md'; s=open(p).read(); h,b=s.split('\n---\n',1)
        b2,k=re.subn(r'(?<=[^\s\]]) (\*[^*\n]+\*)\n(?=\*[^*\n]+\*(?:\n|$))',r'\n\n\1\n',b); n.append(k); 
        if '--write' in sys.argv or True: out=(p,h+'\n---\n'+b2); n.append(out)
    if n[0]==n[2]==1:
        for p,t in(n[1],n[3]): open(p,'w').write(t)
        print(c,'set')
    else: print(c,'LOOK',n[0],n[2])
