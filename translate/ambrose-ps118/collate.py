import re,glob,difflib,json,os
from collections import Counter
P=os.path.expanduser('~/patrologia/sources/pl/tei/6966.xml');A=os.path.expanduser('~/wroot-press-backups/press/ambrose-psalm-118/vol1/*.md')
t=open(P).read();b=t[t.index('<body'):]
divs=re.split(r'<div1>',b)[1:]
def norm(w):
    w=w.lower().replace('j','i').replace('v','u').replace('æ','ae').replace('œ','oe')
    w=re.sub('[^a-zα-ωἀ-ῼ]','',w)
    for x,y in (('ae','e'),('oe','e'),('y','i'),('ph','f'),('th','t'),('ch','c'),('h',''),('adf','aff'),('adp','app'),('ads','ass'),('adt','att'),('adc','acc'),('adq','acq'),('adl','all'),('adn','ann'),('adr','arr'),('adg','agg'),('inm','imm'),('inp','imp'),('inb','imb'),('inl','ill'),('inr','irr'),('conl','coll'),('conp','comp'),('conm','comm'),('conb','comb'),('conr','corr'),('exs','ex'),('tt','t'),('ci','ti'),('mpn','mn'),('ii','i'),('quu','cu'),('quo','co')): w=w.replace(x,y)
    return w
def toks(s): return [(norm(w),w) for w in s.split() if norm(w)]
def migne(d):
    d=re.sub(r'<note>.*?</note>',' ',d,flags=re.S);d=re.sub(r'<emph>\s*\d+\s*</emph>',' ',d)
    d=re.sub(r'<head>\s*[\dIVXLC.\s]*</head>',' ',d);d=re.sub(r'<head>.*?</head>',' ',d,count=1,flags=re.S)
    d=re.sub(r'-\s*<pb n="[^"]*"/>\s*','',d);return re.sub(r'<[^>]+>',' ',d)
def ours(f):
    m=open(f).read();m=m.split('## Latin')[1].split('## English')[0]
    m=re.sub(r'<!--.*?-->','',m,flags=re.S);m=re.sub(r'\[\^[^\]]*\]','',m);m=re.sub(r'(?m)^#.*$','',m);return re.sub(r'[*_—–]',' ',m)
out=[];tot=0
for i,(d,f) in enumerate(zip(divs,sorted(glob.glob(A)))):
    a=toks(migne(d));c=toks(ours(f));tot+=len(a)
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in c],autojunk=False).get_opcodes():
        if op=='equal':continue
        A1=' '.join(x[1] for x in a[i1:i2]);C1=' '.join(x[1] for x in c[j1:j2])
        if ''.join(x[0] for x in a[i1:i2])==''.join(x[0] for x in c[j1:j2]):continue
        out.append(dict(sermon=i,migne=A1,csel=C1,nm=i2-i1,nc=j2-j1,ctx=' '.join(x[1] for x in a[max(0,i1-5):i1])+' [..] '+' '.join(x[1] for x in a[i2:i2+4])))
print(tot,len(out),'migne-words-in-variants',sum(o['nm'] for o in out),'csel',sum(o['nc'] for o in out))
print('one-word',sum(1 for o in out if o['nm']<=1 and o['nc']<=1),'>=5 words',sum(1 for o in out if max(o['nm'],o['nc'])>=5))
json.dump(out,open(os.path.dirname(__file__)+'/variants.json','w'),ensure_ascii=False,indent=0)
print(Counter(o['sermon'] for o in out))
import random;random.seed(2)
for o in random.sample(out,45):print(o['sermon'],'| M:',o['migne'],'| C:',o['csel'],'|',o['ctx'])
print('LONG');
for o in sorted(out,key=lambda o:-max(o['nm'],o['nc']))[:25]:print(o['sermon'],o['nm'],o['nc'],'| M:',o['migne'][:160],'| C:',o['csel'][:160])
