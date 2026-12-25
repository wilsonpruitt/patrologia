"""Build data/tei-patches/11527.json (Richard, Benjamin major, PL 196). Sequential; each find matches exactly once; result parsed as XML."""
import json,xml.dom.minidom,sys
ROOT='/Users/wilsonpruitt/patrologia/'
cur=open(ROOT+'sources/pl/tei/11527.xml',encoding='utf-8').read()
out=[];WORK="11527 Richard, Benjamin major (PL 196)"
def apply(find,repl,col,why):
    global cur
    n=cur.count(find); assert n==1,(col,find[:70],n)
    cur=cur.replace(find,repl); out.append(dict(work=WORK,col=col,find=find,replace=repl,why=why))
def head_up(num,col,rub):
    h=f'<div2>\n          <head>CAPUT {num}. <hi>{rub}</hi> </head>\n\n<pb n="{col}"/>\n<p>'
    r=f'<div2>\n<pb n="{col}"/>\n          <head>CAPUT {num}. <hi>{rub}</hi> </head>\n<p>'
    apply(h,r,col,f'PLATE s262 (viewed): CAPUT {num} is printed at the top of column {col}, below the band mark; the TEI had the head at the end of the previous column, before the anchor. Anchor moved above the head; no word touched.')
apply('<div1>\n        <head>LIBER PRIMUS.</head>\n\n<div2>\n          <head>CAPUT PRIMUM. <hi>De contemplatione ejusque commendatione.</hi> </head>\n\n<pb n="0063B"/>\n<p>',
 '<div1>\n        <head type="book-title">DE GRATIA CONTEMPLATIONIS</head>\n        <head type="book-title">LIBRI QUINQUE</head>\n        <head type="book-title">OCCASIONE ACCEPTA AB ARCA MOYSIS ET OB EAM REM HACTENUS DICTUM</head>\n        <head>BENJAMIN MAJOR.</head>\n<p><pb n="0063B"/></p>\n</div1>\n\n<div1>\n        <head>LIBER PRIMUS.</head>\n\n<div2>\n          <head>CAPUT PRIMUM. <hi>De contemplatione ejusque commendatione.</hi> </head>\n<p>',
 '0063B','PLATE s262 p63 (u0196, g104, cur agree): below the end of the preceding work and a rule, the full-width title block DE GRATIA CONTEMPLATIONIS / LIBRI QUINQUE / OCCASIONE ACCEPTA AB ARCA MOYSIS ET OB EAM REM HACTENUS DICTUM / BENJAMIN MAJOR., a short rule, LIBER PRIMUS., CAPUT PRIMUM. The TEI had only the book head. Title section of its own: the chunker prints book-title lines ABOVE the plain head, so to keep the plate order the first three lines (DE GRATIA CONTEMPLATIONIS / LIBRI QUINQUE / OCCASIONE...) are type=book-title and the plain head is the last line, BENJAMIN MAJOR., the name the work goes by (model 10826); the running head RICHARDI S. VICTORIS OPP. PARS I. - EXEGETICA is Migne running matter, left out. Anchor 0063B moves up into the title section; the first text word is still in 0063B.')
head_up('XI','0077A','Quomodo prima quatuor contemplationum genera mystice describantur.')
head_up('XII','0078A','Quomodo novissima duo contemplationum genera mystice designentur.')
head_up('VIII','0086A','Quam sit copiosa hujus contemplationis materia.')
head_up('XV','0093A','Quod hoc contemplationis genus recte in quinque gradus dividitur.')
apply('<pb n="0191"/>\n','','0191','Stray bare anchor <pb n="0191"/> (no band letter) directly before 0191C at the start of the Nonnullae allegoriae: no such column mark on the plate, and 0191C follows it at once. Removed; no word touched.')
apply('facile convineatur. Sed quod','facile convincatur. Sed quod','0074D','PLATE s262 74D (enlarged at 300 dpi; u0196, g104, cur all read convincatur): "rationi consentaneum facile convincatur. Sed quod". The TEI has the non-word convineatur (c read as e).')
apply('gradu meus exercere se debeat','gradu mens exercere se debeat','0122B','PLATE s262 p122 rubric of CAPUT XIII (italic, worn at the m; enlarged: the arch of n shows after e; u0196, g104, cur all read mens; sense: mens exercere se debeat, the head of a chapter about the mind exercising itself). The TEI has meus (n read as u). RULING: patched on the plate shape + 3 reprints + sense; the italic n/u is the one weak point.')
apply('Intus autem, et nihilo minus\nluceat','Intus autem, et nihilominus\nluceat','0112D','PLATE s262 112D (enlarged): "et nihilomi-|nus" is one word broken at the line end (u0196, g104, cur read nihilominus); the TEI splits it into two words nihilo minus. Words 2 -> 1.')
EXTRA=sys.argv[1] if len(sys.argv)>1 else None
if EXTRA: exec(open(EXTRA).read())
xml.dom.minidom.parseString(cur.encode('utf-8'))
json.dump({"note":"Setup patches for 11527 Benjamin major (PL 196). Control s262 (1855). Sequential, each find matches once. No [sic:]/[var:] written. Anchors moved/removed as described.","patches":out},open(ROOT+'data/tei-patches/11527.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out),'patches ok; words before/after',len(open(ROOT+'sources/pl/tei/11527.xml').read().split()),len(cur.split()))
