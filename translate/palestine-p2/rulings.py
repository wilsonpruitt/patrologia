# Coordinator's rulings on the blind findings: accept unless listed. Applies to ap-NNN.en.md, keeping [^n] and [b: X] in place.
import sys,re,difflib,csv; sys.path.insert(0,'.')
from blindlib import *
REJ={ # ref: reason
**dict.fromkeys('727.04-05 727.18-19 728.16 728.48 740.04-05 741.15 742.18-19 765.06 764.25 772.33 774.29 775.26 778.18 779.28 820.05-06'.split(),'present wording better or idiom of the verse'),
**dict.fromkeys('729.37 772.19 774.45 777.09 777.22 777.24 785.38 789.15 847.31 850.42'.split(),'ἄφρων: "fool, foolish" stands beside "senseless"'),
**dict.fromkeys('785.02 789.40 790.24 790.35 791.08 791.12'.split(),'men-pleaser stays'),
**dict.fromkeys('752.39 780.36 842.54 822.43-44'.split(),'global spelling pass')}
CUS={'727.20':'When you eat, wait for one another.','746.08':'on the pretext, so they claim, of compassion','774.28':'For he who fears the commandment above all',
'810.51':'we must not laugh to scorn or gloat over our own member',
'902.15-16':'and yielded the headship of the people to him whom God had chosen'}
FORCE={'776.13'}   # N rows accepted
log=[];ed={}
for b,x in rows():
    x=[y.strip('"').replace('""','"') if y.startswith('"') else y for y in x]; n,ref,eng,new,cl=x[0],x[3].split(' (')[0],x[5],x[7],x[8]
    if cl=='N' and ref not in FORCE: log.append((b,n,ref,cl,'kept: print noted',eng,'')); continue
    if ref in REJ: log.append((b,n,ref,cl,'rejected: '+REJ[ref],eng,'')); continue
    if '--' in ref: pass
    new=CUS.get(ref,new); new=re.sub(r' \[keep.*','',new)
    if new==eng: log.append((b,n,ref,cl,'same',eng,'')); continue
    ed.setdefault(n,[]).append((b,ref,cl,eng,new))
def splice(seg,new):
    "carry markers of seg into new by word alignment"
    tk=re.findall(r'\[\^\d+\]|\[b: \w\] ?|\n+|[^\s\[]+|\[(?!\^|b:)[^\]]*\]|\[| +',seg); w=[];mk=[]
    for t in tk:
        if re.match(r'\[\^\d+\]|\[b: \w\]',t): mk.append((len(w),t))
        elif t.strip(): w.append(t)
    nw=new.split(); 
    if not mk: return new
    sm=difflib.SequenceMatcher(None,[re.sub(r'\W','',a).lower() for a in w],[re.sub(r'\W','',a).lower() for a in nw],autojunk=False); mp={}
    for o,a,z,c,d in sm.get_opcodes():
        for i in range(a,z+1): mp.setdefault(i,min(c+(i-a),d) if o!='delete' else c)
    out=[[] for _ in range(len(nw)+1)]
    for i,t in mk: out[mp.get(i,len(nw))].append(t)
    s=''
    for i,a in enumerate(nw):
        pre=''.join(out[i]); notes=''.join(re.findall(r'\[\^\d+\]',pre)); band=''.join(re.findall(r'\[b: \w\]',pre))
        s+=notes+(' ' if i else '')+(band+' ' if band else '')+a
    t=''.join(out[len(nw)]); return s+t
if __name__=='__main__':
    DRY='--dry' in sys.argv; k=0
    for n,L in ed.items():
        for b,ref,cl,eng,new in L:
            c,a,z=find(n,eng)
            if c!=1: log.append((b,n,ref,cl,f'NOT FOUND x{c}',eng,new)); continue
            body,nt=load(n); seg=body[a:z]; r=splice(seg,new)
            assert re.findall(r'\[\^\d+\]',seg)==re.findall(r'\[\^\d+\]',r),(ref,seg,r)
            if not DRY: open(D+f'{n}.en.md','w').write(body[:a]+r+body[z:]+nt)
            k+=1; log.append((b,n,ref,cl,'accepted',seg,r))
    with open(D+'blind/RULINGS.tsv','w') as f:
        w=csv.writer(f,delimiter='\t'); w.writerow('reader chunk ref class ruling old new'.split()); w.writerows(log)
    print(k,'accepted'); 
    for l in log:
        if 'NOT' in l[4]: print(l)
        elif l[4]=='accepted' and '[' in l[5]: print(l[2],'|',l[5],'=>',l[6])
