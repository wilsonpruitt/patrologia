# P: LIST-VS-HEADS.tsv: every table item against the chapter head it announces (patched.xml). Comparison on folded words.
import re,sys,html,csv
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5')
import lib
t=open(lib.SD+'patched.xml',encoding='utf-8').read(); body=t[t.index('<body'):]
def rom(s):
    v={'I':1,'V':5,'X':10,'L':50,'C':100}; r=0
    for i,c in enumerate(s): r+= -v[c] if i+1<len(s) and v[c]<v[s[i+1]] else v[c]
    return r
ROOTS=[('UNDECIM',11),('DUODECIM',12),('PRIM',1),('SECUND',2),('TERTI',3),('QUART',4),('QUINT',5),('SEXT',6),('SEPTIM',7),('OCTAV',8),('NON',9),('DECIM',10)]
def ordnum(e):
    ws=re.findall(r'[A-Z]+',e.replace('CAPITULA','').replace('PARTIS','').replace('PARS',''))
    vals=[]
    for w in ws:
        for r,v in ROOTS:
            if w.startswith(r): vals.append(v);break
    if len(vals)==2 and vals[1]==10: return vals[0]+10
    return vals[0] if vals else None
def clean(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
tok=re.compile(r'<pb n="([^"]*)"/>|<emph>(.*?)</emph>|<item>(.*?)</item>|<head>(.*?)</head>',re.S)
col=None; section=None; part=None; tabs=[]; heads=[]; mode=None
for m in tok.finditer(body):
    if m.group(1): col=m.group(1); continue
    if m.group(4) is not None:
        h=clean(m.group(4))
        if h.startswith('TABULA PROLOGI'): mode='tab'; part='PROL'; book='I'; continue
        if h.startswith('TABULA PRIORIS'): mode='tab'; part='?'; book='I'; continue
        if h.startswith('TABULA LIBRI SECUNDI'): mode='tab'; part='?'; book='II'; continue
        if h.startswith('LIBRI PRIORIS DE SACRAMENTIS PROLOGUS'): mode='txt'; part='PROL'; book='I'; continue
        if h.startswith('INCIPIT LIBER PRIMUS'): mode='txt'; book='I'; continue
        if h.startswith('INCIPIT LIBER SECUNDUS'): mode='txt'; book='II'; part=1; 
        if h.startswith('PARS ') and mode=='txt': part=ordnum(h.split('.')[0])
        if mode=='txt':
            mc=re.match(r'\[?CAP(?:UT|\.)?\s*(PRIMUM|[IVXLC]+)\.?\]?\s*(.*)',h)
            if mc:
                nu=mc.group(1); nu='I' if nu=='PRIMUM' else nu
                heads.append((book,part,rom(nu),nu,mc.group(2),col))
            elif re.match(r'CAP\. PRIMUM SEU PROLOGUS',h): heads.append((book,part,1,'I','PRIMUM SEU PROLOGUS',col))
        continue
    if m.group(2) is not None:
        e=clean(m.group(2))
        if e.startswith('CAPITULA') and mode=='tab':
            part=ordnum(e.split('PARTIS')[0]+e.split('PARTIS')[1] if 'PARTIS' in e else e)
        continue
    if m.group(3) is not None and mode=='tab':
        it=clean(m.group(3)); mc=re.match(r'CAP\.\s*([IVXLC]+)\.\s*(.*)',it)
        if mc: tabs.append((book,part,rom(mc.group(1)),mc.group(1),mc.group(2),col))
print(len(tabs),len(heads))
import collections
H=collections.defaultdict(list)
for h in heads: H[(h[0],h[1])].append(h)
T=collections.defaultdict(list)
for x in tabs: T[(x[0],x[1])].append(x)
rows=[];nm=0
fold=lib.fold
for key in sorted(set(H)|set(T),key=lambda k:(k[0],str(k[1]).zfill(3))):
    ts=T.get(key,[]); hs=H.get(key,[]); used=set()
    for ti,x in enumerate(ts):
        # head = same numeral in order (first unused with same numeral); fall back by position
        cand=[j for j,h in enumerate(hs) if j not in used and h[2]==x[2]]
        j=cand[0] if cand else None
        if j is None:
            rows.append([key[0],key[1],x[3],x[5],x[4],'','','','NO HEAD with this numeral']); nm+=1; continue
        used.add(j); h=hs[j]
        a=fold(x[4]); b=fold(h[4])
        if not b: rows.append([key[0],key[1],x[3],x[5],x[4],h[5],h[4],'','head printed as a bare numeral, no title (list has the title)']); nm+=1; continue
        if a==b: continue
        import difflib
        r=difflib.SequenceMatcher(None,a,b).ratio()
        kind='words differ' if r<0.97 else 'spelling/ending only'
        rows.append([key[0],key[1],x[3],x[5],x[4],h[5],h[4],f'{r:.2f}',kind]); nm+=1
    for j,h in enumerate(hs):
        if j not in used: rows.append([key[0],key[1],h[3],'','',h[5],h[4],'','head with no table item']); nm+=1
open(lib.F+'LIST-VS-HEADS.tsv','w',encoding='utf-8').write('book\tpart\tnumeral\tlist_col\tlist_item\thead_col\thead_text\tratio\tkind\n'+'\n'.join('\t'.join(map(str,r)) for r in rows)+'\n')
print(len(rows),'differences;',len(tabs),'list items,',len(heads),'chapter heads')
c=collections.Counter((h[0],h[1],h[2]) for h in heads)
print('duplicate chapter heads:',[(k,v) for k,v in c.items() if v>1])
# also textual duplicates of a head string
c2=collections.Counter(re.sub(r'\W','',h[4]) for h in heads if h[4])
print('same head text twice (different chapters):',sum(1 for k,v in c2.items() if v>1))
