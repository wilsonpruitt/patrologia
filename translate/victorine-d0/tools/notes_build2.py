import json,re
exec(open('notes_split.py').read().split("pat=re.compile")[0])
STARTS={201:[0,38,87,153,211,235,273],235:[1,44,82,125,185,211],195:[0,42,80,111,167],199:[0,41,122,140,184,222],269:[0]}
pat=re.compile(r'^\(\s*\w{1,4}\*?[\).]?')
notes={}; prev=None
order=[]
for odd,exp in EXP.items():
    toks=st.get(f'{odd}:0',[])+st.get(f'{odd}:1',[])
    if odd==269: toks=toks[1:]; starts=[0]
    elif odd in STARTS: starts=STARTS[odd]
    else: starts=[i for i,t in enumerate(toks) if pat.match(t) and (i==0 or toks[i-1].endswith(('.',':',';','|',',')))]
    assert len(starts)==len(exp),(odd,len(starts),len(exp))
    if starts[0]>0 and prev:
        cont=toks[:starts[0]]
        notes[prev]+=cont
    for k,n in enumerate(exp):
        a=starts[k]; b=starts[k+1] if k+1<len(starts) else len(toks)
        seg=toks[a:b]
        if odd!=269:
            m=re.match(r'^\(\s*\w{1,4}\*?\)(.+)$',seg[0])
            seg=([m.group(1)]+seg[1:]) if m else (seg[1:] if pat.match(seg[0]) else seg)
        # strip a key glued to a word like (52)Insula
        if odd!=269 and seg and False: pass
        notes[n]=seg; prev=n; order.append(n)
for n in order:
    t=' '.join(w for w in notes[n] if w!='|')
    t=re.sub(r'^\(\d+\*?\)\s*','',t)
    notes[n]=t
json.dump({'order':order,'notes':notes},open(D+'notes_raw.json','w'),ensure_ascii=False,indent=0)
for n in order: print(f'[{n}] {notes[n]}\n')
