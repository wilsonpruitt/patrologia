"""lost_lines.py <idno> <scan dir> [cache dir]: OCR every page of the control scan line by line and look for each printed line in our Latin.
A line whose letters are not found (best partial match < 0.62) is printed: either OCR rubbish, a running head, or a LINE LOST from our file."""
import sys,re,glob,os,subprocess,difflib,json
idno,sd=sys.argv[1:3]; R='/Users/wilsonpruitt/patrologia/'; cd=sys.argv[3] if len(sys.argv)>3 else sd+'/ocrlines'; os.makedirs(cd,exist_ok=True)
def norm(s):
    s=s.lower().replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); return re.sub('[^a-z]','',s)
txt=''
for f in sorted(glob.glob(R+f'src/latin/{idno}/0*.md')):
    t=open(f).read(); t=t[t.index('\n---',4)+4:]
    txt+=re.sub(r'\[\d{4}[A-D]\]|⟦[^⟧]*⟧|\[n:|\*|#','',t)+'\n'
T=norm(txt); G={}
for i in range(len(T)-4): G.setdefault(T[i:i+5],[]).append(i)
def best(l):
    c={}
    for i in range(len(l)-4):
        for p in G.get(l[i:i+5],()): c[(p-i)//8]=c.get((p-i)//8,0)+1
    b=0
    for k in sorted(c,key=c.get,reverse=True)[:4]:
        p=max(0,k*8-6); w=T[p:p+len(l)+20]; m=difflib.SequenceMatcher(None,l,w,autojunk=False); b=max(b,sum(x.size for x in m.get_matching_blocks() if x.size>1)/len(l))
    return b
for f in sorted(glob.glob(sd+'/c[0-9][0-9][0-9][0-9].png')):
    n=os.path.basename(f)[:-4]; o=f'{cd}/{n}.tsv'
    if not os.path.exists(o): open(o,'w').write(subprocess.run(['tesseract',f,'-','-l','lat','tsv'],capture_output=True,text=True).stdout)
    L={}
    for r in open(o).read().splitlines()[1:]:
        t=r.split('\t')
        if len(t)>11 and t[11].strip(): L.setdefault((t[2],t[3],t[4]),[]).append(t)
    for k,ws in L.items():
        s=' '.join(w[11] for w in ws); l=norm(s)
        if len(l)<12: continue
        b=best(l)
        if b<0.62: print(n,'y',ws[0][7],'x',ws[0][6],f'{b:.2f}',s)
