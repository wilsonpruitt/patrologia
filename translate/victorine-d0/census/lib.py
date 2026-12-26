import re,html,glob,os,unicodedata,collections,json
ROOT='/Users/wilsonpruitt/patrologia/'
F=ROOT+'translate/victorine-d0/census/'
SD=ROOT+'raw/scans/victorine-d0/census/sweep-data/'
def fold(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')
    s=re.sub(r'[^a-z]','',s); return s.replace('ae','e').replace('oe','e')
def tei_tokens(path_or_idno,patched=False,keep_notes=False):
    p=path_or_idno if '/' in str(path_or_idno) else ROOT+f'sources/pl/tei/{path_or_idno}.xml'
    t=open(p,encoding='utf-8').read()
    b=t[t.find('<text'):] if '<text' in t else t
    if not keep_notes: b=re.sub(r'<note\b[^>]*>.*?</note>',' ',b,flags=re.S)
    out=[];col=None
    for part in re.split(r'(<pb\b[^>]*>)',b):
        m=re.fullmatch(r'<pb\b[^>]*n="([^"]*)"[^>]*>',part)
        if m: col=m.group(1); continue
        for w in html.unescape(re.sub(r'<[^>]+>',' ',part)).split():
            k=fold(w)
            if k: out.append((k,w,col))
    return out
def chunk_files(idno='11101'): return sorted(glob.glob(ROOT+f'src/latin/{idno}/0*.md'))
def chunk_text(f):
    t=open(f,encoding='utf-8').read().split('\n---\n',1)[-1]
    t=re.sub(r'\[c?n:[^\]]*\]','',t); t=re.sub(r'\[fig:[^\]]*\]','',t)
    return t
def our_stream(idno='11101'):
    """(folded, word, col, chunk) for every word of the chunks, markers and notes removed"""
    out=[]; col=None
    for f in chunk_files(idno):
        ch=os.path.basename(f)[:4]
        t=chunk_text(f)
        for tok in re.findall(r'\[\d{4}[A-D]?\]|⟦[^⟧]*⟧|\S+',t):
            m=re.fullmatch(r'\[(\d{4}[A-D]?)\]',tok)
            if m: col=m.group(1); continue
            if tok.startswith('⟦'): continue
            for w in re.split(r'(?<=\])',tok):
                pass
            w=re.sub(r'\[\d{4}[A-D]?\]','',tok)
            w=w.replace('*','').replace('#','')
            k=fold(w)
            if k: out.append((k,w,col,ch))
    return out
def title_of(idno):
    try:
        t=open(ROOT+f'sources/pl/tei/{idno}.xml',encoding='utf-8').read(3000)
        ti=re.search(r'<title[^>]*>(.*?)</title>',t,re.S); au=re.search(r'<author[^>]*>(.*?)(?:<date|</author>)',t,re.S)
        return (re.sub(r'\s+',' ',au[1]).strip() if au else '?')+': '+(re.sub(r'\s+',' ',ti[1]).strip() if ti else '?')
    except Exception: return '?'

def chunk_map(A=None):
    """map index in patched-TEI token list (tei_tokens(SD+'patched.xml')) -> chunk id, by aligning the folded streams"""
    import difflib
    A=A or tei_tokens(SD+'patched.xml'); S=our_stream()
    ka=[a[0] for a in A]; ks=[s[0] for s in S]
    sm=difflib.SequenceMatcher(None,ka,ks,autojunk=False); m=[None]*len(A); last='0000'
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for d in range(i2-i1): m[i1+d]=S[j1+d][3]; last=S[j1+d][3]
        else:
            for i in range(i1,i2): m[i]=S[min(j1,len(S)-1)][3] if j1<len(S) else last
    return m
def strongfold(w):
    w=fold(w)
    w=w.replace('ph','f').replace('ch','c').replace('th','t').replace('y','i').replace('k','c').replace('h','')
    w=re.sub(r'ti(?=[aeiou])','ci',w); w=re.sub(r'(.)\1+',r'\1',w)
    w=w.replace('mn','n') if False else w
    return w
def vocab(): return json.load(open(SD+'vocab.json'))
NEGS={'non','nec','ne','neque','nisi','nihil','nullus','nulla','nullum','nullo','nulli','nullam','nullius','nunquam','numquam','nemo','nemini','neminem','minus','sine','haud','nil'}
