import subprocess,glob,re,sys,statistics
ROOT='/Users/wilsonpruitt/patrologia/'
def stats():
    fs=sorted(glob.glob(ROOT+'src/latin/11082/0*.md')); w=[];bare=0
    for f in fs:
        t=open(f).read().split('\n---\n',1)[-1].rstrip()
        w.append(len(re.sub(r'\[[^\]]*\]','',t).split()))
        last=t.split('\n')[-1]
        if last.startswith('## '): bare+=1
    return len(fs),min(w),max(w),round(statistics.mean(w)),sum(1 for x in w if x<700),bare
for tg,mx in [(1420,1800),(1450,1800),(1450,1900),(1500,1900),(1500,2000),(1550,2000)]:
    r=subprocess.run(['node','scripts/chunk-work.mjs','11082','--target',str(tg),'--max',str(mx)],cwd=ROOT,capture_output=True,text=True)
    print(tg,mx,r.returncode,stats(),flush=True)
