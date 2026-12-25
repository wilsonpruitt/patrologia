"""sub(idno,file,old,new): replace once, refusing if the old text runs over a sentence stamp."""
import re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../src/english/')
def sub(idno,f,a,b):
    p=f'{R}{idno}/{f}.md'; t=open(p).read()
    m=list(re.finditer(r'(?:\s+(?:⟦[^⟧]*⟧\s+)*)'.join(re.escape(w) for w in a.split()),t))
    if len(m)!=1: print('!! ',f,len(m),a[:60]); return
    if '⟦' in m[0].group(0): print('!! stamp inside',f,m[0].group(0)[:120]); return
    open(p,'w').write(t[:m[0].start()]+b+t[m[0].end():])
def app(idno,s,txt): open(f'{R}{idno}/cruces-{s}.md','a').write('\n## BLIND READ, 2026-12-25 (over the lines above where they differ)\n'+txt)
