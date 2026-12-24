import json,collections,re,sys,pickle
from common import *
import common
from an2 import freq,fold_rare
f,_=freq()
def fr(s): return f.get(fold_rare(s),0)
def words(s): return [w for w in re.split(r'[^A-Za-zÀ-ÿæœÆŒ]+',s) if w]
def lets(s): return ''.join(words(s)).lower()
def isgreek(s): return any('\u0370'<=c<='\u1fff' for c in s)
def run(path):
    O=json.load(open(path)); by=collections.defaultdict(list)
    for o in O: by[(o['leaf'],o['a'],o['b'])].append(o)
    F={}
    def add(o,why): 
        k=(o['leaf'],o['a']); 
        if k not in F or o['n']>F[k][0]['n']: F[k]=(o,why)
    for k,L in by.items():
        if k[1]==k[2]:
            cp=set(); n=0; b=None
            for o in L:
                ws=[w for w in words(o['alt']) if len(w)>=2 and fr(w)>=20]
                if ws and (len(ws)>1 or len(ws[0])>=2):
                    cp|=set(o['copies']); n+=o['n']
                    if not b or o['n']>b['n']: b=o
            if b and len(cp)>=2 and n>=8: add(dict(b,copies=sorted(cp),n=n),'insert')
            continue
        if isgreek(L[0]['tei']): continue
        for o in L:
            if o['kind']=='unconf':
                if len(lets(o['tei']))>=2: add(o,'unconfirmed')
                continue
            if len(o['copies'])<2: continue
            n,cn=o['n'],o['cn']; tw,aw=words(o['tei']),words(o['alt'])
            if o['kind'] in('letters','case','space'):
                if not aw or n<6 or n<cn: continue
                if o['kind']=='case' or lets(o['tei'])==lets(o['alt']):
                    if o['kind']=='space' or len(tw)!=len(aw):
                        # joined / split: only if every new piece is a word and some old piece is not
                        if all(fr(w)>=5 for w in aw) and any(fr(w)<5 for w in tw) or (cn==0 and all(fr(w)>=50 and len(w)>1 for w in aw)): add(o,'space')
                    elif n>=12: add(o,'case')
                    continue
                if len(aw)!=len(tw) and not(cn==0): continue
                fa=min(fr(w) for w in aw); ft=min((fr(w) for w in tw),default=0)
                if any(len(w)==1 and w.lower() not in 'aeo' for w in aw): continue
                if fa>=1 and fa*50>=ft: add(o,'letters')
                elif cn==0 and fa>=1 and n>=15: add(o,'letters')
            elif o['kind']=='punct':
                ta,tt=re.sub(r'[\w\s]','',o['alt']),re.sub(r'[\w\s]','',o['tei'])
                if len(o['copies'])>=3 and n>=12 and cn<=2 and ta!=tt: add(o,'punct')
    return F
if __name__=='__main__':
    F=run(sys.argv[1]); print(len(F),collections.Counter(w for _,w in F.values()))
    json.dump([dict(o,why=w) for o,w in F.values()],open(sys.argv[2],'w'),ensure_ascii=False)
    for k,(o,w) in sorted(F.items()): print(w,o['leaf'],o['tei'],'->',o['alt'],len(o['copies']),o['n'],'/',o['cn'],'|',o['ctx'])
