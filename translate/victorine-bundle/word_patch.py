"""word_patch.py: add stint patches to data/tei-patches/<idno>.json by phrase. Rows (col, ours, print, why). The phrase is found with any white
space or tags between its words, exactly once; each word is replaced AT ITS OWN PLACE (an earlier version replaced by search and hit a wrong word)."""
import json,re,sys
def run(idno,rows,cur,tag,drop=lambda x:False):
    p=f'data/tei-patches/{idno}.json'; d=json.load(open(p)); d['patches']=[x for x in d['patches'] if not drop(x)]
    for x in d['patches']: assert cur.count(x['find'])==1,('base',x['col'],cur.count(x['find']),x['find'][:60]); cur=cur.replace(x['find'],x['replace'])
    for c,a,b,w in rows:
        A,B=a.split(),b.split(); assert len(A)==len(B),(c,a,b)
        S=r'((?:\s|<[^>]+>)+)'; m=list(re.finditer(S.join('('+re.escape(t)+')' for t in A),cur)); assert len(m)==1,(c,a,len(m)); m=m[0]
        r=''.join(B[i//2] if i%2==0 else m[i+1] for i in range(2*len(A)-1)); f=m[0]; assert cur.count(f)==1,(c,'find not unique'); cur=cur.replace(f,r)
        d['patches'].append(dict(work=d['patches'][0]['work'],col=c,find=f,replace=r,why=f'[{tag}] {w}')); print(c,re.sub(r'\s+',' ',f),'=>',re.sub(r'\s+',' ',r))
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); return cur
