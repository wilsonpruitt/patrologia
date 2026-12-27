# SHARED-ENGLISH.tsv: for each stretch shared with a Victorine work that has live English (src/english/<idno>): our chunk/column, that work's chunk and sentence ids, Latin differences, the live English copied out.
import re,os,glob,json,collections,sys,difflib
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-e')
from lib import *
A=tei_tokens(SD+'patched.xml'); cm=chunk_map(A); rows=json.load(open(SD+'shared-rows.json')); TT=json.load(open(SD+'titles.json'))
ka=[a[0] for a in A]
def work_stream(idno):
    st=[]; col=None
    for f in sorted(glob.glob(ROOT+f'src/latin/{idno}/0*.md')):
        raw=open(f,encoding='utf-8').read(); m=re.match(r'---\n(.*?)\n---\n(.*)',raw,re.S); fm,body=m.group(1),m.group(2)
        cc=re.search(r'colContext:\s*"([^"]*)"',fm); col=cc.group(1) if cc else col
        ch=os.path.basename(f)[:4]; sid='s0'
        body=re.sub(r'\[c?n:[^\]]*\]',' ',body)
        for tok in re.findall(r'\[\d{4}[A-D]?\]|⟦[^⟧]*⟧|\S+',body):
            mm=re.fullmatch(r'\[(\d{4}[A-D]?)\]',tok)
            if mm: col=mm[1]; continue
            if tok.startswith('⟦'):
                if tok.startswith('⟦s'): sid=tok[1:-1]
                continue
            w=tok.replace('*','').replace('#','')
            k=fold(w)
            if k: st.append((k,w,ch,sid,col))
    return st
def work_english(idno):
    E={}
    for f in sorted(glob.glob(ROOT+f'src/english/{idno}/0*.md')):
        raw=open(f,encoding='utf-8').read(); m=re.match(r'---\n(.*?)\n---\n(.*)',raw,re.S); body=m.group(2)
        ch=os.path.basename(f)[:4]
        parts=re.split(r'(⟦s\d+⟧)',body)
        for i in range(1,len(parts),2):
            sid=parts[i][1:-1]; txt=re.sub(r'⟦p\d+⟧|^\s*## .*$','',parts[i+1],flags=re.M); E[(ch,sid)]=re.sub(r'\s+',' ',re.sub(r'\[\d{4}[A-D]?\]','',txt)).strip()
    return E
cache={}
out=open(F+'SHARED-ENGLISH.tsv','w')
H=['our_chunk','our_col_first','our_col_last','our_stretch_words','matched_words','work_idno','work','work_chunk','work_sentences','work_col_first','work_col_last','n_latin_differences','latin_differences (ours -> theirs; spelling-only listed too)','live_English (full; sentences in order, [s..] = sentence id; first and last may be only partly shared)']
out.write('\t'.join(H)+'\n'); n=0; noeng=collections.Counter()
for r in rows:
    if not r['grp'].startswith(('0-','1-')) or r['matched']<8: continue
    idno=r['idno']
    if idno=='11052' and 633<=int(r['bcol'][:4])<=827: idno='90021'
    if idno=='11093' and 469<=int(r['bcol'][:4])<=633 and os.path.isdir(ROOT+'src/english/90031'): idno='90031'
    if not os.path.isdir(ROOT+f'src/english/{idno}'): noeng[idno]+=r['matched']; continue
    if idno not in cache: cache[idno]=(work_stream(idno),work_english(idno))
    W,E=cache[idno]
    kw=[w[0] for w in W]
    if 'idx' not in cache.setdefault(idno+'i',{}):
        d=collections.defaultdict(list)
        for p in range(len(kw)-7): d[tuple(kw[p:p+8])].append(p)
        cache[idno+'i']['idx']=d
    d=cache[idno+'i']['idx']
    q=ka[r['i0']:r['i1']]
    votes=collections.Counter(); hits=[]
    for k in range(len(q)-7):
        for p in d.get(tuple(q[k:k+8]),()): votes[p-k]+=1; hits.append((k,p))
    if not votes: continue
    d0=votes.most_common(1)[0][0]
    hh=[(k,p) for k,p in hits if abs((p-k)-d0)<=14]
    kmin=min(k for k,p in hh); kmax=max(k for k,p in hh)+8; pmin=min(p for k,p in hh); pmax=max(p for k,p in hh)+8
    ours=A[r['i0']+kmin:r['i0']+kmax]; theirs=W[pmin:pmax]
    sm=difflib.SequenceMatcher(None,[a[0] for a in ours],[t[0] for t in theirs],autojunk=False)
    diffs=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        diffs.append(' '.join(a[1] for a in ours[max(i1-2,0):i1])+' [['+' '.join(a[1] for a in ours[i1:i2])+' -> '+' '.join(t[1] for t in theirs[j1:j2])+']]')
    sids=[]; 
    for t in theirs:
        key=(t[2],t[3])
        if not sids or sids[-1]!=key: sids.append(key)
    eng=' '.join(f'[{c}.{s}] '+E.get((c,s),'(no English for this sentence id)') for c,s in sids)
    chs=cm[r['i0']+kmin]; ch2=cm[min(r['i0']+kmax-1,len(cm)-1)]
    sidstr=', '.join(f'{c}:{s}' for c,s in sids)
    title=TT.get(idno,'?').replace('<title>','').replace('</title>','')[:70]
    out.write('\t'.join(map(str,[chs if chs==ch2 else chs+'-'+ch2,ours[0][2],ours[-1][2],kmax-kmin,r['matched'],idno,title,sids[0][0]+('-'+sids[-1][0] if sids[-1][0]!=sids[0][0] else ''),sidstr if len(sidstr)<300 else sidstr[:300]+'...',theirs[0][4],theirs[-1][4],len(diffs),' | '.join(diffs)[:6000],eng])).replace('\t\t','\t\t')+'\n'); n+=1
print(n,'rows; Victorine matched words in works with no English:',dict(noeng))
