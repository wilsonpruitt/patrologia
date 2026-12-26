"""locate.py <rows.json>: fill tei_find / tei_replace from chunk_find / chunk_replace, across line breaks and tags of the TEI as patched so far."""
import json,re,sys
R='/Users/wilsonpruitt/patrologia/'; rows=json.load(open(sys.argv[1]))
cur=open(R+'sources/pl/tei/11552.xml').read()
for p in json.load(open(R+'data/tei-patches/11552.json'))['patches']: cur=cur.replace(p['find'],p['replace'],1)
for r in rows:
    ms=list(re.finditer(r'(?:\s|<[^>]+>)+'.join(map(re.escape,r['chunk_find'].split())),cur)); assert len(ms)==1,(r['col'],len(ms))
    g=h=ms[0].group(0)
    for x,y in zip(r['chunk_find'].split(),r['chunk_replace'].split()):
        if x!=y:
            k=[m for m in re.finditer(r'(?<![\w])'+re.escape(x)+r'(?![\w])',h)]; assert len(k)==1,(r['col'],x); h=h[:k[0].start()]+y+h[k[0].end():]
    r['tei_find'],r['tei_replace']=g,h; print(r['col'],repr(g),'->',repr(h))
json.dump(rows,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
