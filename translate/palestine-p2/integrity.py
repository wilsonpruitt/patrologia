import re,glob
D='/Users/wilsonpruitt/patrologia/translate/palestine-p2/'; heads=[];cols=[];tot=notes=0;bad=[]
for n in range(1,46):
    s=open(D+f'ap-{n:03d}.en.md').read(); body,_,nt=s.partition('## Notes'); body=body.split('---',1)[1]
    a=[int(x) for x in re.findall(r'\[\^(\d+)\]',body)]; d=[int(x) for x in re.findall(r'^\[\^(\d+)\]:',nt,re.M)]
    if a!=list(range(1,len(a)+1)) or d!=a: bad.append((n,'notes',len(a),len(d)))
    notes+=len(d); tot+=len(re.sub(r'\[[^\]]*\]','',body).split())
    heads+=[int(x) for x in re.findall(r'^(?:\[\d+\] )?(?:\[b: \w\] ?)*(\d+)\. [A-Z]',body,re.M)]
    c=[int(x) for x in re.findall(r'\[(1[48]\d\d|1[5-7]\d\d)\]',body)]; cols+=c
    if body.count('«')!=body.count('»'): bad.append((n,'guillemets',body.count('«'),body.count('»')))
    for m in re.findall(r'\[b: [^A-D]\]|—|TODO|\?\?',body): bad.append((n,'mark',m))
print('words',tot,'notes',notes); print('homilies missing',sorted(set(range(1,131))-set(heads)),'double',[h for h in set(heads) if heads.count(h)>1],'in order',heads==sorted(heads))
exp=[2*p-13 if p%2 else 2*p-12 for p in range(720,935)]
print('columns missing',[c for c in exp if c not in cols],'extra',[c for c in cols if c not in exp],'double',sorted({c for c in cols if cols.count(c)>1})); print(bad)
