# usage: teipage.py <odd page> : our TEI text for the plate page (cols p and p+1); italic spans as [[ ]], locator notes as {..}
import sys,re,html
t=open('/Users/wilsonpruitt/patrologia/sources/pl/tei/11054.xml',encoding='utf-8').read()
b=t[t.index('<body'):]
p=int(sys.argv[1]); out=[]; cur=None
for part in re.split(r'(<pb n="[^"]*"/>)',b):
    m=re.fullmatch(r'<pb n="(\d+)([A-D])"/>',part)
    if m: cur=(int(m.group(1)),m.group(2)); 
    if m and cur[0] in (p,p+1): out.append(f'<<{m.group(1)}{m.group(2)}>>'); continue
    if cur is None or cur[0] not in (p,p+1):
        if cur is not None and cur[0]>p+1: break
        continue
    s=re.sub(r'<note>(.*?)</note>',r'{\1}',part,flags=re.S)
    s=s.replace('<hi>','[[').replace('</hi>',']]')
    s=re.sub(r'</?(head|p|div\d|list|item)[^>]*>','\n',s)
    out.append(html.unescape(re.sub(r'<[^>]+>','',s)).strip())
print('\n'.join(x for x in out if x.strip()))
