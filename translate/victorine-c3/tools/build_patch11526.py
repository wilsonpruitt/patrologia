"""Build data/tei-patches/11526.json (Richard, Adnotationes mysticae in Psalmos, PL 196). Sequential; each find matches once; result parsed as XML.
Structural patches here; letter patches are appended from tools/letters11526.py (exec'd if present)."""
import json,xml.dom.minidom,sys,os,re
ROOT='/Users/wilsonpruitt/patrologia/'
HERE=os.path.dirname(os.path.abspath(__file__))
cur=open(ROOT+'sources/pl/tei/11526.xml',encoding='utf-8').read()
out=[];WORK="11526 Richard, Adnotationes mysticae in Psalmos (PL 196)"
def apply(find,repl,col,why):
    global cur
    n=cur.count(find); assert n==1,(col,find[:80],n)
    cur=cur.replace(find,repl); out.append(dict(work=WORK,col=col,find=find,replace=repl,why=why))
# 1. title section
apply('<div1>\n        <head>ADNOTATIO IN PSALMUM II.</head>\n<p>\n          <pb n="0265D"/> <hi>Quare fremuerunt',
 '<div1>\n        <head>MYSTICAE ADNOTATIONES IN PSALMOS.</head>\n<p><pb n="0265D"/></p>\n</div1>\n\n<div1>\n        <head>ADNOTATIO IN PSALMUM II.</head>\n<p>\n          <hi>Quare fremuerunt',
 '0265D','PLATE s262 p265 (u0196, g104, cur agree): below the end of the preceding work (11547) and a heavy rule, full width, the title MYSTICAE ADNOTATIONES IN PSALMOS. (plate: MYSTICÆ), a short dash, then ADNOTATIO IN PSALMUM II. and the lemma. The TEI had no title. Title section of its own (the page builder drops text before the first plain head); the anchor 0265D moves up into it as in C1 (11527): the work is listed from 265D and the first text word is still in 265D. The running head ADNOTATIONES MYSTICAE IN PSALMOS. is Migne running matter, left out.')
# 2. bare page anchors (no band letter): CC puts <pb n="NNN"/> between the head and <p> of every piece that starts mid-page.
# On the plate there is no such mark (viewed at every start, see PASS-LOG/SETUP): the band letter that follows is the plate's own anchor.
HEADPB=re.compile(r'(<head>(?:ADNOTATIO IN PSALMUM|EXPOSITIO CANTICI)[^<]*</head>\n\n)<pb n="(\d{4})"/>\n<p>(\s*)(<pb n="(\d{4}[A-D])"/>)?')
orig=cur
for m in list(HEADPB.finditer(orig)):
    head,num,ws,pbfull,band=m.groups()
    find=m.group(0)
    if num=='0343' and band=='0344A':
        repl=head+'<p>'+ws+'<pb n="0343A"/>'
        why='PLATE s262 p343 (viewed): CXVII starts in the lower left column under the full-width head, in band A of col 343 (the A mark at the top of the sheet still governs; B is at line 28 of the left column: "gau-|dere", 343B in our file). The TEI put the right-column anchor 0344A at the first word of the left column; 0344A is correctly present again at "quam strenue pugnandum" (right column, repeated A under the head). Bare 0343 + 0344A replaced by 0343A.'
        col='0343A'
    elif num=='0379':
        continue
    else:
        repl=head+'<p>'+ws+(pbfull or '')
        why=f'Bare page anchor <pb n="{num}"/> (no band letter) between the head and the text, directly followed by {band}: no such mark on the plate (s262 viewed at this head); the lettered anchor is the plate\'s own (band letter beside the first lines). Removed; no word touched.'
        col=band
    assert cur.count(find)==1,(num,find)
    # keep the two-line form of the original so <p> / pb nesting stays as it was
    apply(find,repl,col,why)
# CXLIII: the bare 0379 carries text; its band is C (D mark at line 6 of the lemma, "Manus [0379D] vero alia")
apply('<head>ADNOTATIO IN PSALMUM CXLIII.</head>\n\n<pb n="0379"/>\n<p> <hi>Benedictus','<head>ADNOTATIO IN PSALMUM CXLIII.</head>\n\n<p>\n          <pb n="0379C"/> <hi>Benedictus','0379C','PLATE s262 p379 (viewed): the lower-left start of CXLIII lies in band C of col 379 (the D mark in the gutter stands at line 6 of the lemma, where our file has 0379D); the upper half of the sheet already used A, B, C. The TEI had the bare page anchor 0379 (no band letter) as the only anchor above the first words. Replaced by 0379C (repeated under the head, as B19 ruling 3).')
EXTRA=os.path.join(HERE,'extra11526.py')
if os.path.exists(EXTRA): exec(open(EXTRA).read())
xml.dom.minidom.parseString(cur.encode('utf-8'))
json.dump({"note":"Setup patches for 11526 Adnotationes mysticae in Psalmos (PL 196). Control s262 (1855). Sequential, each find matches once. No [sic:]/[var:] written. Anchors moved/removed as described.","patches":out},open(ROOT+'data/tei-patches/11526.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(ROOT+'raw/scans/victorine-c3/sweep-data/patched.xml','w',encoding='utf-8').write(cur)
print(len(out),'patches ok; words before/after',len(re.sub(r'<[^>]+>',' ',open(ROOT+'sources/pl/tei/11526.xml').read()).split()),len(re.sub(r'<[^>]+>',' ',cur).split()))
