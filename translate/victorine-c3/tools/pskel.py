# pskel.py: paragraph skeleton of the patched TEI: for each <p> / head: first 6 words, column at start; prints by sheet
import re,html,sys
t=open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/sweep-data/patched.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
cur='?'; out=[]
for part in re.split(r'(<pb n="[^"]*"/>|<p>|<head[^>]*>.*?</head>)',b,flags=re.S):
    m=re.fullmatch(r'<pb n="([^"]*)"/>',part)
    if m: cur=m.group(1); continue
    if part=='<p>': out.append([cur,'P',None]); continue
    if part.startswith('<head'): out.append([cur,'H',re.sub(r'<[^>]+>','',part)]); continue
    if out and out[-1][2] is None:
        s=html.unescape(re.sub(r'<[^>]+>',' ',part)); out[-1][2]=' '.join(s.split()[:7])
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for c,k,s in out:
    mm=re.match(r'\d+',c)
    if not mm: continue
    n=int(mm.group())
    if lo<=n<=hi: print(c,k,s)
