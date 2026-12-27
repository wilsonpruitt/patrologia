# E: CHUNKS.tsv and STINTS.tsv (from S154) from src/latin/11103. Stints of 6,300-7,300 words made of whole chunks, cut BETWEEN sermons where possible
# (a stint must begin at a chunk whose first head is not a '(cont.)' head); cost = cuts inside a sermon (heavy), then distance from 6,800.
import glob,re,json,os,sys,functools
R='/Users/wilsonpruitt/patrologia/'; F=R+'translate/victorine-e/'
ch=[]
for f in sorted(glob.glob(R+'src/latin/11103/0*.md')):
    t=open(f).read(); fm,body=t.split('\n---\n',1)
    g=lambda k:re.search(r'^'+k+r': "?([^"\n]*)',fm,re.M)[1]
    heads=json.loads(re.search(r'^heads: (.*)$',fm,re.M)[1])
    first=body.lstrip().split('\n',1)[0]
    ch.append(dict(n=os.path.basename(f)[:4],w=int(g('words')),c0=g('colFirst'),c1=g('colLast'),heads=heads,cont=first.rstrip().endswith('(cont.)'),first=first.lstrip('# ').strip()))
with open(F+'CHUNKS.tsv','w') as o:
    o.write('chunk\twords\tcolFirst\tcolLast\tfirst_head\tlast_head\tbegins_inside_a_sermon\n')
    for c in ch: o.write(f"{c['n']}\t{c['w']}\t{c['c0']}\t{c['c1']}\t{c['first'][:90]}\t{(c['heads'][-1] if c['heads'] else '')[:90]}\t{'yes' if c['cont'] else ''}\n")
n=len(ch); LO,HI,MID=5800,7700,6800
@functools.lru_cache(None)
def solve(a):
    if a==n: return (0,())
    res=None; w=0
    for b in range(a+1,n+1):
        w+=ch[b-1]['w']
        if w>HI: break
        if w<LO: continue
        r=solve(b)
        if r is None: continue
        out=max(0,6300-w,w-7300)          # distance outside the asked window 6,300-7,300
        pen=(5000 if ch[a]['cont'] else 0)+out*3+abs(w-MID)//10
        cand=(pen+r[0],((a,b),)+r[1])
        if res is None or cand[0]<res[0]: res=cand
    return res
r=solve(0)
print('window',LO,HI)
stints=r[1]
with open(F+'STINTS.tsv','w') as o:
    o.write('stint\tchunks\twords\tcolFirst\tcolLast\tfirst_head\tnote\n')
    for k,(a,b) in enumerate(stints):
        w=sum(c['w'] for c in ch[a:b]); note='' if not ch[a]['cont'] else 'BEGINS INSIDE A SERMON (no cut between sermons was possible)'
        o.write(f"S{154+k}\t{','.join(c['n'] for c in ch[a:b])}\t{w}\t{ch[a]['c0']}\t{ch[b-1]['c1']}\t{ch[a]['first'][:60]}\t{note}\n")
print(len(stints),[sum(c['w'] for c in ch[a:b]) for a,b in stints],sum(1 for a,b in stints if ch[a]['cont']))
