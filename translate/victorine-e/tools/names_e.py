# NAMES.tsv + NAMES-GLOSSES.tsv for 11103 from the patched TEI (notes dropped). Names = capitalised forms not at a sentence start (plus forms that are capitalised elsewhere).
import re,json,html,collections,sys,unicodedata
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-e')
from lib import *
t=open(SD+'patched.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
b=re.sub(r'<note\b[^>]*>.*?</note>',' ',b,flags=re.S)
toks=[]; col='0899'
for part in re.split(r'(<pb n="[^"]*"/>|</p>|</head>|<head[^>]*>|<p>)',b):
    m=re.fullmatch(r'<pb n="([^"]*)"/>',part)
    if m: col=m.group(1); continue
    if re.fullmatch(r'</p>|</head>|<head[^>]*>|<p>',part): toks.append(('¶',col)); continue
    for w in html.unescape(re.sub(r'<[^>]+>',' ',part)).split(): toks.append((w,col))
json.dump(toks,open(SD+'toks.json','w'))
core=lambda w:re.sub(r'^[^\w]+|[^\w]+$','',w)
STOP=set('Deus Dominus Domini Domino Dominum Christus Christi Christo Christum Spiritus Spiritu Spiritum Spiritui Ecclesia Ecclesiae Ecclesiam Ecclesiarum Scriptura Scripturae Scripturam Scripturarum Sermo SERMO Dei Deo Deum Jesus Jesu Jesum Ps Psal Mat Matth Joan Luc Marc Cor Rom Isa Ier Jer Gen Exod Deut Eccle Eccli Sap Prov Ezech Dan Apoc Act Hebr Gal Eph Philip Coloss Thess Tim Petr Jac Jud Reg Par Num Lev Cant Job Tob Esth Judith Mach Zach Mal Osee Amos Abd Jon Mich Nah Hab Soph Agg Lam Bar Esd Neh IBID Ibid Verbum Verbi Verbo Patri Patris Pater Filius Filii Filio Filium Sancti Sanctus Sancto Sanctum Sanctorum Sanctae Beati Beatus Beata Beatae Beatam Virgo Virginis Virginem Virgini Maria Mariae Mariam Moyses Moysi Moysen Quod Quia Sed Et Ut Si Nam Quae Qui Cum Quando Hoc Haec Hic Illud Ille Illa Sic Ita Item Nec Non Omnes Omnis Omne Quid Quis Quomodo Ubi Unde Ecce Ergo Igitur Itaque Tunc Nunc Etiam Enim Autem Tamen Vel Aut Sive Per Pro In Ad De Ex Sub Super Ab Ante Post Propter Secundum Contra Inter Apostolus Apostoli Apostolo Apostolum Dominica Dominicae Domina Domine Quare Cur Quoniam Quo Quem Quam Quibus Quorum Quarum Quoque Tertia Tertio Primo Secundo Quarto Quinto Sexto Septimo Octavo Nono Decimo Tertius Primus Secundus Quartus Quintus Sextus Septimus Octavus Nonus Decimus Alii Alius Aliud Alia Unus Una Unum Duo Tres Quatuor Quinque Sex Septem Octo Novem Decem Mille Centum Amen'.split())
cap=collections.Counter(); first=collections.Counter(); where=collections.defaultdict(list)
prev='¶'
for i,(w,c) in enumerate(toks):
    if w=='¶': prev='¶'; continue
    cw=core(w)
    if cw and cw[0].isupper() and not re.fullmatch(r'[IVXLCDM]+',cw) and len(cw)>1:
        sentstart = prev=='¶' or re.search(r'[.?!:]["»\)\]]*$',prev) is not None or prev.endswith('«')
        if sentstart: first[cw]+=1
        else: cap[cw]+=1
        where[cw].append((c,i,sentstart))
    prev=w
# keep forms that occur mid-sentence at least once, or sentence-initial forms whose fold equals a mid-sentence form
midk={fold(f) for f in cap}
forms=collections.Counter()
for f,n in list(cap.items())+[(f,n) for f,n in first.items()]:
    if f in STOP: continue
    if f in cap or fold(f) in midk: forms[f]=cap[f]+first[f]
END=['orum','arum','ibus','ium','um','am','em','es','as','os','us','is','ae','i','o','a','e','u']
def stem(k):
    for e in END:
        if k.endswith(e) and len(k)-len(e)>=4: return k[:-len(e)]
    return k
G=collections.defaultdict(list)
for f,n in forms.items(): G[stem(fold(f))].append(f)
# gather per group
rows=[]
cm=chunk_map(tei_tokens(SD+'patched.xml')) if False else None
for st,fs in G.items():
    fs.sort(key=lambda f:-forms[f]); tot=sum(forms[f] for f in fs)
    cols=sorted({c[:4] for f in fs for (c,i,s) in where[f]})
    rows.append((fs[0],tot,fs,cols))
rows.sort(key=lambda r:fold(r[0]))
with open(F+'NAMES.tsv','w') as o:
    o.write('headword (commonest form)\tcount\tforms as printed in our file (form:count)\tn_columns\tcolumns (first 12)\tnote\n')
    for hw,tot,fs,cols in rows:
        note='single occurrence' if tot==1 else ''
        o.write(f"{hw}\t{tot}\t{'; '.join(f'{f}:{forms[f]}' for f in fs)}\t{len(cols)}\t{' '.join(cols[:12])}\t{note}\n")
print(len(rows),'name groups;',sum(r[1] for r in rows),'occurrences')
# glosses: interpretatur etc.
GL=re.compile(r'interpretat|\binterpretari|etymolog|nomen (?:ejus|ipsius|hoc)|nominis|sonat|vocabulum|dicitur\b')
seen=set(); out=[]
ws=[w for w,c in toks]
for i,(w,c) in enumerate(toks):
    if w=='¶': continue
    lw=w.lower()
    if re.match(r'interpretat',lw) or lw.startswith('interpretari'):
        a=' '.join(x for x in ws[max(0,i-10):i] if x!='¶'); bb=' '.join(x for x in ws[i+1:i+14] if x!='¶')
        out.append((c,'interpretatur',a+' ['+w+'] '+bb))
    elif lw.startswith('etymolog') or (re.match(r'nominis?$',core(lw)) and i>0):
        a=' '.join(x for x in ws[max(0,i-10):i] if x!='¶'); bb=' '.join(x for x in ws[i+1:i+14] if x!='¶')
        out.append((c,'nomen/etymologia',a+' ['+w+'] '+bb))
    elif core(w)=='est' and i>1 and ws[i-1]=='id' and i>2:
        # "Name, id est ..." : previous token (before id) is a capitalised name
        p=ws[i-2]; cp=core(p)
        if cp and cp[0].isupper() and cp not in STOP and not re.fullmatch(r'[IVXLCDM]+',cp) and not p.endswith('.'):
            a=' '.join(x for x in ws[max(0,i-6):i-1] if x!='¶'); bb=' '.join(x for x in ws[i+1:i+10] if x!='¶')
            out.append((c,'Name, id est',a+' ['+p+', id est] '+bb))
# reference table from the Book of Selections names table
ref={}
for l in open('/Users/wilsonpruitt/patrologia/src/english/90021/cruces.md',encoding='utf-8'):
    if l.startswith('| ') and '*' in l and l.count('|')>=5:
        cells=[x.strip() for x in l.strip().strip('|').split('|')]
        for nm in re.findall(r'\*([^*]+)\*',cells[0]):
            ref[fold(nm)]=re.sub(r'[*`]','',cells[2])
json.dump(ref,open(SD+'refnames.json','w'),ensure_ascii=False)
def lastname(txt):
    pre=txt.split('[')[0].split()
    for w in reversed(pre[-4:]):
        cw=core(w)
        if cw and cw[0].isupper() and cw not in STOP: return cw
    return ''
RS={x:v for x,v in ref.items()}
def refmeaning(name):
    k=fold(name)
    if k in RS: return RS[k]
    for x in RS:
        if stem(x)==stem(k) and len(stem(k))>=4: return RS[x]
    return ''
with open(F+'NAMES-GLOSSES.tsv','w') as o:
    o.write('column\tkind\this Latin (verbatim, 10 words before, 14 after)\tname\tmeaning in the table of 90021 (cruces.md, Latin italics)\tverdict (auto: same / other / not in table; to be read)\n')
    n=0
    for c,k,txt in out:
        if k=='nomen/etymologia' or 'interpretatio ' in txt.split('[')[1][:16] or txt.split(']')[0].split('[')[-1].lower().startswith('interpretatio') and not txt.split(']')[0].split('[')[-1].lower().startswith('interpretatur'): continue
        nm=lastname(txt); mean=refmeaning(nm) if nm else ''
        verdict='not in table'
        if mean:
            post=fold(' '.join(re.findall(r'[A-Za-z]+',txt[:]))) if False else fold(' '.join(re.findall(r'[A-Za-z]+',txt.split('[')[0][-50:]+' '+txt.split(']',1)[-1][:90])))
            mw=[fold(x) for x in re.findall(r'[A-Za-z]{4,}',mean.replace('hinted',''))]
            verdict='same' if any(x[:4] in post for x in mw if len(x)>=4 and x not in ('deus','dei','domi','pate','vel','sive','tion')) else 'other'
        o.write(f"{c}\t{k}\t{txt}\t{nm}\t{mean}\t{verdict}\n"); n+=1
print(n,'gloss places')
