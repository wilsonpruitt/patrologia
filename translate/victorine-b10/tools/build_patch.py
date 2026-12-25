"""Build data/tei-patches/11529.json from patches.py + title block + Book II speech paragraphs.
Sequential application (chunk-work.mjs applies in order; each find must match exactly once)."""
import json,re,sys,xml.dom.minidom
sys.path.insert(0,'.')
import patches as PP
ROOT='/Users/wilsonpruitt/patrologia/'
raw=open(ROOT+'sources/pl/tei/11529.xml',encoding='utf-8').read()
cur=raw; out=[]
WORK="11529 Richard, De Emmanuele (PL 196)"
def apply(find,repl,col,why):
    global cur
    n=cur.count(find)
    assert n==1,(col,find[:70],n)
    cur=cur.replace(find,repl); out.append(dict(work=WORK,col=col,find=find,replace=repl,why=why))
# 1 letter / Hebrew patches
for p in PP.P: apply(p['find'],p['replace'],p['col'],p['why'])
# 2 title block, plate p601: DE EMMANUELE / LIBRI DUO. / rule / PROLOGUS. ; the 0601 page anchor stands at the top of the sheet
apply('<div1>\n        <head>PROLOGUS.</head>\n<p>In quemdam',
 '<div1>\n        <head>DE EMMANUELE</head>\n<head type="book-title">LIBRI DUO.</head>\n<p><pb n="0601"/></p>\n</div1>\n\n<div1>\n        <head>PROLOGUS.</head>\n<p>In quemdam',
 '0601','PLATE s262 p601 (u0196, g104, cur agree): full-width title DE EMMANUELE / LIBRI DUO., a rule, then PROLOGUS. The TEI has only the head PROLOGUS. Main title a plain head in a section of its own, LIBRI DUO. a lesser title line (type=book-title), as in 11544. The sheet-top anchor 0601 is moved to the head of the page (see next patch); no word added or lost except the two title lines.')
apply('        <head>OBJECTIONES MAGISTRI ANDREAE <hi>Secundum quod Judaei solent nobis opponere de nostro Emmanuele.</hi> </head>\n\n<pb n="0601"/>\n<p>',
      '        <head>OBJECTIONES MAGISTRI ANDREAE <hi>Secundum quod Judaei solent nobis opponere de nostro Emmanuele.</hi> </head>\n\n<p>',
      '0601','PLATE p601: the 0601 anchor stands at the top of the sheet (above the title, whose first line is at the head of 601A); it is now placed there (previous patch) instead of after the Prologue and the head OBJECTIONES. Anchor moved, not duplicated or lost.')
# 3 'Hugo.' mixed case is the same small caps as every label
SPW="PLATE s262 (%s): turn %d opens with the label %s printed small-capital in the line (checked on the plate); the TEI runs it on inside one long paragraph. Paragraph break before the label so that every turn is its own paragraph. No word added or lost."
def para_start(text,st):
    k=st
    while True:
        m=re.search(r'(?:\s+|<pb [^>]*/>)$',text[:k])
        if not m: break
        k=m.start()
    return re.search(r'<p(?:\s[^>]*)?>$',text[:k]) is not None
col='0601A'; n=0
labs=[]
for m in re.finditer(r'<pb n="([^"]+)"/>|\b(RICH|HUGO|Hugo)\.',cur):
    if m.group(1): col=m.group(1); continue
    labs.append((m.start(),m.end(),col,m.group(2)))
# process from the end backwards over ORIGINAL positions of cur; but each apply changes cur, so recompute per step in file order using search by index
count=0; skipped=0
turn=0
idx=0
while True:
    # find the next label not yet handled: iterate positions after last handled
    ms=[m for m in re.finditer(r'<pb n="([^"]+)"/>|\b(RICH|HUGO|Hugo)\.',cur)]
    # walk
    col='0601A'; cand=None; k=0
    turn=0
    for m in ms:
        if m.group(1): col=m.group(1); continue
        turn+=1
        if turn<=idx: continue
        cand=(m,col,turn); break
    if cand is None: break
    m,col,turn=cand; idx=turn
    if para_start(cur,m.start()):
        skipped+=1
        if m.group(2)=='Hugo':
            pass
        continue
    # span: from 3 tokens before label to label end; extend left until unique
    toks=list(re.finditer(r'\S+',cur[:m.start()]))
    lab=m.group(2)
    for back in range(3,40):
        st=toks[-back].start()
        find=cur[st:m.end()]
        if cur.count(find)==1: break
    pre=cur[st:m.start()].rstrip()
    label='HUGO.' if lab in('HUGO','Hugo') else 'RICH.'
    apply(find,pre+'</p>\n<p>'+label,col,SPW%(col,turn,label))
    count+=1
# well-formedness
body=cur[cur.index('<TEI'):]
xml.dom.minidom.parseString(body.encode('utf-8'))
json.dump(dict(note="Corrections to the Corpus Corporum TEI for 11529, applied by chunk-work.mjs BEFORE the transform, in order. 2026-12-25 Victorine tier B run 17 setup (translate/victorine-b8/SETUP.md): plate-vs-TEI letter fixes (s262 decides; the 1880 reprints only vote), Hebrew restored from the plate, the title block, and a paragraph break before each speaker label of Book II so every turn of the dialogue is its own paragraph. Faults that s262 itself prints are NOT patched (SETUP.md); neither are reprint-only variants.",patches=out),open(ROOT+'data/tei-patches/11529.json','w'),ensure_ascii=False,indent=1)
print(len(out),'patches;',count,'splits;',skipped,'labels already at paragraph start')
