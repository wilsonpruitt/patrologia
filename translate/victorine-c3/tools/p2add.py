# p2add.py col chunk tei_find tei_replace chunk_find chunk_replace why  -> appends to pass2-A.json if each find is unique
import sys,json
R='/Users/wilsonpruitt/patrologia/'
col,chunk,tf,tr,cf,cr,why=sys.argv[1:8]
tei=open(R+'raw/scans/victorine-c3/sweep-data/patched.xml',encoding='utf-8').read()
ch=open(R+f'src/latin/11526/{chunk}.md',encoding='utf-8').read()
a,b=tei.count(tf),ch.count(cf)
assert a==1 and b==1,(a,b)
f=R+'translate/victorine-c3/tools/pass2-A.json'
d=json.load(open(f)); d.append(dict(col=col,chunk=chunk,tei_find=tf,tei_replace=tr,chunk_find=cf,chunk_replace=cr,why=why))
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('ok',len(d))
