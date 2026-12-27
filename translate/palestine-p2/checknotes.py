# S notes of a finished chunk against the Greek Bible: lists every reference whose verse shares too few words with the chunk's Greek
import re,sys; sys.path.insert(0,'translate/palestine-p2'); import places as P
B={'3 Kgdms':'1Kgs','4 Kgdms':'2Kgs','1 Kgdms':'1Sam','2 Kgdms':'2Sam','Wis':'Wis'}
T={}
for k,w in P.V: 
    m=re.match(r'(\w+)[. ](\d+)[.:](\d+)',k)
    if m: T.setdefault((m.group(1),int(m.group(2)),int(m.group(3))),[]).extend(w)
stop=set('και ο η το του τησ τον την οι αι τα των τοισ τουσ εν εισ δε γαρ ου μη επι εκ απο αυτου αυτοσ εστιν οτι'.split())
for n in map(int,sys.argv[1:]):
    g=[]
    src=P.D+(f'read/ap-{n:03d}.gr.md' if n>3 else f'ap-{n:03d}.md'); pend=''
    for l in open(src):
        m=re.match(r'p\d{4}\.\d+ \| (.*)',l)
        if m:
            w=P.ws(m.group(1)); 
            if pend and w: w[0]=pend+w[0]; pend=''
            if m.group(1).rstrip().endswith('-') and w: pend=w.pop()
            g+=w
    G=set(g); tot=bad=0
    for l in open(P.D+f'ap-{n:03d}.en.md'):
        m=re.match(r'\[\^(\d+)\]: (.*)',l)
        if not m or not re.search(r'\bS\.',m.group(2)): continue
        t=re.split(r'Migne (?:prints|gives)|T\. ',m.group(2))[0]
        for b,c,v in re.findall(r'((?:[1-4] )?[A-Z][a-z]+(?: Kgdms)?) (\d+):(\d+)',t):
            k=(B.get(b,b.replace(' ','')),int(c),int(v)); tot+=1
            if k not in T: print(n,m.group(1),b,c,v,'NO SUCH VERSE in text used |',m.group(2)[:110]); bad+=1; continue
            w=[x for x in T[k] if x not in stop]; s=sum(x in G for x in w)/max(len(w),1)
            if s<.3 : print(n,m.group(1),b,f'{c}:{v}','%.2f'%s,'|',m.group(2)[:130]); bad+=1
    print(f'== ap-{n:03d}: {tot} places, {bad} to look at')
