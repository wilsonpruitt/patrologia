import re,sys,html
P='/Users/wilsonpruitt/patrologia/'
t=open(P+'sources/pl/tei/11101.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
s=re.sub(r'<pb n="([^"]+)"[^>]*/>',r' [\1] ',b); s=html.unescape(re.sub(r'<[^>]+>',' ',s)); s=re.sub(r'\s+',' ',s)
for q in sys.argv[1:]:
    for m in re.finditer(q,s): print(q,'::',s[max(0,m.start()-70):m.end()+60]); 
