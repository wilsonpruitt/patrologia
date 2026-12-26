# CENSUS-SHARED.tsv (priority groups), CENSUS-SHARED-OTHERS.tsv (everything else, per work), from sweep-data/shared-raw.jsonl.
# Runs are merged into stretches (small gaps of <=12 words each side); runs that are Scripture only are left out.
import json,re,collections,sys,difflib
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/census')
from lib import *
A=tei_tokens(SD+'patched.xml'); cm=chunk_map(A)
TT=json.load(open(SD+'titles.json'))
# Vulgate 6-gram coverage of our tokens
VG=set()
for l in open(ROOT+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    w=[fold(x) for x in l.rstrip('\n').split('\t',1)[1].split() if fold(x)]
    for i in range(len(w)-5): VG.add(tuple(w[i:i+6]))
ka=[a[0] for a in A]; N=len(A)
cov=[0]*(N+1)
for s in range(N-5):
    if tuple(ka[s:s+6]) in VG: cov[s]+=1
# prefix over starts, position p covered if any start in [p-5,p]
ps=[0]
for x in cov: ps.append(ps[-1]+x)
def covered(p): return (ps[p+1]-ps[max(p-5,0)])>0
CP=[covered(p) for p in range(N)]
def group(idno):
    t=TT.get(idno,'')
    n=int(idno)
    if idno in ('11052','11103'): return '0-parts(11052 part two / 11103 Sermones)'
    tt=t.replace('<title>','')
    if tt.startswith('Isidorus Hispalensis'): return '2-Isidore'
    if tt.startswith(('Orosius','Eutropius','Paulus Diaconus','Beda')): return '3-Orosius/Eutropius/Paul/Bede'
    if tt.startswith(('Hugo Flaviniacensis','Ado Viennensis','Freculfus')) or 'Chronicon' in tt and ('Hugo' in tt): return '4-Chronica(Hugh,Ado,Freculf)'
    if tt.startswith(('Gregorius Turonensis','Fredegarius','Aimoinus','Annales','Gesta Francorum')) or 'Historia Francorum' in tt or 'Gesta' in tt: return '5-Franks'
    if 11052<=n<=11093 or 11526<=n<=11556 or n in(11515,11577) or 'S. Victor' in t or 'de S. Victore' in t: return '1-Victorine'
    if t.startswith('Ivo Carnotensis'): return '3-Ivo'
    if t.startswith('Bernardus Claraevallensis'): return '4-Bernard'
    if t.startswith('Gregorius I:') or t.startswith('Paterius'): return '5-Gregory'
    if t.startswith('Isidorus Hispalensis'): return '6-Isidore'
    if t.startswith('Petrus Lombardus'): return '7-Lombard'
    return '9-other'
runs=collections.defaultdict(list)
for l in open(SD+'shared-raw.jsonl'):
    r=json.loads(l); runs[r['idno']].append(r)
rows=[]
for idno,rs in runs.items():
    if idno in('10602',): grp='8-Werner'
    else: grp=group(idno)
    rs.sort(key=lambda r:(r['i'],r['j']))
    cl=[]
    for r in rs:
        i0,i1,j0,j1=r['i'],r['i']+r['n'],r['j'],r['j']+r['n']
        hit=None
        for c in cl:
            if 0<=i0-c['i1']<=12 and -3<=j0-c['j1']<=12: hit=c;break
            if i0<c['i1'] and abs((i0-j0)-(c['i1']-c['j1']))<=14 and j0<c['j1']+12: hit=c;break
        if hit: hit['i1']=max(hit['i1'],i1); hit['j1']=max(hit['j1'],j1); hit['runs'].append((i0,i1))
        else: cl.append(dict(i0=i0,i1=i1,j0=j0,j1=j1,runs=[(i0,i1)],bcol=r['bcol']))
    for c in cl:
        # matched words = union of run positions
        pos=set()
        for a,b in c['runs']: pos.update(range(a,b))
        matched=len(pos)
        sc=sum(1 for p in pos if CP[p])/matched
        if sc>=0.85: continue
        rows.append(dict(grp=grp,idno=idno,i0=c['i0'],i1=c['i1'],j0=c['j0'],j1=c['j1'],matched=matched,sc=sc,bcol=c['bcol']))
rows.sort(key=lambda r:(r['i0'],r['grp'],r['idno']))
json.dump(rows,open(SD+'shared-rows.json','w'))
print(len(rows),collections.Counter(r['grp'] for r in rows))
def title(idno): return TT.get(idno,'?').replace('<title>','').replace('</title>','')[:80]
srccache={}
def srctok(idno):
    if idno not in srccache: srccache[idno]=tei_tokens(idno)
    return srccache[idno]
H=['group','idno','work','our_chunk','our_col_first','our_col_last','our_span_words','matched_words','scripture_share','source_col_first','source_col_last','source_span_words','begins']
with open(F+'CENSUS-SHARED.tsv','w') as o, open(F+'CENSUS-SHARED-OTHERS.tsv','w') as oo:
    o.write('\t'.join(H)+'\n')
    agg=collections.defaultdict(lambda:[0,0,0,0,None])
    for r in rows:
        grp=r['grp']
        B=srctok(r['idno']) if grp not in('9-other','8-Werner') else None
        ch=cm[r['i0']]; ch2=cm[min(r['i1']-1,N-1)]
        chs=ch if ch==ch2 else ch+'-'+ch2
        c1=A[r['i0']][2]; c2=A[min(r['i1']-1,N-1)][2]
        beg=' '.join(a[1] for a in A[r['i0']:r['i0']+10])
        if grp in('9-other','8-Werner'):
            a=agg[r['idno']]; a[0]+=r['matched']; a[1]+=1; a[2]=max(a[2],r['matched'])
            if r['matched']>=a[3]: a[3]=r['matched']; a[4]=(chs,c1,c2,beg,r['bcol'])
            continue
        if r['matched']<8: continue
        s1=B[r['j0']][2] if r['j0']<len(B) else ''; s2=B[min(r['j1']-1,len(B)-1)][2]
        o.write('\t'.join(map(str,[grp,r['idno'],title(r['idno']),chs,c1,c2,r['i1']-r['i0'],r['matched'],f"{r['sc']:.2f}",s1,s2,r['j1']-r['j0'],beg]))+'\n')
    oo.write('idno\twork\tgroup\tstretches\twords_shared\tlongest_stretch\tlongest_at_chunk\tour_col\tsource_col\tbegins\n')
    for idno,a in sorted(agg.items(),key=lambda x:-x[1][0]):
        if a[0]<40: continue
        oo.write('\t'.join(map(str,[idno,title(idno),group(idno) if idno!='10602' else 'Werner',a[1],a[0],a[3],a[4][0],a[4][1]+'-'+a[4][2],a[4][4],a[4][3]]))+'\n')
