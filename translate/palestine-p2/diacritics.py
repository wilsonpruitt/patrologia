# Last pass on checked/: words no clean Greek text knows, whose letters (diacritics and Λ/Α, Θ/Ο, ϑ aside) fit exactly one known form. Writes checked/ and DIACRITICS.tsv. Run after afterapply.py.
import re,glob,json,os,collections,sys,unicodedata as ud
H=os.path.expanduser; K='raw/kraken/antiochus-pandectes/checked/p-%04d.txt'; DRY='--dry' in sys.argv
N=lambda s:ud.normalize('NFC',s); base=lambda w:''.join(c for c in ud.normalize('NFD',w) if ud.category(c)!='Mn').replace('ς','σ').lower()
WORD=re.compile(r"[Ͱ-Ͼἀ-῾\u0300-\u0345]+")
C=collections.Counter()
def feed(t):
    for w in WORD.findall(N(t)):
        C[w]+=1
for l in open(H('~/textus/exports/testimonia-greek-ot/swete-lxx.jsonl')): feed(json.loads(l)['text'])
for f in glob.glob(H('~/wpb/raw/SBLGNT/data/sblgnt/text/*.txt')): feed(open(f).read())
for f in glob.glob('src/greek/*/*.md'):
    if 'antiochus-pandectes' not in f: feed(re.sub(r'\[[^\]]*\]|⟦[^⟧]*⟧','',open(f).read()))
grave=lambda w:N(''.join('\u0300' if c=='\u0301' else c for c in ud.normalize('NFD',w))); 
def key(w): # accent-position-free: acute and grave the same, final only
    return N(ud.normalize('NFD',w).replace('\u0300','\u0301'))
known=collections.defaultdict(collections.Counter)
for w,n in C.items():
    known[base(w)][key(w)]+=n
allk={key(w) for w in C}|{key(w.lower()) for w in C}
def cap(w,like):
    return N(w[0].upper()+w[1:]) if like[0].isupper() or like[0] in 'ΛΘ' and False else w
V='αεηιουωΑΕΗΙΟΥΩ'
def ill(w):
    d=ud.normalize('NFD',w); L=[]                       # letters with their marks
    for c in d:
        if ud.category(c)=='Mn':
            if not L: return True
            L[-1][1]+=c
        else: L.append([c,''])
    B='\u0313\u0314'
    ini=0 if len(L)<2 or not(L[0][0].lower()+L[1][0].lower() in('αι','ει','οι','υι','αυ','ευ','ου','ηυ')) or '\u0308' in L[1][1] else 1
    if L[0][0] in V and not any(b in L[ini][1] or b in L[0][1] for b in B): return True
    if L[0][0] in 'ρΡ' and '\u0314' not in L[0][1]: return True
    for i,(c,m) in enumerate(L):
        if any(b in m for b in B) and i not in(0,ini) and not(c in'ρ' and i): return True
        if sum(m.count(x) for x in B)>1: return True
        if '\u0342' in m and c.lower() in 'εο': return True
        if m and c not in V and not(c in 'ρΡ'): return True
    acc=[i for i,(c,m) in enumerate(L) if re.search('[\u0300\u0301\u0342]',m)]
    if not acc: return True
    if '\u0342' in L[acc[-1]][1]:                        # circumflex: at most one syllable after, and that one short
        tail=''.join(c for c,_ in L[acc[-1]+1:]).lower(); groups=re.findall('αι|ει|οι|υι|αυ|ευ|ου|ηυ|[αεηιουω]',tail)
        if len(groups)>1 or (groups and (groups[0] in('ου','ω','η','ει') )): return True
    if '\u0300' in L[acc[0]][1] and re.search('[αεηιουω]',''.join(c for c,_ in L[acc[0]+1:])) : return re.search('αι|ει|οι|υι|αυ|ευ|ου',L[acc[0]-1][0]+L[acc[0]][0]) is None or len(L)-acc[0]>3
    return False
SKIP={'p0720.26','p0761.54','p0762.31','p0768.01','p0773.35','p0775.27','p0785.18','p0807.03','p0808.30','p0819.01','p0867.35','p0868.01','p0890.42','p0896.32','p0898.01','p0931.17','p0750.07','p0795.10','p0800.13','p0874.07'}
rows=[]
for p in range(720,935):
    L=open(K%p).read().split('\n')
    for i,l in enumerate(L):
        l0=N(l)
        toks=list(WORD.finditer(l0)); out=l0; sh=0
        for q,m in enumerate(toks):
            w=m[0]
            if len(base(w))<3 or (q==0 and i and L[i-1].rstrip().endswith('-')) or l0[m.end():m.end()+1]=='-': continue
            if l0[m.end():m.end()+1] in ('᾿','’') or l0[max(0,m.start()-1):m.start()]=='[': continue
            if not re.search('[α-ωά-ώἀ-ῼ]',w): continue
            if key(w) in allk or key(w.lower()) in allk or not ill(w): continue
            d=ud.normalize('NFD',w)
            enc=d.count('\u0301')+d.count('\u0342')+d.count('\u0300')
            cands=[base(w)]
            if w[0]=='Λ': cands.append('α'+base(w)[1:])
            if w[0]=='Θ': cands+=['ο'+base(w)[1:]]
            if w[0]=='Ο': cands+=['θ'+base(w)[1:]]
            hit=None
            for b in cands:
                k=known.get(b)
                if not k: continue
                top=k.most_common(2); lows=collections.Counter()
                for f,n in k.items(): lows[key(f.lower())]+=n
                t=lows.most_common(2)
                if len(t)==1 or t[0][1]>=8*t[1][1]: hit=t[0][0]; break
            if not hit: continue
            hd=ud.normalize('NFD',hit)
            if enc==2 and hd.count('\u0301')+hd.count('\u0342')==1: # enclitic second accent: leave the word unless its breathing is wrong
                if re.sub('[\u0300\u0301\u0342]','',d.lower())==re.sub('[\u0300\u0301\u0342]','',hd): continue
            up=w[0].isupper(); new=N(hit)
            if up: h=ud.normalize('NFD',new); new=N(h[0].upper()+h[1:])
            # final acute -> grave before a word on the line
            nd=ud.normalize('NFD',new); a=nd.rfind('\u0301')
            nx=l0[m.end():m.end()+2]
            if a>=0 and not re.search('[αεηιουω]',''.join(c for c in nd[a:] if ud.category(c)!='Mn')) and re.match(r',?\s?$|^\s\S|^,',nx) and nx.strip()!='' : nd=nd[:a]+'\u0300'+nd[a+1:]; new=N(nd)
            if 'ῤῥ' in w: new=new.replace('ρρ','ῤῥ')
            if new==w or 'Ι' in new[1:] or f'p{p:04d}.{i+1:02d}' in SKIP: continue
            out=out[:m.start()+sh]+new+out[m.end()+sh:]; sh+=len(new)-len(w); rows.append((f'p{p:04d}.{i+1:02d}',w,new,l0.strip()[:70]))
        if out!=l0: L[i]=out
    if not DRY: open(K%p,'w').write('\n'.join(L))
if not DRY: open('translate/palestine-p2/DIACRITICS.tsv','w').write('tag\tfrom\tto\tline\n'+''.join('\t'.join(r)+'\n' for r in rows))
print(len(rows)); let=[r for r in rows if base(r[1])!=base(r[2])]; print('letters changed',len(let),[(a,b,c) for a,b,c,_ in let][:40])
import random; random.seed(3); [print(*r[:3]) for r in rows]
