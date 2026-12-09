#!/usr/bin/env python3
"""Pseudo-Dionysius, *De ecclesiastica hierarchia* (eh-001..013, all Greek): the verify/ tables kt-to-site needs (2026-12-09; the pattern of ch-tables.py).
NOT kt-apply (it would rebuild checked/ from ruled/ and lose hand repairs): this script only writes verify/ tables and notes/APPARATUS.json.
Writes translate/dionysius-eh/:
  CHUNKS.tsv + eh-001.md 'range:'  eh-001 now starts at p-0185:8 (the last title line, which carries the restored title block)
  verify/GREEK-DROPS.tsv   Step-0 rows + p0185.9 (Latin CAPUT/stray junk before the head)
  verify/GREEK-BREAKS.tsv  chapter head / greeting / italic title / body of each chapter, section heads II and III and the body after each
  verify/GREEK-PATCHES.tsv appended 'EH-TABLES' rows (idempotent): title block p0185.8, chapter-head primes, italic titles and section heads (*...*)
  notes/APPARATUS.json     c5.87 στείαις, the post-hyphen fragment of ἁγι-|στείαις (p0283 l.31), attached by hand; c3.80 on the SECOND, line-final καί of p0237 l.36
Run from ~/patrologia, AFTER notes/place.py (which rebuilds APPARATUS.json). Idempotent."""
import csv, json, os, re, unicodedata as ud
T = 'translate/dionysius-eh'; K = 'raw/kraken/dionysius-eh/checked/'
nfc = lambda s: ud.normalize('NFC', s)
CALLRE = re.compile(r'\s*\([^()\s]{1,3}\)|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
def rawline(p, i): return nfc(open(f'{K}p-{p:04d}.txt').read().split('\n')[i - 1].strip())

# ---- chunk 1 starts at the title line ----
cf = f'{T}/CHUNKS.tsv'; s = open(cf).read(); s = s.replace('eh-001\tp-0185:10\t', 'eh-001\tp-0185:8\t'); open(cf, 'w').write(s)
mf = f'{T}/eh-001.md'; s = open(mf).read(); s = re.sub(r'range: p-0185:\d+ –', 'range: p-0185:8 –', s, count=1); open(mf, 'w').write(s)
chunks = []
for r in csv.DictReader(open(cf), delimiter='\t'):
    a = re.match(r'p-(\d+):(\d+)', r['first']).groups(); b = re.match(r'p-(\d+):(\d+)', r['last']).groups()
    chunks.append((r['chunk'], int(a[0]), int(a[1]), int(b[0]), int(b[1])))
inrange = {}
for c, fp, fl, lp, ll in chunks:
    for p in range(fp, lp + 1):
        n = len(open(f'{K}p-{p:04d}.txt').read().split('\n'))
        for i in range((fl if p == fp else 1), (ll if p == lp else n) + 1): inrange[(p, i)] = c

# ---- DROPS ----
dfile = f'{T}/verify/GREEK-DROPS.tsv'
rows = [(r['page'], int(r['line']), r['text'], r['why']) for r in csv.DictReader(open(dfile), delimiter='\t') if not r['why'].startswith('EH-TABLES')]
rows.append(('p-0185', 9, rawline(185, 9), 'EH-TABLES not Dionysius: Latin running head / stray before the chapter head'))
for pg, i, t, w in rows: assert (int(pg[2:]), i) in inrange, (pg, i)
with open(dfile, 'w') as o:
    o.write('page\tline\ttext\twhy\n')
    for pg, i, t, w in rows: o.write(f'{pg}\t{i}\t{t}\t{w}\n')
D = {(int(pg[2:]), i) for pg, i, t, w in rows}
for r in csv.DictReader(open(f'{T}/verify/GREEK-BANDS.tsv'), delimiter='\t'): assert (int(r['page'][2:]), int(r['line'])) not in D, ('band on a dropped line', r)

# ---- BREAKS: (page, line, kind) ----
H = []   # chapter heads: (head, [greeting], title first, [title last], body)
CH = [dict(head=(185, 10), greet=(185, 11), title=(185, 13, 185, 14), body=(185, 15)),
      dict(head=(196, 2), title=(196, 3, 196, 3), body=(196, 4), II=(197, 1, 197, 3), III=(199, 7, 199, 9)),
      dict(head=(212, 15), title=(212, 17, 212, 17), body=(212, 18), II=(213, 21, 213, 22), III=(214, 8, 214, 9)),
      dict(head=(236, 31), title=(236, 34, 236, 35), body=(236, 37), II=(237, 1, 237, 2), III=(237, 15, 237, 16)),
      dict(head=(250, 26), title=(250, 28, 250, 29), body=(250, 30), II=(255, 8, 255, 9), III=(255, 30, 255, 31)),
      dict(head=(265, 37), title=(265, 39, 265, 39), body=(265, 40), II=(267, 12, 267, 13), III=(267, 31, 267, 32)),
      dict(head=(276, 34), title=(276, 36, 276, 36), body=(276, 38), II=(278, 25, 278, 26), III=(278, 50, 278, 51))]
BREAKS = [(185, 8, 'work title')]; ITAL = []     # ITAL: (first page, line, last page, line) runs set in italic
for n, c in enumerate(CH, 1):
    BREAKS.append((*c['head'], f'ch.{n} head'))
    if 'greet' in c: BREAKS.append((*c['greet'], 'greeting'))
    BREAKS.append((c['title'][0], c['title'][1], f'ch.{n} title')); ITAL.append(c['title'])
    BREAKS.append((*c['body'], f'ch.{n} body'))
    for k in ('II', 'III'):
        if k in c:
            a = c[k]; BREAKS.append((a[0], a[1], f'ch.{n} section {k} head')); BREAKS.append((a[2], a[3], f'ch.{n} section {k} body')); ITAL.append(a[:2] + a[:2])
for p, i, c in BREAKS: assert (p, i) in inrange and (p, i) not in D, (p, i, c)
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for p, i, c in BREAKS: o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')

# ---- PATCHES ----
pf = f'{T}/verify/GREEK-PATCHES.tsv'
prows = [r for r in csv.DictReader(open(pf), delimiter='\t') if not r['source'].startswith('EH-TABLES')]
bands = {(r['page'], int(r['line'])): r for r in csv.DictReader(open(f'{T}/verify/GREEK-BANDS.tsv'), delimiter='\t')}
def cur(p, i, extra=()):
    l = rawline(p, i); b = bands.get((f'p-{p:04d}', i))
    if b and b['strip_to'] and l == b['strip_from']: l = b['strip_to']
    l = CALLRE.sub('', l).strip()
    for r in list(prows) + list(extra):
        if int(r['page'][2:]) == p and int(r['line']) == i:
            a, bb = r['from'], r['to']
            if a in l: l = l.replace(a, bb, 1)
    return nfc(l)
TITLE = 'ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ ΠΕΡΙ ΤΗΣ ΕΚΚΛΗΣΙΑΣΤΙΚΗΣ ΙΕΡΑΡΧΙΑΣ'
NEW = []
def add(p, i, a, b, why): NEW.append(dict(page=f'p-{p:04d}', line=str(i), **{'from': a, 'to': b}, source='EH-TABLES ' + why))
assert cur(185, 8) == 'ΤΗΣ ΕΚΚΛΗΣΙΑΣΤΙΚΗΣ ΙΕΡΑΡΧΙΑΣ'
add(185, 8, 'ΤΗΣ ΕΚΚΛΗΣΙΑΣΤΙΚΗΣ ΙΕΡΑΡΧΙΑΣ', TITLE, 'RESTORED-LINES: the title block, four plate lines (ΤΟΥ ΕΝ ΑΓΙΟΙΣ / ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ / ΠΕΡΙ / ΤΗΣ ΕΚΚΛΗΣΙΑΣΤΙΚΗΣ ΙΕΡΑΡΧΙΑΣ) joined; the first three never segmented by Kraken, plate read 2026-12-08 (p0185.8 itself is in text/)')
for p, i, old, new in [(196, 2, 'ΚΕΦΑΛΑΙΟΝ Β.', 'ΚΕΦΑΛΑΙΟΝ Βʹ.'), (265, 37, 'ΚΕΦΑΛΑΙΟΝ ϛ.', 'ΚΕΦΑΛΑΙΟΝ ϛʹ.'), (276, 34, 'ΚΕΦΑΛΑΙΟΝ Ζ.', 'ΚΕΦΑΛΑΙΟΝ Ζʹ.')]:
    assert cur(p, i) == old, (p, i, cur(p, i)); add(p, i, old, new, 'plate read: the head prints the numeral with the prime (Kraken lost it)')
assert cur(236, 34, NEW).startswith('Ι Περὶ τῶν ἐν τῷ μύρῳ')   # the existing p0236.34 row has from == to (a no-op): the plate prints Ι. (IMAGE-CHECK R)
add(236, 34, 'Ι Περὶ', 'Ι. Περὶ', 'plate read: title numeral Ι. (the Step-0/image-check row for this line was a no-op)')
for (p1, l1, p2, l2) in ITAL:
    a = cur(p1, l1, NEW); b = cur(p2, l2, NEW)
    if (p1, l1) == (p2, l2): add(p1, l1, a, '*' + a + '*', 'plate italic: title / section head (one line)')
    else: add(p1, l1, a, '*' + a, 'plate italic: title (opens)'); add(p2, l2, b, b + '*', 'plate italic: title (closes)')
# the two variant calls Kraken read as «»» (plate: superscript numerals after θεοπαραδότως and θεώσεως; translate/dionysius-dn/CALL-GLYPHS.md)
for p, i, a, b in ((189, 9, 'δότως»', 'δότως'), (268, 39, 'θεώσεως»', 'θεώσεως')):
    assert nfc(rawline(p, i)).count(nfc(a)) == 1, (p, i, a)
    add(p, i, a, b, 'call mark read as a glyph (superscript variant call on the plate), not Greek: stripped (translate/dionysius-dn/CALL-GLYPHS.md)')
for r in NEW: assert (int(r['page'][2:]), int(r['line'])) in inrange
with open(pf, 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for r in prows + NEW: o.write('\t'.join([r['page'], r['line'], r['from'], r['to'], r['source']]) + '\n')

# ---- APPARATUS ----
af = f'{T}/notes/APPARATUS.json'
A = json.load(open(af))
# c1: the anchor word of p0186.29 is the printed «θεουργικοὶτο,» (a glued call), patched to «θεουργικοὶ,» by GREEK-PATCHES: the note stands on the patched word
# c5: p0278 l.51 «Ταῦτα μὲν» prints the grave; the acute anchor 'μέν' matched a later word of the line/page beyond the next column anchor and the note was dropped: anchor = the printed μὲν
FIX = {(186, 'θεουργικοὶτο'): 'θεουργικοὶ', (278, 'μέν'): 'μὲν'}
for k, its in A['greek'].items():
    for it in its:
        if (it[0], it[1]) in FIX:
            old = f"{it[0]}|{it[1]}|{it[2].strip()}"; it[1] = FIX[(it[0], it[1])]
            if old in A['greekLines']: A['greekLines'][f"{it[0]}|{it[1]}|{it[2].strip()}"] = A['greekLines'].pop(old)
json.dump(A, open(af, 'w'), ensure_ascii=False, indent=1)
print('drops', len(rows), '| breaks', len(BREAKS), '| patches', len(prows), '+', len(NEW), '| greek notes', sum(len(v) for v in A['greek'].values()), '| unplaced', len(A.get('unplaced', [])))
print([k for k in A]); print(json.dumps(A['greek']['eh-013'][-3:], ensure_ascii=False)[:300])
