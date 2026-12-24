import sys, os, json, re, math, pickle
sys.path.insert(0,'.')
from an2 import *
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
toks=tei_tokens(); byleaf={}
for t in toks: byleaf.setdefault(t['leaf'],[]).append(t)
LEAVES=sorted(byleaf)
CACHE='work/plan.pkl'
def analyse():
    R={}
    for leaf in [l for l in LEAVES if (not os.environ.get('ONLY') or str(l) in os.environ['ONLY'].split(','))]:
        T,keys,conf,geo=process(leaf,toks)
        n=len(T); reasons={}
        for i,t in enumerate(T):
            c=conf.get(i,set())
            if not c: reasons.setdefault(i,[]).append('unconf')
            elif not any(x.startswith('lyon') for x in c): reasons.setdefault(i,[]).append('noLyon')
            if is_greek(t['t']): reasons.setdefault(i,[]).append('greek')
            if '!' in t['t']: reasons.setdefault(i,[]).append('bang')
            if keys[i].startswith('IRREG'): reasons.setdefault(i,[]).append('irreg')
        rec=rare_residue(T,conf,set(reasons))
        for i in rec: reasons.setdefault(i,[]).append('recall')
        R[leaf]=dict(T=T,keys=keys,conf={i:sorted(v) for i,v in conf.items()},geo=geo,reasons=reasons)
        print(leaf,n,len(reasons),flush=True)
    pickle.dump(R,open(CACHE,'wb'))
    return R
if __name__=='__main__':
    R=analyse()
