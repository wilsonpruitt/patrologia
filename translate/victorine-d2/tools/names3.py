# D2: NAMES.tsv = NAMES-raw.tsv + chunks + print check (g135/g37 OCR of the name tokens) + corrupt-form flags with the usual form.
import sys,csv,json,re,collections
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2'); sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2/sweep')
from lib import *
import sweeplib
T=sweeplib.tei_tokens('90021')
TS=json.load(open(SD+'tokstat.json'))
raw=list(csv.reader(open(F+'NAMES-raw.tsv'),delimiter='\t')); hdr=raw[0]; rows=raw[1:]
core=lambda w:re.sub(r'^[\W_]+|[\W_]+$','',w)
form2head={}
for r in rows:
    for fc in r[3].split('; '):
        f=fc.rsplit(':',1)[0]; form2head[f]=r[1]
S=our_stream(); chunks=collections.defaultdict(collections.Counter)
for k,w,c,ch in S:
    f=core(w)
    if f in form2head: chunks[form2head[f]][ch]+=1
chk=collections.defaultdict(lambda:[0,0,collections.Counter()])  # head -> agree both, any differ, diffs
for i,t in enumerate(T):
    f=core(t['t'])
    if f not in form2head: continue
    st=TS.get(str(i)) or TS.get(i)
    if not st: continue
    h=form2head[f]; e=chk[h]
    a,b=st[0].split(':',1),st[1].split(':',1)
    if a[0]=='eq' and b[0]=='eq': e[0]+=1
    else:
        reads=[x[1] for x in (a,b) if x[0]=='rep']
        if reads and all(fold(x)!=fold(f) for x in reads) and (len(reads)==2 and fold(reads[0])==fold(reads[1])):
            e[1]+=1
            r0=reads[0]
            if re.fullmatch(r'[A-Za-z]+',r0) and abs(len(r0)-len(f))<=1 and not (r0.replace('z','ae')!=r0 and 'ae' in f) and r0[0].isupper(): e[2][f+' > '+r0]+=1
        else: e[0]+=0
# corrupt-form table: forms of Latin names that are not the usual spelling (hand list from reading the capitalised forms; each is checked against the print in the last column)
CORR={'Chritus':'Christus','Aegypus':'Aegyptus','Spritus':'Spiritus','Diabelus':'Diabolus','Jabe':'Jabes','Habe':'Habes? (verb: habe)','Abra':'Abram/Abraham','Barabbam':'Barabbam / Barrabbam (see forms)','Chanaam':'Chanaan','Zorababel':'Zorobabel','osue':'Josue','Jerico':'Jericho'}
out=[hdr[:4]+['spelling stems if more than one','columns','chunks','print check (g135+g37 OCR of the name tokens: agree / differ)','our form vs print where both copies read the same other form','corrupt or unusual form in our file (usual form)',hdr[6]]]
for r in rows:
    h=r[1]; e=chk[h]
    ch=', '.join(f'{c}:{n}' for c,n in sorted(chunks[h].items()))
    forms=[x.rsplit(':',1)[0] for x in r[3].split('; ')]
    cr='; '.join(f'{f} ({CORR[f]})' for f in forms if f in CORR)
    diffs='; '.join(f'{k} x{v}' for k,v in e[2].most_common(6))
    out.append(r[:4]+[r[4],r[5],ch,f'{e[0]} agree / {e[1]} differ',diffs,cr,r[6]])
with open(F+'NAMES.tsv','w') as o:
    for r in out: o.write('\t'.join(x.replace('\t',' ') for x in r)+'\n')
print(len(out)-1,'headwords; with a corrupt form:',sum(1 for r in out[1:] if r[9]),'; with print differences:',sum(1 for r in out[1:] if r[8]))
