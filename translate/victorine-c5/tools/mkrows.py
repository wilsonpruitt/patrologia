"""mkrows.py <in.json> <out.json>: [[col,chunk,ours,plate,why],...] -> rows for apply_rows.py (finds the TEI spelling with its line breaks)"""
import json,re,sys
R='/Users/wilsonpruitt/patrologia/'; xml=open(R+'sources/pl/tei/11082.xml').read()
for p in json.load(open(R+'data/tei-patches/11082.json'))['patches']: xml=xml.replace(p['find'],p['replace'],1)
rows=[]
for c,k,a,b,w in json.load(open(sys.argv[1])):
    m=re.findall(re.escape(a).replace(r'\ ',r'\s+'),xml); assert len(m)==1,(c,len(m),a); t=m[0]; ws=re.findall(r'\s+',t); bw=b.split(' ')
    tb=''.join(x+(ws[i] if i<len(ws) else '') for i,x in enumerate(bw)) if len(ws)==len(bw)-1 else b
    n=open(R+f'src/latin/11082/{k}.md').read().count(a); assert n==1,('chunk',c,n,a)
    rows.append(dict(col=c,chunk=k,tei_find=t,tei_replace=tb,chunk_find=a,chunk_replace=b,why=w))
json.dump(rows,open(sys.argv[2],'w'),ensure_ascii=False,indent=1); print(len(rows),'rows')
