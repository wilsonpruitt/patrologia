import re,json,difflib,sys
sys.argv=['x']
exec(open('scrip.py').read().split("res=[]")[0])
res=json.load(open('/private/tmp/claude-501/s/826141793762/scratchpad/vicB17/scrip.json'))
BK={'isa':'Is','isai':'Is','gen':'Gn','luc':'Lc','matth':'Mt','joan':'Jo','psal':'Ps','hebr':'Hbr','philip':'Phlp','dan':'Dn','deut':'Dt','exod':'Ex','ose':'Os','osee':'Os','eccli':'Sir','act':'Act','apoc':'Apc','rom':'Rom','i cor':'1Cor','ii cor':'2Cor','iv reg':'4Rg','ezech':'Ez','jud':'Jdc','job':'Job','cor':'1Cor'}
def rom(s):
    s=s.upper().strip('.,; ')
    v={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}; t=0
    for i,c in enumerate(s):
        if c not in v: return None
        t+= -v[c] if i+1<len(s) and v[s[i+1]]>v[c] else v[c]
    return t
def parse(loc):
    if not loc: return []
    loc=loc.strip('() ').strip()
    out=[]; last=None
    for part in loc.split(';'):
        part=part.strip().rstrip('.')
        m=re.match(r'^(?:([IV]+)\s+)?([A-Za-z]+)\.?,?\s*([IVXLC]+)\.?$',part)
        if not m: out.append((part,None,None)); continue
        pre,bk,ch=m.groups(); key=((pre.lower()+' ') if pre else '')+bk.lower()
        if key=='cor' : key='1cor'
        ab=BK.get(key) or BK.get(bk.lower())
        out.append((part,ab,rom(ch)))
    return out
rows=[]
for n,r in enumerate(res,1):
    q=norm(r['quote']); loc=r['loc']
    # best verse set: verses with hit count
    hv=sorted(r['hits'].items(),key=lambda a:-a[1])
    top=[h for h,c in hv if c>=max(1,hv[0][1]*0.5)] if hv else []
    if not top: rows.append((n,r['col'],loc,r['quote'][:70],'NOT FOUND (not Scripture or heavily altered)','',0,'')); continue
    # contiguous range in flat order
    refs=[v for v,_ in V]; ids=sorted(refs.index(t) for t in top)
    # cluster around best
    b=refs.index(hv[0][0]); lo=b;hi=b
    for i in ids:
        if abs(i-b)<=6: lo=min(lo,i); hi=max(hi,i)
    lo=max(lo-0,0); hi=hi
    vw=[]; 
    for i in range(lo,hi+1): vw+=V[i][1]
    sm=difflib.SequenceMatcher(None,q,vw,autojunk=False)
    # coverage = matched words / len(q)
    mt=sum(bk.size for bk in sm.get_matching_blocks())
    cov=mt/len(q)
    diffs=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!='equal' and (i2-i1)<=4 and (j2-j1)<=4 and tag!='insert' and tag!='delete' or (tag in('insert','delete') and (i2-i1)+(j2-j1)<=3):
            diffs.append(f"{' '.join(q[i1:i2])}>{' '.join(vw[j1:j2])}")
    ref=refs[lo] if lo==hi else f'{refs[lo]}-{refs[hi]}'
    # locator check
    chk=''
    P=parse(loc)
    if P:
        bref=refs[b]; bb=re.match(r'(\S+) (\d+):(\d+)',bref)
        okc=[ (ab==bb.group(1) and ch==int(bb.group(2))) for _,ab,ch in P if ab]
        chk='ok' if any(okc) else ('WRONG? printed '+loc+' vs found '+bref if cov>=0.6 else 'unverified')
    rows.append((n,r['col'],loc or '',r['quote'][:70],ref,round(cov,2),'; '.join(diffs[:5]),chk))
json.dump(rows,open('/private/tmp/claude-501/s/826141793762/scratchpad/vicB17/scrip-rows.json','w'),ensure_ascii=False)
from collections import Counter
print(len(rows),Counter(r[7].split()[0] if r[7] else '-' for r in rows))
for r in rows:
    if r[7].startswith('WRONG') or r[4].startswith('NOT'): print(r)
