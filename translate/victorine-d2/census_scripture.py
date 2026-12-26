# CENSUS-SCRIPTURE.tsv: every <note> (605) and every unmarked italic/roman Scripture-like quotation, collated against the Clementine.
# Reads the FINAL chunks (src/latin/90021); changes nothing. Output keyed by chunk and column.
import re,collections,difflib,sys
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d2')
from qlib import *
BK={'matth':'Mt','mt':'Mt','joan':'Jo','jo':'Jo','psal':'Ps','psalm':'Ps','ps':'Ps','cor':'Cor','rom':'Rom','gen':'Gn','genes':'Gn','exod':'Ex','exodi':'Ex','tim':'Tim','hebr':'Hbr','heb':'Hbr','isa':'Is','isai':'Is','luc':'Lc','ezech':'Ez','exech':'Ez','ephes':'Eph','sap':'Sap','philip':'Phlp','philipp':'Phlp','eccli':'Sir','galat':'Gal','gal':'Gal','job':'Job','jacob':'Jac','jac':'Jac','act':'Act','apoc':'Apc','joan.':'Jo','coloss':'Col','colos':'Col','num':'Nm','marc':'Mc','deut':'Dt','jer':'Jr','jerem':'Jr','prov':'Pr','petr':'Ptr','reg':'Rg','malac':'Mal','mal':'Mal','thes':'Thes','dan':'Dn','levit':'Lv','lev':'Lv','joel':'Joel','nahum':'Nah','amos':'Am','eccle':'Ecl','esther':'Est','zach':'Zach','tob':'Tob','ruth':'Rt','tit':'Tit','josue':'Jos','jon':'Jon','par':'Par','mach':'Mcc','judic':'Jdc','cant':'Ct','osee':'Os','abd':'Abd','sophon':'Soph','habac':'Hab'}
NUMBERED={'Cor','Tim','Ptr','Rg','Thes','Par','Jo','Mcc'}
RV={'I':1,'II':2,'III':3,'IV':4}
def rom(s):
    v={'I':1,'V':5,'X':10,'L':50,'C':100}; t=0; s=s.upper()
    for i,c in enumerate(s):
        n=v[c]; t+= -n if i+1<len(s) and v[s[i+1]]>n else n
    return t
