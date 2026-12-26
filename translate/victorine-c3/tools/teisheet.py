# teisheet.py <odd page> : TEI (patched) lines of columns p and p+1, in document order, with the current anchor
import sys,re,html
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-c3/sweep-data/patched.xml'
p=int(sys.argv[1]); t=open(S,encoding='utf-8').read(); b=t[t.index('<body'):]
cur=None; out=[]
for part in re.split(r'(<pb n="[^"]*"/>)',b):
    m=re.fullmatch(r'<pb n="(\d+)([A-D]?)"/>',part)
    if m: cur=(int(m.group(1)),m.group(2)); out.append(('PB',part)); continue
    if cur and cur[0] in (p,p+1):
        s=re.sub(r'<note>(.*?)</note>',r'{\1}',part,flags=re.S)
        s=re.sub(r'<hi[^>]*>','*',s); s=s.replace('</hi>','*')
        s=re.sub(r'<head[^>]*>(.*?)</head>',r'\n##HEAD \1\n',s,flags=re.S)
        s=re.sub(r'<[^>]+>','',s)
        for ln in html.unescape(s).split('\n'):
            if ln.strip(): out.append((f'{cur[0]}{cur[1]}',ln.strip()))
    elif cur is not None and cur[0] not in (p,p+1): pass
prev=None
for k,v in out:
    if k=='PB':
        m=re.search(r'n="(\d+[A-D]?)"',v); 
        if m and int(re.match(r'\d+',m.group(1)).group())in(p,p+1): print(f'<<{m.group(1)}>>')
    else: print(v)
