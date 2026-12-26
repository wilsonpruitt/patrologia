import sys,os,re,json,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/sweep')
from common import fold,S
D='/private/tmp/claude-501/s/826141793762/scratchpad/d0-setup/'
VOC=json.load(open(S+'vocab.json'))
# lexicon from TEI of this work: fold -> most common lowercase spelling (ae/oe digraphs)
t=open('/Users/wilsonpruitt/patrologia/sources/pl/tei/11101.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
import html
txt=html.unescape(re.sub(r'<[^>]+>',' ',b))
cnt=collections.defaultdict(collections.Counter)
for w in re.findall(r"[A-Za-zÀ-ÿœæ]+",txt):
    cnt[fold(w)][w.lower()]+=1
LEX={k:v.most_common(1)[0][0] for k,v in cnt.items()}
def lig(w): return w.replace('ae','æ').replace('oe','œ')
stream=json.load(open(D+'notes_stream.json'))
out=[];unk=[]
for key,toks in stream:
    new=[]
    for tk in toks:
        m=re.fullmatch(r"([^\wæœ]*)([\wæœ]+)([^\wæœ]*)",tk)
        if not m: new.append(tk); continue
        pre,w,post=m.groups(); k=fold(w)
        if re.search(r'\d',w) or len(w)<2: new.append(tk); continue
        if k in LEX:
            s=LEX[k]; s=lig(s)
            if w[0].isupper(): s=s[0].upper()+s[1:]
            new.append(pre+s+post)
        else:
            # try ligature repairs: z->ae, z->e, e->ae
            cands=[]
            if 'z' in w.lower(): cands+= [re.sub('z','ae',w,flags=re.I),re.sub('z','e',w,flags=re.I)]
            cands+=[w.replace('e','ae',i) for i in range(1,3)] if False else []
            fixed=None
            for c in cands:
                if fold(c) in LEX or VOC.get(fold(c),0)>=2: fixed=c; break
            if fixed:
                fx=LEX.get(fold(fixed),fixed.lower()); fx=lig(fx)
                if w[0].isupper(): fx=fx[0].upper()+fx[1:]
                new.append(pre+fx+post); continue
            if VOC.get(k,0)>=2:
                s=lig(w) if False else w
                new.append(tk)
            else: new.append(tk); unk.append((key,tk))
    out.append((key,new))
json.dump(out,open(D+'notes_stream2.json','w')); json.dump(unk,open(D+'notes_unk.json','w'))
print(len(unk),'unknown tokens'); print(unk[:80])