# Clementine
V=collections.defaultdict(lambda: collections.defaultdict(list))   # book->chap->[(verse,folded words)]
allv=[]; G3=collections.defaultdict(set)
for l in open(ROOT+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    ref,txt=l.rstrip('\n').split('\t',1)
    m=re.match(r'(\S+) (\d+):(\d+)',ref); b,c,v=m.group(1),int(m.group(2)),int(m.group(3))
    w=[fold(x) for x in txt.split() if fold(x)]
    V[b][c].append((v,w)); allv.append((b,c,v,w))
    for i in range(len(w)-2): G3[tuple(w[i:i+3])].add((b,c,v))
def best_in(q,verses):
    """longest common run of folded words of q inside the concatenated verses; returns (run, qstart, verse-of-run, coverage)"""
    flat=[];vs=[]
    for v,w in verses:
        for x in w: flat.append(x); vs.append(v)
    sm=difflib.SequenceMatcher(None,q,flat,autojunk=False)
    m=sm.find_longest_match(0,len(q),0,len(flat))
    blocks=[b for b in sm.get_matching_blocks() if b.size>=3]
    cov=sum(b.size for b in blocks)
    vset=sorted({vs[b.b+k] for b in blocks for k in range(b.size)})
    return m.size,cov,vset
def verse_str(vset):
    if not vset: return ''
    r=[];a=b=vset[0]
    for x in vset[1:]:
        if x==b+1: b=x
        else: r.append((a,b)); a=b=x
    r.append((a,b)); return ','.join(str(a) if a==b else f'{a}-{b}' for a,b in r)
def parse_loc(note):
    """-> list of (code,chapter,verse-or-None) per ';' part; or 'ibid' / 'cap' markers"""
    inner=note.strip().strip('()').strip().rstrip('.')
    parts=[p.strip() for p in inner.split(';') if p.strip()]
    res=[]
    for p in parts:
        low=p.lower()
        if low.startswith('ibid') or low=='ib':
            mm=re.search(r'\b([IVXLC]+)\b',p[4:]); res.append(('IBID',rom(mm[1]) if mm else None,None)); continue
        if low.startswith('cap'):
            mm=re.search(r'\b([IVXLC]+|\d+)\b',p[3:])
            res.append(('CAP',(rom(mm[1]) if mm and mm[1].isalpha() else int(mm[1])) if mm else None,None)); continue
        mm=re.match(r'((?:I{1,3}|IV)\s+)?([A-Za-z]+)\.?\s*(.*)',p)
        if not mm: res.append((None,None,None)); continue
        pre=RV.get((mm[1] or '').strip()); nm=mm[2].lower(); rest=mm[3]
        code=BK.get(nm)
        if code in NUMBERED:
            if code=='Jo' and pre is None: pass
            elif pre: code=f'{pre}{code}'
        elif code=='Jo' and pre: code=f'{pre}Jo'
        if code=='Ptr' and pre: code=f'{pre}Ptr'
        mc=re.match(r'([IVXLC]+|\d+)\b[,.\s]*(\d+)?',rest)
        ch=None; ve=None
        if mc:
            ch=rom(mc[1]) if mc[1].isalpha() else int(mc[1]); ve=int(mc[2]) if mc[2] else None
        res.append((code,ch,ve))
    return res
def fnorm(ws): return [fold(w) for w in ws if fold(w)]
T=tokens()
# quote spans
rows=[]; prev=None; used_italic=set()
i=0
def italic_span(idx):
    """words of the italic run containing/ending just before token idx (a note at idx)"""
    j=idx-1
    while j>=0 and T[j]['k']=='n': j-=1
    if j<0: return []
    k=j
    if not T[j]['it']:
        # note may sit right after an italic run closed before it
        return []
    while k>=0 and T[k]['k'] in('w','n') and T[k]['it'] and T[k]['para']==T[j]['para']: k-=1
    return list(range(k+1,j+1))
for idx,t in enumerate(T):
    if t['k']!='n': continue
    note=t['w']
    span=italic_span(idx)
    kind='italic'
    if not span:
        # roman quotation: the sentence tail before the note, up to 18 words
        kind='roman'; j=idx-1; span=[]
        while j>=0 and len(span)<18 and T[j]['para']==t['para'] and T[j]['k']!='h':
            if T[j]['k']=='w':
                span.insert(0,j)
                if re.search(r'[.;:?!]$',T[j]['w']) and len(span)>1: span.pop(0); break
            j-=1
    for j in span: used_italic.add(j)
    qw=[T[j]['w'] for j in span if T[j]['k']=='w'][-40:]
    q=fnorm(qw)
    locs=parse_loc(note)
    if locs and locs[0][0]=='IBID' and prev: locs=[(c,(ch if ch else prev[1]),v) for (c0,ch,v) in locs for (c,_,_) in [prev]] if False else [(prev[0],(locs[0][1] or prev[1]),locs[0][2])]
    if locs and locs[0][0]=='CAP' and prev: locs=[(prev[0],locs[0][1],None)]
    first=locs[0] if locs else (None,None,None)
    if first[0] and first[0] not in ('IBID','CAP'): prev=first
    status='';found='';cov=0;run=0;verses='';wrong=''
    if len(q)<3: status='no-quote' if q else 'no-quote-words'
    elif not locs or not first[0] or first[1] is None:
        status='unparsed-locator'
        # find anywhere
    if not status or status.startswith('unparsed'):
        best=None
        alt={'Ecl':'Sir','Sir':'Ecl'}
        for (code,ch,ve) in locs:
            for cd in [code]+([alt[code]] if code in alt else []):
                if cd and ch and cd in V and ch in V[cd]:
                    r,c,vs=best_in(q,V[cd][ch])
                    if cd!=code: r=r  # alternate book name
                    if best is None or r>best[0]: best=(r,c,vs,cd,ch)
        need=min(len(q),4)
        loose=None
        if best and best[0]<need and len(q)>=3:
            # paraphrase test: share of the quote's words found in ONE verse of the stated chapter
            for (code,ch,ve) in locs:
                for cd in [code]+([alt[code]] if code in alt else []):
                    if cd and ch and cd in V and ch in V[cd]:
                        for v,w in V[cd][ch]:
                            sh=sum(1 for x in q if x in set(w))/len(q)
                            if len(q)>=3 and sh>=0.75 and (loose is None or sh>loose[0]): loose=(sh,cd,ch,v)
        if best and best[0]>=need:
            status=f'ok'; run,cov,verses=best[0],best[1],verse_str(best[2]); found=f'{best[3]} {best[4]}:{verses}'
        elif loose:
            status='ok-loose(paraphrase)'; found=f'{loose[1]} {loose[2]}:{loose[3]}'; run=best[0] if best else 0; verses=str(loose[3])
        else:
            # locate by 3-gram votes through the whole Vulgate
            votes=collections.Counter()
            for a in range(len(q)-2):
                for key in G3.get(tuple(q[a:a+3]),()): votes[key[:2]]+=1
            cands=[]
            for (b2,c2),n in votes.most_common(6):
                r2,cv2,vs2=best_in(q,V[b2][c2]); cands.append((r2,cv2,b2,c2,vs2))
            cands.sort(reverse=True)
            stated=(f'{first[0]} {first[1]}' if first[0] and first[1] else note)
            if cands and cands[0][0]>=min(len(q),5) and cands[0][0]>=4:
                r2,cv2,b2,c2,vs2=cands[0]; run,cov=r2,cv2; verses=verse_str(vs2); found=f'{b2} {c2}:{verses}'
                if best and best[0]>=3: pass
                status='WRONG-LOCATOR' if first[0] and first[1] else ('unplaced-but-found' )
                wrong=f'stated {note}; chapter run {best[0] if best else 0}/{len(q)}'
            else:
                status='unplaced'; run=best[0] if best else 0
                found=('best: '+f'{cands[0][2]} {cands[0][3]}:{verse_str(cands[0][4])} run {cands[0][0]}') if cands else ''
    rows.append(dict(col=t['col'],ch=t['ch'],note=note,kind=kind,status=status,quote=' '.join(qw[:14])+(' ...' if len(qw)>14 else ''),qn=len(q),run=run,cov=cov,found=found,wrong=wrong,locfirst=f'{first[0]} {first[1]}',qfull=q,stated=first))
    t['rowi']=len(rows)-1

# --- triage of the unplaced rows by bag-of-words (paraphrase / word order) over the whole Vulgate
STOP=set(fold(x) for x in 'et in ut qui quae quod est sunt non ad de cum a ab ex ea eo is id sed autem enim si quia nec sicut quoniam aut vel per'.split())
INV=collections.defaultdict(list)
for n,(b,c,v,w) in enumerate(allv):
    for x in set(w):
        if x not in STOP: INV[x].append(n)
def bag_best(q):
    cont=[x for x in q if x not in STOP]
    if len(cont)<2: return None
    best=None
    win=min(len(q),12)
    for a in range(0,max(1,len(q)-win+1)):
        ws=[x for x in q[a:a+win] if x not in STOP]
        if len(ws)<2: continue
        cnt=collections.Counter()
        for x in set(ws):
            for n in INV.get(x,()): cnt[n]+=1
        for n,k in cnt.most_common(3):
            frac=k/len(set(ws))
            if best is None or (frac,k)>(best[0],best[1]): best=(frac,k,n,len(set(ws)))
    if best:
        b,c,v,w=allv[best[2]]; return (best[0],best[1],best[3],f'{b} {c}:{v}',b,c)
    return None
for r in rows:
    r['triage']=''
    if r['status'] in ('unplaced','unplaced-but-found','no-quote','no-quote-words'):
        bb=bag_best(r['qfull'])
        if bb and bb[0]>=0.7 and bb[2]>=3:
            same=(r['stated'][0]==bb[4] and r['stated'][1]==bb[5]) or (r['stated'][0] in ('Ecl','Sir') and bb[4] in ('Ecl','Sir') and r['stated'][1]==bb[5])
            r['triage']=f"paraphrase/reorder: {bb[3]} ({bb[1]}/{bb[2]} words)"+('' if same else ' -- stated chapter differs')
            r['status']='paraphrase-found' if same else 'WRONG-LOCATOR(paraphrase)'
            r['found']=bb[3]
        elif r['kind']=='roman' or r['qn']>=15:
            r['triage']='reference or allusion, no verbatim Scripture to collate (check by hand)'
        else:
            r['triage']='short or no match (check by hand)'
# unmarked quotations: italic spans without a note and roman text, collated by 3-gram votes against the whole Vulgate
def spans_noteless():
    cur=[];out=[]
    for idx,t in enumerate(T):
        if t['k']=='w' and t['it'] and idx not in used_italic and t['para']:
            if cur and T[cur[-1]]['para']!=t['para']: out.append(cur);cur=[]
            cur.append(idx)
        else:
            if cur: out.append(cur);cur=[]
    if cur: out.append(cur)
    return out
un=[]
for sp in spans_noteless():
    # a note may directly follow; those are used; here only noteless
    qw=[T[j]['w'] for j in sp]; q=fnorm(qw)
    if len(q)<5: continue
    votes=collections.Counter()
    for a in range(len(q)-2):
        for key in G3.get(tuple(q[a:a+3]),()): votes[key[:2]]+=1
    best=None
    for (b2,c2),n in votes.most_common(5):
        r2,cv2,vs2=best_in(q,V[b2][c2])
        if best is None or r2>best[0]: best=(r2,cv2,b2,c2,vs2)
    if best and best[0]>=5:
        un.append(dict(col=T[sp[0]]['col'],ch=T[sp[0]]['ch'],note='',kind='italic-unmarked',status='unmarked-scripture',quote=' '.join(qw[:14])+(' ...' if len(qw)>14 else ''),qn=len(q),run=best[0],cov=best[1],found=f'{best[2]} {best[3]}:{verse_str(best[4])}',wrong='',locfirst=''))
# roman text (not italic, not already a note quote): 8-word windows
Wd=[(j,T[j]) for j in range(len(T)) if T[j]['k']=='w' and not T[j]['it']]
# build per-paragraph roman streams
byp=collections.defaultdict(list)
for j,t in Wd: byp[t['para']].append(j)
G5=collections.defaultdict(set)
for b,c,v,w in allv:
    for i in range(len(w)-6): G5[tuple(w[i:i+7])].add((b,c,v))
seen=set()
for p,js in byp.items():
    f=[fold(T[j]['w']) for j in js]
    a=0
    while a<len(js)-6:
        key=tuple(f[a:a+7]); hit=G5.get(key)
        if hit:
            e=a+7
            b0,c0,v0=sorted(hit)[0]
            wv=[w for (bb,cc,vv,w) in allv if (bb,cc,vv)==(b0,c0,v0)][0]
            # extend while following words continue in the same verse
            qa=[x for x in f[a:a+30]]
            sm=difflib.SequenceMatcher(None,qa,wv,autojunk=False); m=sm.find_longest_match(0,len(qa),0,len(wv))
            e=a+max(m.size,7)
            # skip if a note already attached to a quote overlapping these words
            if not any(T[j].get('rowi') is not None for j in range(js[a],min(js[min(e,len(js)-1)]+3,len(T)))):
                un.append(dict(col=T[js[a]]['col'],ch=T[js[a]]['ch'],note='',kind='roman-unmarked',status='unmarked-scripture',quote=' '.join(T[j]['w'] for j in js[a:a+14]),qn=e-a,run=max(m.size,7),cov=max(m.size,7),found=f'{sorted(hit)[0][0]} {sorted(hit)[0][1]}:{sorted(hit)[0][2]}'+(f' (+{len(hit)-1} more)' if len(hit)>1 else ''),wrong='',locfirst=''))
            a=e
        else: a+=1
import json
HK=json.load(open(F+'hand_scripture_keys.json'))
for r in rows:
    k='|'.join([r['ch'],r['col'] or '',r['note'],' '.join(r['qfull'][-12:])])
    h=HK.get(k)
    r['hand']=(h[0]+': '+h[1]) if h else ''
    if h: r['final']={'OK-paraphrase':'OK (hand)','ALLUSION':'ALLUSION (hand)','WRONG-LOCATOR':'WRONG-LOCATOR','CHECK':'CHECK','NOT-A-LOCATOR':'NOT-A-LOCATOR'}[h[0]]
    elif r['status'] in ('ok','ok-loose(paraphrase)','paraphrase-found'): r['final']='OK'
    elif r['status'].startswith('WRONG-LOCATOR'): r['final']='WRONG-LOCATOR'
    else: r['final']='UNRESOLVED'
for u in un: u['triage']='';u['hand']='';u['final']='UNMARKED-SCRIPTURE'
rows_all=rows+un
rows_all.sort(key=lambda r:(r['ch'],r['col'] or ''))
H=['chunk','col','kind','note','status','quote_first14','quote_words','longest_run','matched_words','found_in_Clementine','locator_remark','triage','hand_verdict','FINAL']
with open(F+'CENSUS-SCRIPTURE.tsv','w') as o:
    o.write('\t'.join(H)+'\n')
    for r in rows_all: o.write('\t'.join(str(x).replace('\t',' ') for x in (r['ch'],r['col'],r['kind'],r['note'],r['status'],r['quote'],r['qn'],r['run'],r['cov'],r['found'],r['wrong'],r['triage'],r['hand'],r['final']))+'\n')
with open(F+'CENSUS-SCRIPTURE-WRONG.tsv','w') as o:
    o.write('chunk\tcol\tnote_as_printed\tquote_first14\tquote_words\tfound_in_Clementine\trun\tremark\n')
    for r in rows_all:
        if r['final']=='WRONG-LOCATOR': o.write('\t'.join(str(x).replace('\t',' ') for x in (r['ch'],r['col'],r['note'],r['quote'],r['qn'],r['found'] or r.get('hand',''),r['run'],r['wrong'] or ('hand: '+r.get('hand',''))))+'\n')
c=collections.Counter((r['kind'],r['final']) for r in rows_all)
for k,v in sorted(c.items()): print(k,v)
print('notes',len(rows))
