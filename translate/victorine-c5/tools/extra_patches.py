# hand patches (add(col,find,replace,why))
add('0187A','<div1>\n        <head>INCIPIT LIBER PRIMUS.</head>','<div1>\n<pb n="0187A"/>\n        <head>INCIPIT LIBER PRIMUS.</head>','PLATE b54 sheet 187: INCIPIT LIBER PRIMUS. / PARS PRIMA. / HEXAMERON IN OPERA CONDITIONIS. stand at the TOP of col 187 (below the running head), so the anchor 0187A moves in front of them; the text had them under 0186D.')
add('0187A','<p>\n            <pb n="0187A"/>Arduum','<p>\nArduum','anchor moved up (see previous).')
add('0363','<p>\n              <emph>\n                <pb n="0363"/> <hi>Explicit liber primus.</hi> </emph>','<p>\n              <emph>\n                <hi>Explicit liber primus.</hi> </emph>','bare anchor 0363 removed: plate 363/364 has 363 and 364 once each, with band letters (0363A, 0364A already stand above); Explicit liber primus. is centred under both columns.')
add('0372B','<div1>\n        <head>INCIPIT LIBER SECUNDUS DE INCARTIONE VERBI ET TEMPORE GRATIAE</head>\n<div2>\n          <head>INCIPIT PROLOGUS SECUNDI LIBRI.</head>','<div1>\n<div2>\n          <head>INCIPIT PROLOGUS SECUNDI LIBRI.</head>','PLATE b54 sheet 363: after Explicit liber primus. and a rule stands INCIPIT PROLOGUS SECUNDI LIBRI. directly; the book head INCIPIT LIBER SECUNDUS / DE INCARTIONE VERBI ET TEMPORE GRATIAE. is printed on sheet 371, over PARS PRIMA, after the table of chapters (moved there; Migne prints INCARTIONE).')
add('0371','<div2>\n          <head>PARS PRIMA.</head>','<div2>\n          <head>INCIPIT LIBER SECUNDUS DE INCARTIONE VERBI ET TEMPORE GRATIAE</head>\n          <head>PARS PRIMA.</head>','book head put where the plate has it (sheet 371, above PARS PRIMA.); one section with the PARS head so that no chunk can end on it.')
add('0183','audiendo superaedificare','audiendo superaedificare','(placeholder, no change)') if False else None
add('0363','quia altiora sacramenta excellentiori','quia altiora fidei sacramenta excellentiori','PLATE b54 363 (enlarged): "quia altiora fidei sacramenta excellentiori sermone": the word fidei was missing from our file.')

# every PARS head and the head of its first chapter in ONE section (the chunker cuts at every <div>; a PARS head left alone can end a chunk as a bare head)
import re as _re
for m in list(_re.finditer(r'(<head>PARS[^\n]*</head>)(\s*)<div3>(\s*<head>)',ORIG)):
    h=m.group(1); full=m.group(0)
    k=ORIG.find('</div3>',m.end()); k2=ORIG.find('<div3>',k)
    tail=ORIG[k:k2+6+60]
    tail=tail[:tail.find('</head>')+7] if '</head>' in tail else tail
    col=_re.search(r'<pb n="([^"]*)"/>',ORIG[m.end():]).group(1)
    pre=ORIG[m.start()-60:m.start()]
    # patch A: drop the <div3> that opens the first chapter
    fa=full
    if ORIG.count(fa)==1:
        add(col,fa,h+m.group(2)+m.group(3).lstrip('\n') if False else h+m.group(2)+m.group(3).strip(),'PARS head and first chapter head in one section (no bare head at a chunk end): the <div3> that opened chapter 1 is dropped.')
    else:
        # head text not unique alone: extend with following chapter head text
        ext=ORIG[m.end():m.end()+120]
        fa=full+ext[:ext.find('</head>')+7 if '</head>' in ext else 80]
        add(col,fa,fa.replace('<div3>','',1).replace(m.group(2),m.group(2),1),'PARS head and first chapter head in one section.')
    # patch B: the matching </div3>
    fb=ORIG[k:k2+6]
    after=ORIG[k2+6:k2+6+160]
    fb=ORIG[k:k2+6+after.find('</head>')+7]
    add(col,fb,fb.replace('</div3>','',1),'closing </div3> of the first chapter dropped (see previous).')

# paragraph splits at plate indents (parsplit.py)
import json as _json
for _s in _json.load(open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/sweep-data/parsplits.json')):
    add(_s['col'],_s['find'],_s['replace'],_s['why'])

# PARS heads printed at the TOP of a sheet: the anchor of that sheet's first band goes in front of the head (as 0683B in C4, 0187A above)
for _col,_ht in [('0217A','PARS TERTIA. DE COGNITIONE DIVINITATIS.'),('0439A','PARS QUINTA. DE DEDICATIONE ECCLESIAE.'),('0525A','PARS TERTIA DECIMA. DE VITIIS ET VIRTUTIBUS.'),('0597A','PARS SEPTIMA DECIMA. DE FINE SAECULI.')]:
    _i=ORIG.find('<head>'+_ht); _j=ORIG.rfind('<div2>',0,_i)
    _find=ORIG[_j:_i]+'<head>'+_ht
    add(_col,_find,_find.replace('<div2>','<div2>\n<pb n="%s"/>'%_col,1),'PLATE b54 (OCR positions checked): the head %s is printed at the TOP of the sheet, so the anchor %s stands in front of it (our file had it after the chapter head). The step-back kind (head across both columns in the middle of the sheet) does not occur here.'%(_ht[:20],_col))
    _k=ORIG.find('<pb n="%s"/>'%_col); _pre=ORIG[_k-12:_k]
    add(_col,_pre+'<pb n="%s"/>'%_col,_pre,'old place of %s removed (see previous).'%_col)
