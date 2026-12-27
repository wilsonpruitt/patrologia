import re,csv,glob
D='/Users/wilsonpruitt/patrologia/translate/palestine-p2/'
MK=re.compile(r'\[\^\d+\]|\[b: \w\] ?|\n+## Notes.*',re.S)
def load(n): 
    s=open(D+f'{n}.en.md').read(); i=s.index('\n## Notes'); return s[:i],s[i:]
def strip(body):
    out=[];mp=[];i=0
    for m in re.finditer(r'\[\^\d+\]|\[b: \w\] ?',body):
        for k in range(i,m.start()): out.append(body[k]); mp.append(k)
        i=m.end()
    for k in range(i,len(body)): out.append(body[k]); mp.append(k)
    return ''.join(out),mp
def find(n,eng):
    body,_=load(n); t,mp=strip(body); c=t.count(eng)
    if c!=1: return c,None,None
    a=t.index(eng); return 1,mp[a],mp[a+len(eng)-1]+1
def rows():
    r=[]
    for f in sorted(glob.glob(D+'blind/FINDINGS-B*.tsv')):
        for x in csv.reader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE):
            if x[0].startswith('ap-'): r.append((f[-6:-4],x))
    return r
