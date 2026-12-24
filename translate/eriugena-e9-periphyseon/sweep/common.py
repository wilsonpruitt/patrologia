import re, unicodedata, glob, json
CH='/Users/wilsonpruitt/patrologia/src/latin/90012/'
PUN='.,;:?!()[]'
def is_greek(t): return any('\u0370'<=c<='\u03ff' or '\u1f00'<=c<='\u1fff' for c in t)
def fold_letters(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('Æ','Ae').replace('œ','oe').replace('Œ','Oe')
    s=s.replace('J','I').replace('j','i').replace('V','U').replace('v','u').replace('I','l')
    s=s.replace('ς','σ')
    return s
def key(tok, ocr=False):
    if is_greek(tok):
        g=fold_letters(tok).lower()
        return re.sub(r'[^\w'+re.escape(PUN)+']','',g)
    letters=''.join(c for c in fold_letters(tok) if c.isalnum())
    pun=''.join(c for c in tok if c in PUN)
    return letters+'|'+pun
def tei_tokens():
    toks=[]
    leaf=523
    for f in sorted(glob.glob(CH+'[0-9]*.md')):
        body=open(f,encoding='utf-8').read().split('---',2)[2]
        body=re.sub(r'^#+\s*','',body,flags=re.M).replace('*','').replace('|',' ').replace('--',' ')
        pos=0
        parts=re.split(r'(\[\d{4}[A-D]?\])',body)
        for p in parts:
            m=re.fullmatch(r'\[(\d{4})[A-D]?\]',p)
            if m:
                c=int(m.group(1)); leaf=c if c%2 else c-1
                continue
            for w in p.split():
                toks.append({'t':w,'leaf':leaf,'chunk':f[-7:-3]})
    # merge pure-punct tokens into previous
    out=[]
    for t in toks:
        if out and not any(c.isalnum() for c in t['t']) and len(t['t'])<=3:
            out[-1]['t']+=t['t']; continue
        out.append(t)
    return out
