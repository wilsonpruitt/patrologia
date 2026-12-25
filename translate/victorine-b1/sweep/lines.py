import sys,json,re,html
sys.path.insert(0,'/private/tmp/claude-501/s/826141793762/scratchpad/vicB-setup')
from sweep import *
def tei_tokens_ln(idno):
    t=open(ROOT+f'sources/pl/tei/{idno}.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
    toks=[];col=None
    for p in re.split(r'(<pb n="[^"]*"/>)',b):
        m=re.fullmatch(r'<pb n="(\d+)([A-D]?)"/>',p)
        if m: col=m.group(1)+m.group(2); continue
        txt=html.unescape(re.sub(r'<[^>]+>',' ',p))
        for li,line in enumerate(txt.split('\n')):
            for wi,w in enumerate(line.split()):
                toks.append({'t':w,'col':col,'first':wi==0 and li>0})
    f=next(k['col'] for k in toks if k['col'])
    for k in toks:
        if not k['col']: k['col']=f
        c=int(re.match(r'\d+',k['col']).group()); k['page']=c if c%2 else c-1; k['k']=fold(k['t'])
    return [k for k in toks if k['k']]
if __name__=='__main__':
  for idno,vol in [('11090',176),('11077',176),('11071',176),('11060',175)]:
    T=tei_tokens_ln(idno); copies=COPIES[vol]
    st={c:[0,0] for c in copies}
    for pg in sorted(set(t['page'] for t in T)):
        A=[t for t in T if t['page']==pg]
        for c in copies:
            B=ocr_tokens(c,pg); read,ins=match_page(A,B)
            firstidx=set(); last=None
            for j,b in enumerate(B):
                key=(b['h'],b['b'],b['l'])
                if key!=last: firstidx.add(id(b)); last=key
            for i,a in enumerate(A):
                if a['first'] and read[i] and read[i][0]=='eq':
                    st[c][1]+=1
                    if id(read[i][1]) in firstidx: st[c][0]+=1
    print(idno,{c:(v[0],v[1],round(v[0]/max(1,v[1]),2)) for c,v in st.items()})
