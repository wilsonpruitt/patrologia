# D2: CHUNKS.tsv and STINTS.tsv (from S130) from src/latin/90031. A stint = consecutive chunks, 5,500-6,500 words (last one may be shorter);
# the cut falls at a book bound where it can; cost = number of book starts left INSIDE a stint, then distance from 6,000.
import glob,re,json,os,sys
R='/Users/wilsonpruitt/patrologia/'; F=R+'translate/victorine-d3/'
ch=[]
for f in sorted(glob.glob(R+'src/latin/90031/0*.md')):
    t=open(f).read(); fm,body=t.split('\n---\n',1)
    g=lambda k:re.search(r'^'+k+r': "?([^"\n]*)',fm,re.M)[1]
    heads=json.loads(re.search(r'^heads: (.*)$',fm,re.M)[1])
    ch.append(dict(n=os.path.basename(f)[:4],w=int(g('words')),c0=g('colFirst'),c1=g('colLast'),heads=heads,body=body))

def bookstart(c):
    return any(l.startswith('## LIBER SECUNDUS') for l in c['body'].split('\n'))
# NOTE: the chunker cuts only before chapter heads, so a book head always sits at the END of a chunk, with the book's first chapter after it
# (or at its start); 'book_start_here' = the book head is inside this chunk. A stint is clean if every such chunk is the stint's LAST chunk.
# a chunk that has a book head as its FIRST content starts a book; one with the head later contains the start inside
for c in ch:
    c['bs']=bookstart(c)
    c['first']=c['heads'][0] if c['heads'] else ''; c['last']=c['heads'][-1] if c['heads'] else ''
with open(F+'CHUNKS.tsv','w') as o:
    o.write('chunk\twords\tcolFirst\tcolLast\tfirst_head\tlast_head\tbook_start_here\n')
    for c in ch: o.write(f"{c['n']}\t{c['w']}\t{c['c0']}\t{c['c1']}\t{c['first']}\t{c['last']}\t{'yes' if c['bs'] else ''}\n")
LO,HI=5300,6700
n=len(ch); INF=10**9
# bs[i]: a book starts in chunk i. A stint [a,b) leaves book starts inside if any bs in a+1..b-1 (a start AT a is clean), or if chunk a has bs but not as its first head (rare)
best={n:(0,0,None)}
def ok(w): return LO<=w<=HI
import functools
@functools.lru_cache(None)
def solve(a):
    if a==n: return (0,0,())
    res=None; w=0
    for b in range(a+1,n+1):
        w+=ch[b-1]['w']
        if w>HI: break
        last=(b==n)
        if not (ok(w) or (last and w>=1000)): continue
        inside=sum(1 for i in range(a,b-1) if ch[i]['bs'])
        r=solve(b)
        if r is None: continue
        cand=(inside*700+abs(w-6000)+r[0],0,(( a,b),)+r[2])
        if res is None or cand[:2]<res[:2]: res=cand
    return res
SPLIT=next(i for i,c in enumerate(ch) if c['bs'])   # the chunk that carries the Book II head: a stint must START here
def solve_seg(lo,hi):
    @functools.lru_cache(None)
    def sv(a):
        if a==hi: return (0,())
        res=None; w=0
        for b in range(a+1,hi+1):
            w+=ch[b-1]['w']
            if w>HI: break
            if not (LO<=w<=HI or (b==hi and w>=1000)): continue
            r=sv(b)
            if r is None: continue
            cand=(abs(w-6000)+r[0],((a,b),)+r[1])
            if res is None or cand[0]<res[0]: res=cand
        return res
    return sv(lo)
LO,HI=5300,6700
r1=solve_seg(0,SPLIT); r2=solve_seg(SPLIT,n)
print('split at',ch[SPLIT]['n'],r1 is None,r2 is None)
stints=list(r1[1])+list(r2[1])
with open(F+'STINTS.tsv','w') as o:
    o.write('stint\tchunks\twords\tcolFirst\tcolLast\tnote\n')
    for k,(a,b) in enumerate(stints):
        w=sum(c['w'] for c in ch[a:b])
        note='Book II starts this stint (its first chunk carries the Book I tail TIT. CXCIX-CC, then the Book II head)' if a==SPLIT else ''
        o.write(f"S{143+k}\t{','.join(c['n'] for c in ch[a:b])}\t{w}\t{ch[a]['c0']}\t{ch[b-1]['c1']}\t{note}\n")
print(len(stints),[sum(c['w'] for c in ch[a:b]) for a,b in stints])
