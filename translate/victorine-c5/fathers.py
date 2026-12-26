# FATHERS.tsv: stretches shared with the Fathers (Augustine first): where each begins and ends in our text, and every place our Latin differs from the source. By chunk.
import re,json,collections,pickle,sys,difflib
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
from lib import *
SC='/private/tmp/claude-501/s/826141793762/scratchpad/c5q/'
A,cm=pickle.load(open(SC+'A_cm.pkl','rb')); rows=pickle.load(open(SC+'shared_rows.pkl','rb')); TT=json.load(open(SC+'titles.json'))
FA=re.compile(r'^(Augustinus|Gregorius I:|Isidorus Hispalensis|Ambrosius|Hieronymus|Beda|Eugyppius|Alcuinus|Hilarius|Gennadius|Leo I|Cassiodorus|Fulgentius|Julianus Toletanus|Hildefonsus|Cyprianus|Origenes|Joannes Chrysostomus|Prosper|Boethius|Paterius|Primasius|Rabanus|Auctor incertus \((Augustinus|Beda|Ambrosius|Hieronymus|Gregorius|Isidorus|Alcuinus))')
PRI=[('II.1',77,91),('II.6',104,110),('II.11',119,132),('II.16-18',158,172)]
def pri(ch):
    n=int(ch[:4])
    for nm,a,b in PRI:
        if a<=n<=b: return nm
    return ''
cache={}
H=['our_chunk','priority_part','our_col_first','our_col_last','our_stretch_words','matched_words','father','idno','work','source_col_first','source_col_last','lead_in_before_the_stretch (our 14 words)','begins (our first words)','ends (our last words)','after_the_stretch (our 8 words)','real_differences (ours -> theirs; context)','n_real','n_spelling_only']
out=[]
for r in rows:
    t=TT.get(r['idno'],'')
    if not FA.match(t): continue
    if r['matched']<(8 if True else 20): continue
    if r['matched']<(12 if pri(cm[r['i0']]) else 20): continue
    idno=r['idno']
    if idno not in cache: cache[idno]=tei_tokens(idno)
    B=cache[idno]
    ours=A[r['i0']:r['i1']]; theirs=B[r['j0']:r['j1']]
    sm=difflib.SequenceMatcher(None,[a[0] for a in ours],[b[0] for b in theirs],autojunk=False)
    real=[];sp=0
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        o=ours[i1:i2]; th=theirs[j1:j2]
        if o and th and len(o)==len(th) and all(strongfold(a[1])==strongfold(b[1]) for a,b in zip(o,th)): sp+=1; continue
        real.append(' '.join(a[1] for a in ours[max(i1-3,0):i1])+' [['+' '.join(a[1] for a in o)+' -> '+' '.join(b[1] for b in th)+']] '+' '.join(a[1] for a in ours[i2:i2+2]))
    ch=cm[r['i0']]; ch2=cm[min(r['i1']-1,len(cm)-1)]
    lead=' '.join(a[1] for a in A[max(r['i0']-14,0):r['i0']]); after=' '.join(a[1] for a in A[r['i1']:r['i1']+8])
    out.append([ch if ch==ch2 else ch+'-'+ch2,pri(ch),ours[0][2],ours[-1][2],len(ours),r['matched'],t.split(':')[0],idno,t.split(': ',1)[-1].replace('<title>','').replace('</title>','')[:60],theirs[0][2] if theirs else '',theirs[-1][2] if theirs else '',lead,' '.join(a[1] for a in ours[:8]),' '.join(a[1] for a in ours[-8:]),after,' | '.join(real)[:5000],len(real),sp])
out.sort(key=lambda x:(x[0],x[2]))
with open(F+'FATHERS.tsv','w') as o:
    o.write('\t'.join(H)+'\n')
    for x in out: o.write('\t'.join(str(c).replace('\t',' ') for c in x)+'\n')
c=collections.Counter(x[6] for x in out); print(len(out),c.most_common(8)); print(collections.Counter(x[1] for x in out))
