# paragraph splits at the plate's indents, only for <p> longer than LIMIT words (the TEI sets whole chapters as one <p>; the chunker never cuts inside a <p>).
import re,json,sys,collections,html,os
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
from lib import *
LIMIT=int(sys.argv[1]) if len(sys.argv)>1 else 1450
ORIG=open(ROOT+'sources/pl/tei/11082.xml',encoding='utf-8').read()
def ocr_indents(sheet):
    out=[]
    d=json.load(open(SD+f'ocr/b54/c{sheet:04d}.json'))
    lines=collections.defaultdict(list)
    for w in d['words']: lines[(w['h'],w['b'],w['n'] if False else w['l'])].append(w)
    for h in (0,1):
        L=[sorted(v,key=lambda w:w['x']) for k,v in lines.items() if k[0]==h]
        xs=[l[0]['x'] for l in L if len(l)>=4]
        if not xs: continue
        c=collections.Counter((x//10)*10 for x in xs); x0=c.most_common(1)[0][0]
        for l in sorted(L,key=lambda l:l[0]['y']):
            if len(l)>=3 and 25<=l[0]['x']-x0<=150:
                ws=[fold(w['t']) for w in l[:4] if fold(w['t'])]
                if len(ws)>=3: out.append((sheet+h,l[0]['y'],ws[:3],' '.join(w['t'] for w in l[:6])))
    return out
splits=[]; report=[]
b0=ORIG.find('<text')
for m in re.finditer(r'<p>(.*?)</p>',ORIG[b0:],re.S):
    raw=m.group(1); st=b0+m.start(1)
    txt=re.sub(r'<note\b[^>]*>.*?</note>',' ',raw,flags=re.S)
    nw=len(re.sub(r'<[^>]+>',' ',txt).split())
    if nw<=LIMIT: continue
    # columns spanned
    pre=ORIG[:st]; c0=re.findall(r'<pb n="(\d+)',pre)[-1]
    cols=[int(c0)]+[int(x) for x in re.findall(r'<pb n="(\d+)',raw)]
    sheets=sorted({c if c%2 else c-1 for c in range(min(cols),max(cols)+1)})
    # tokens with raw positions (outside notes and tags)
    spans=[(x.start(),x.end()) for x in re.finditer(r'<note\b[^>]*>.*?</note>|<[^>]+>',raw,flags=re.S)]
    def inside(p):
        return any(a<=p<b for a,b in spans)
    toks=[(x.start(),fold(x.group())) for x in re.finditer(r'\S+',raw) if not inside(x.start())]
    toks=[(p,k) for p,k in toks if k]
    tk=[k for _,k in toks]
    cand=[]
    for sh in sheets:
        try: cand+=ocr_indents(sh)
        except Exception as e: report.append(f'no OCR sheet {sh}')
    found=[]
    for pg,y,ws,rawl in cand:
        hits=[i for i in range(len(tk)-2) if tk[i:i+3]==ws]
        if len(hits)==1 and hits[0]>40: found.append((hits[0],pg,rawl))
    found.sort()
    # drop splits closer than 120 words to the previous/start/end
    keep=[];lastw=0
    for i,pg,rawl in found:
        if i-lastw>=120 and len(tk)-i>=120: keep.append((i,pg,rawl)); lastw=i
    report.append(f'<p> at {c0} {nw} words, sheets {sheets}: {len(cand)} indent lines, {len(found)} found in text, {len(keep)} splits: '+'; '.join(f'{pg}:{r}' for i,pg,r in keep))
    for i,pg,rawl in keep:
        pos=toks[i][0]
        before=raw[:pos]
        # open inline tags at this point
        stack=[]
        for tm in re.finditer(r'<(/?)(\w+)([^>]*?)(/?)>',before):
            if tm.group(4) or tm.group(2) in('pb','note','lb'): continue
            if tm.group(1):
                if stack and stack[-1][0]==tm.group(2): stack.pop()
            else: stack.append((tm.group(2),tm.group(0)))
        # note spans may contain tags: ignore (removed)
        closing=''.join(f'</{t}>' for t,_ in reversed(stack)); reopen=''.join(o for _,o in stack)
        ctx_b=raw[max(0,pos-45):pos]; ctx_a=raw[pos:pos+45]
        # cut context at word boundaries
        ctx_b=ctx_b[ctx_b.find(' ')+1:] if ' ' in ctx_b else ctx_b
        ctx_a=ctx_a[:ctx_a.rfind(' ')] if ' ' in ctx_a else ctx_a
        find=ctx_b+ctx_a
        rep=ctx_b.rstrip()+closing+'</p>\n<p>'+reopen+ctx_a
        splits.append(dict(col=c0,find=find,replace=rep,why=f'PARAGRAPH split at the plate indent (sheet col {pg}: "{rawl}"): our file sets the whole stretch as one <p> of {nw} words; the plate begins a new paragraph here.'))
json.dump(splits,open(SD+'parsplits.json','w'),ensure_ascii=False,indent=1)
open(F+'PARSPLIT-REPORT.txt','w').write('\n'.join(report)+'\n')
print('\n'.join(report)); print(len(splits),'splits')
