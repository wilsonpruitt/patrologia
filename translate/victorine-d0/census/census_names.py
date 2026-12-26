import re,collections,difflib,sys,glob,os
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/census')
from lib import *
from qlib import tokens
T=[t for t in tokens() if t['k']=='w']
STOP=set('''Deus Dominus Domini Domino Dominum Scriptura Scripturae Sacra Sancti Sanctus Spiritus Spiritum Filius Filii Filium Pater Patris Patrem Christus Christi Christo Christum Verbum Verbi Quod Quae Quia Qui Quam Quo Quibus Ut Sed Et In Ad Ex De Cum Per Post Hic Haec Hoc Ab Si Non Nec Cap Capitulum Liber Item Unde Igitur Itaque Deinde Postea Tunc Tamen Autem Sicut Sic Ibi Ubi Cui Cujus Quorum Quos Quem Quas Sunt Est Primus Secundus Tertius Primum Secundum Tertium Primo Secundo Tertio Quartus Quintus Sextus Septimus Octavus Nonus Decimus Pars Prima Anno Annis Annos Quoniam Nam Enim Quidam Aliqui Omnes Omnis Hoc Illa Ille Illud Is Ea Id Cujus Hujus Eorum Ejus Eo Sub Super Inter Contra Apud Prae Pro Ob Ante Circa Usque Jam Eodem Eadem Idem Ipse Ipsa Nunc Tum Cumque Quoque Vero Etiam Ergo Ita Quemadmodum Quomodo Quare Quantum Quando Quidem Quasi Praeterea Insuper Denique Postquam Dum Donec Priusquam Antequam Videlicet Scilicet Imprimis'''.split())
cnt=collections.Counter(); cols=collections.defaultdict(list); prevend=True
for t in T:
    w=t['w']; core=re.sub(r'^[^\w]+|[^\w]+$','',w)
    if core and core[0].isupper() and not prevend and core not in STOP and len(core)>2 and not re.fullmatch(r'[IVXLC]+',core):
        cnt[core]+=1; cols[core].append(t['col'])
    prevend=bool(re.search(r'[.?!:]["\')\]*]*$',w))
fo=collections.defaultdict(list)
for n in cnt: fo[fold(n)].append(n)
forms=sorted(cnt,key=lambda n:-cnt[n])
usual={}
cl=[]
for n in forms:
    f=fold(n); best=None
    for u in cl:
        if abs(len(u)-len(f))<=2 and difflib.SequenceMatcher(None,u,f).ratio()>=0.88 and len(f)>=6 and cnt[fo[u][0]]>=3 and cnt[n]<=2 and u!=f:
            best=u;break
    if f in cl or best is None: 
        if f not in cl: cl.append(f)
        usual[n]=fo[f][0] if False else None
    else: usual[n]=best
rep={}
for n in forms:
    f=fold(n)
    if usual[n] is None: rep[n]=n
    else: rep[n]=max(fo[usual[n]],key=lambda x:cnt[x]) if usual[n] in fo else usual[n]
PRINT={'Comethes':'print: a54 first letter blotted, g79 reads Gometes (no h); ours kept','Mercurius':'print: g79 Mercurius (TEI had Mercutius, patched)','Maius':'print: Ma-/ius at line end (TEI Marius, patched)','Monothelitarum':'print: g79 Monothelitarum (TEI Monotheiitarum, patched)'}
with open(F+'../NAMES.tsv','w') as o:
    o.write('form_in_our_file\tcount\tcolumns(first 8)\tcluster_usual_form\tflag\tprint_note\n')
    for n in sorted(cnt,key=lambda n:(fold(rep[n]),-cnt[n])):
        fl=''
        if rep[n]!=n: fl='VARIANT? of %s (%d) -- hapax/rare spelling beside the usual form'%(rep[n],cnt[rep[n]]) if cnt[n]<=2 else 'variant of %s'%rep[n]
        o.write('\t'.join([n,str(cnt[n]),' '.join(sorted(set(c for c in cols[n] if c))[:8]),rep[n],fl,PRINT.get(n,'')])+'\n')
print(len(cnt),'name-like forms',sum(1 for n in cnt if rep[n]!=n),'flagged as variants')
