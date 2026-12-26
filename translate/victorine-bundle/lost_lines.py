"""lost_lines.py <idno[,idno...]> <scan dir> [--test N]: page by page, set the OCR of the printed columns (left, then right) letter by letter against our Latin
for the same two columns, IN ORDER, and report every printed stretch of 11 letters or more that has nothing opposite it in our file.
--test N: take N random printed lines out of our text first and say how many the check finds (do this once per run: a check that finds nothing proves nothing)."""
import sys,re,glob,os,subprocess,difflib,random
idno,sd=sys.argv[1:3]; R='/Users/wilsonpruitt/patrologia/'; cd=sd+'/ocrlines'; os.makedirs(cd,exist_ok=True)
N=int(sys.argv[sys.argv.index('--test')+1]) if '--test' in sys.argv else 0
def norm(s):
    s=s.lower().replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); return re.sub('[^a-z]','',s)
C={}; last=None
for f in [g for i in idno.split(',') for g in sorted(glob.glob(R+f'src/latin/{i}/0*.md'))]:
    if os.path.dirname(f)!=last: last=os.path.dirname(f); cur=None
    t=open(f).read(); fm=t[:t.index('\n---',4)]; t=t[t.index('\n---',4)+4:]
    if cur is None: m=re.search(r'colFirst: "?(\d+)',fm); cur=int(m[1]) if m else None
    for part in re.split(r'(\[\d{4}[A-D]\])',re.sub(r'⟦[^⟧]*⟧|\[n:|\*|#|\(cont\.\)','',t)):
        m=re.fullmatch(r'\[(\d{4})[A-D]\]',part)
        if m: cur=int(m[1])
        else: C[cur]=C.get(cur,'')+' '+part
def words(f):
    n=os.path.basename(f)[:-4]; o=f'{cd}/{n}.tsv'
    if not os.path.exists(o): open(o,'w').write(subprocess.run(['tesseract',f,'-','-l','lat','tsv'],capture_output=True,text=True).stdout)
    W=[]
    for r in open(o).read().splitlines()[1:]:
        t=r.split('\t')
        if len(t)>11 and t[11].strip(): x,y,w,h=map(int,t[6:10]); W.append((x,y,w,h,t[11]))
    return W
def cols(W):
    x0=sorted(w[0] for w in W)[len(W)//50]; x1=sorted(w[0]+w[2] for w in W)[-len(W)//50-1]; mid=(x0+x1)/2
    out=[]
    for side in (0,1):
        S=sorted((w for w in W if (w[0]+w[2]/2>mid)==bool(side) and len(norm(w[4]))>0 and not(abs(w[0]+w[2]/2-mid)<45 and len(w[4])<3)),key=lambda w:w[1]+w[3]/2); L=[]
        for w in S:
            c=w[1]+w[3]/2
            if L and c-L[-1][0]<20: L[-1][1].append(w); L[-1][0]=(L[-1][0]*(len(L[-1][1])-1)+c)/len(L[-1][1])
            else: L.append([c,[w]])
        out.append([(c,' '.join(w[4] for w in sorted(ws))) for c,ws in L])
    return out
ALL=norm(' '.join(C.values())); NOTES=norm(' '.join(open(x).read() for i in idno.split(',') for x in glob.glob(R+f'data/plate-notes/{i}.tsv')))
moved=0; found=tot=hits=0; random.seed(5); pages=sorted([x for x in glob.glob(sd+'/c*.png') if re.fullmatch(r'c\d+\.png',os.path.basename(x))])
for f in pages:
    n=int(os.path.basename(f)[1:-4]); W=words(f)
    if len(W)<60: continue
    L=cols(W); O='';pos=[]
    for side in (0,1):
        for c,s in L[side]:
            for ch in norm(s): pos.append((side,c,s)); O+=ch
    T=norm(C.get(n,'')+' '+C.get(n+1,''))
    if len(T)<200: continue
    cutout=None
    if N and random.random()<N/len(pages) and len(T)>1500:
        i=random.randrange(300,len(T)-300); k=random.choice((18,38,42)); cutout=T[i:i+k]; T=T[:i]+T[i+k:]; tot+=1
    m=difflib.SequenceMatcher(None,O,T,autojunk=False); B=[b for b in m.get_matching_blocks() if b.size>=4 or b.size==0]
    a=b=0; rep=[]
    for x in B:
        ga,gb=x.a-a,x.b-b
        if ga-gb>=11: rep.append((ga-gb,a,x.a))
        a,b=x.a+x.size,x.b+x.size
    for d,i,j in rep:
        q=O[i:j]
        if re.search('richard|uictoris|exeget|apocalyps|libr?i? ?septem|patrol|hugonis|dogmat|opusc|summasent|tractat',q) and pos[i][1]<330: continue
        ok=cutout and difflib.SequenceMatcher(None,q,cutout,autojunk=False).find_longest_match(0,len(q),0,len(cutout)).size>=6
        if ok: found+=1; cutout=None; continue
        g=[q[z:z+7] for z in range(0,len(q)-6,3)]; el=sum(x in ALL for x in g)/max(1,len(g))   # is the stretch in our file after all, in another place (heads, lists, notes)?
        nt=sum(x in NOTES for x in g)/max(1,len(g))
        if max(el,nt)>=0.4: moved+=1; continue
        hits+=1; s=[]; 
        for p in pos[i:j]:
            if not s or s[-1]!=p: s.append(p)
        print(f'c{n:04d}','LR'[pos[i][0]],'y',int(pos[i][1]),'+%d'%d,q[:70],' || ',s[len(s)//2][2][:80])
print('reported',hits,'| in our file elsewhere on the page or in the notes',moved,('| test: %d of %d removed stretches found'%(found,tot)) if N else '')
