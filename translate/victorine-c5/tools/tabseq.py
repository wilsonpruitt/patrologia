import re,sys
x=open(sys.argv[1] if len(sys.argv)>1 else '/Users/wilsonpruitt/patrologia/sources/pl/tei/11082.xml',encoding='utf-8').read(); b=x[x.find('<text'):]
rom={'I':1,'V':5,'X':10,'L':50}
def r2i(r):
    v=0;p=0
    for ch in reversed(r):
        n=rom[ch]; v+= -n if n<p else n; p=max(p,n)
    return v
def tab(start,end):
    i=b.find(start); j=b.find(end,i); return b[i:j]
for name,s,e in [('I','<head>TABULA PRIORIS LIBRI.</head>','LIBRI PRIORIS DE SACRAMENTIS PROLOGUS'),('II','TABULA LIBRI SECUNDI.</head>','<head>PARS PRIMA.</head>')]:
    t=tab(s,e)
    ev=[(m.start(),m[0]) for m in re.finditer(r'<pb[^>]*>|<emph>.*?</emph>|CAP(?:UT)?\.? ?(?:PRIMUM|[IVXL]+)\b\.?',t,re.S)]
    last=0;out=[]
    for p,s_ in ev:
        if s_.startswith('<pb'): out.append('|'+re.search(r'n="([^"]*)"',s_)[1]); continue
        if s_.startswith('<emph'): out.append('<'+re.sub(r'\s+',' ',re.sub('<[^>]+>','',s_))+'>'); last=0; continue
        m=re.search(r'(PRIMUM|[IVXL]+)',s_[3:]); n=1 if m[1]=='PRIMUM' else r2i(m[1])
        out.append(str(n)+('!' if n!=last+1 else ''))
        last=n
    print(name,' '.join(out)); print()
