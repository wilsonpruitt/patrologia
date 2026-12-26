# rebuild the two tables of chapters (Book I at 175-182, Book II at 365-372) in plate order.
# Faults of our file (all from the digitizer's band-by-band reading): (1) the first line of an item that straddles two bands is
# lifted out to the start of its band as bare text before <list>, its end left as an item without CAP. after the next <pb>;
# (2) the head CAPITULA ... PARTIS stands one band too early, before the last chapters of the part before it.
import re,sys,json
ROOT='/Users/wilsonpruitt/patrologia/'
RN={'I':1,'V':5,'X':10,'L':50}
def r2i(r):
    v=0;p=0
    for ch in reversed(r):
        n=RN[ch]; v+= -n if n<p else n; p=max(p,n)
    return v
NUM=re.compile(r'\s*CAP(?:UT)?\.? ?(PRIMUM|[IVXL]+)\b')
def parse(region):
    units=[]
    pos=0
    tok=re.compile(r'<pb n="([^"]*)"/>|<emph>(.*?)</emph>|<item>(.*?)</item>|</?(?:p|list)>|([^<]+)',re.S)
    for m in tok.finditer(region):
        if m.group(1): units.append(['pb',m.group(1)])
        elif m.group(2) is not None:
            inner=m.group(2)
            for pbm in re.finditer(r'<pb n="([^"]*)"/>',inner): units.append(['pb',pbm.group(1)])
            units.append(['head',re.sub(r'<pb n="[^"]*"/>','',inner).strip()])
        elif m.group(3) is not None:
            inner=m.group(3)
            if '<pb' in inner: raise Exception('pb in item')
            units.append(['item',inner.strip()])
        elif m.group(4) is not None:
            if m.group(4).strip(): units.append(['frag',m.group(4).strip()])
    return units
def number(t):
    m=NUM.match(t)
    if not m: return None
    return 1 if m.group(1)=='PRIMUM' else r2i(m.group(1))
def rebuild(region,report,extra_heads=None):
    U=parse(region)
    U=[u for u in U if not (u[0]=='pb' and len(u[1])==4)]   # bare pb (no band letter): stray
    # 1 join fragments with continuations
    out=[]; i=0
    pend=[]   # frags waiting for their continuation
    # first pass: locate fragments and the continuation after them
    n=len(U)
    cont_for={}
    for i,u in enumerate(U):
        if u[0]=='frag':
            j=i+1
            while j<n and not (U[j][0]=='item' and number(U[j][1]) is None): j+=1
            assert j<n,('no continuation',u)
            cont_for[i]=j
    drop=set(); merged={}
    for i,j in cont_for.items():
        # the pb directly before the continuation
        k=j-1
        while U[k][0]!='pb': k-=1
        assert all(U[q][0] in('pb','head') for q in range(k,j)),(U[k:j+1])
        merged[j]=['item',U[i][1]+'\n<pb n="%s"/>'%U[k][1]+U[j][1]]
        drop.add(i); drop.add(k)
        report.append('joined "%s" | %s | "%s"'%(U[i][1][:45],U[k][1],U[j][1][:30]))
    V=[]
    for q,u in enumerate(U):
        if q in drop: continue
        V.append(merged.get(q,u))
    # 2 heads: remove, re-place before item 1 of the part
    heads=[u[1] for u in V if u[0]=='head']
    V=[u for u in V if u[0]!='head']
    # the final line (Secundi libri partes...) is a head-type unit without part; keep it separately
    tail=[h for h in heads if 'ante ipsum ponentur' in h]
    heads=[h for h in heads if 'ante ipsum ponentur' not in h]
    for k,t in sorted((extra_heads or {}).items()): heads.insert(k,t)
    # part start = item numbered 1
    ones=[q for q,u in enumerate(V) if u[0]=='item' and number(u[1])==1]
    assert len(ones)==len(heads),(len(ones),len(heads))
    # check numerals ascend within parts
    nums=[(q,number(u[1])) for q,u in enumerate(V) if u[0]=='item']
    W=[]
    hi=0
    for q,u in enumerate(V):
        if q in ones:
            W.append(['head',heads[hi]]); hi+=1
        W.append(u)
    return W,tail
def render(W,tail):
    o=[]; st=None  # st: None | 'p' | 'list'
    def close():
        nonlocal st
        if st=='list': o.append('            </list>\n'); st='p'
    for u in W:
        if u[0]=='head':
            close()
            if st=='p': o.append('          </p>\n'); st=None
            o.append('<p>\n            <emph>%s</emph>\n'%u[1]); st='p'
        elif u[0]=='pb':
            close(); o.append('\n<pb n="%s"/>\n'%u[1])
        else:
            if st!='list':
                if st is None: o.append('<p>\n'); 
                o.append('<list>\n'); st='list'
            o.append('<item>%s</item>\n'%u[1])
    close()
    if st=='p': o.append('          </p>\n')
    for t in tail: o.append('<p>\n            <emph>%s</emph>\n</p>\n'%t)
    return ''.join(o)
