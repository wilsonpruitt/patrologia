# D2: search target/max so that book heads open chunks (stints cut at book bounds), few chunks < 700 words.
import subprocess,glob,re,statistics,json,os,sys
ROOT='/Users/wilsonpruitt/patrologia/'
BK=re.compile(r'^## (LIBER (PRIMUS|SECUNDUS|TERTIUS|QUARTUS|QUINTUS|SEXTUS|SEPTIMUS|OCTAVUS|NONUS)\b|ALLEGORIAE IN NOVUM)')
def scan():
    tot=0;first=0;small=0;ws=[]
    for f in sorted(glob.glob(ROOT+'src/latin/90021/0*.md')):
        t=open(f).read(); fm,body=t.split('\n---\n',1)
        w=int(re.search(r'^words: (\d+)',fm,re.M)[1]); ws.append(w)
        if w<700: small+=1
        ls=[l for l in body.split('\n') if l.startswith('#')]
        for i,l in enumerate(ls):
            if BK.match(l):
                tot+=1
                if i==0: first+=1
    return tot,first,small,len(ws),max(ws)
res=[]
for tg in range(1100,1301,20):
    for mx in (1400,1500,1600,1800,2000):
        r=subprocess.run(['node','scripts/chunk-work.mjs','90021','--target',str(tg),'--max',str(mx)],cwd=ROOT,capture_output=True,text=True)
        if r.returncode: continue
        t,f,s,n,m=scan(); res.append((-f,s,tg,mx,n,m,t)); print(res[-1],flush=True)
res.sort(); print(res[:8])
