import json,sys,re
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5/sweep')
from common import fold,conf
import difflib
D='/private/tmp/claude-501/s/826141793762/scratchpad/c5p/fm/'
for pg in sys.argv[1:]:
    out=[]
    for (i,o,b,x,y,w,h,col) in json.load(open(D+pg+'.json')):
        ko=fold(o);kb=fold(b) if b!='(absent)' else ''
        if kb and (ko.startswith(kb) or ko.endswith(kb) or kb.startswith(ko) or len(kb)<=2): continue
        if kb and conf(ko)==conf(kb): continue
        if kb and difflib.SequenceMatcher(None,ko,kb).ratio()>=0.8: continue
        out.append(f'{col}:{o}~{b}@{x},{y}')
    print(pg,len(out),' | '.join(out))
