#!/usr/bin/env python3
"""Pseudo-Dionysius, *De caelesti hierarchia* (ch-001..016, all Greek): the verify/ tables kt-to-site needs (2026-12-08; the pattern of mt-tables.py).
Writes translate/dionysius-ch/verify/:
  GREEK-DROPS.tsv   Latin CAPUT/SYNOPSIS lines, stray glyphs, p0163 foot junk (the Step-0 rows with a numeric line, minus p0060.2, plus p0163.59-60)
  GREEK-BREAKS.tsv  paragraph breaks: chapter head / italic title / body of each of the 15 chapters, the greeting in ch. 1, and in ch. 15-16 every
                    paragraph the English has (read against the plate: 16 + 23 starts), so no Greek paragraph meets more than 12 English ones
  GREEK-PATCHES.tsv appended rows (idempotent: rows whose source starts 'CH-TABLES' are replaced): the hand-set title block (p0060.1), the italic
                    chapter titles (*...*), and the p0060 head/greeting relabelling
  GREEK-BANDS.tsv   the one row p-0060 line 1 (band A, beside the head) moves to line 2 (the head, after the title now held on line 1)
  notes/APPARATUS.json  variant 19 (on the work title: 'Ch. οὐρανίου.' at ΟΥΡΑΝΙΑΣ) moved from `unplaced` to greek['ch-001'] (idempotent)
Run from ~/patrologia, AFTER notes/place.py (which rebuilds APPARATUS.json)."""
import csv, json, os, re, unicodedata as ud
T = 'translate/dionysius-ch'; K = 'raw/kraken/dionysius-ch/checked/'
nfc = lambda s: ud.normalize('NFC', s)
def line(p, i): return nfc(open(f'{K}p-{p:04d}.txt').read().split('\n')[i - 1].strip())

chunks = []
for r in csv.DictReader(open(f'{T}/CHUNKS.tsv'), delimiter='\t'):
    a = re.match(r'p-(\d+):(\d+)', r['first']).groups(); b = re.match(r'p-(\d+):(\d+)', r['last']).groups()
    chunks.append((r['chunk'], int(a[0]), int(a[1]), int(b[0]), int(b[1])))
inrange = {}
for c, fp, fl, lp, ll in chunks:
    for p in range(fp, lp + 1):
        n = len(open(f'{K}p-{p:04d}.txt').read().split('\n'))
        for i in range((fl if p == fp else 1), (ll if p == lp else n) + 1): inrange[(p, i)] = c

# ---- DROPS ----
dfile = f'{T}/verify/GREEK-DROPS.tsv'
old = list(csv.DictReader(open(dfile), delimiter='\t'))
rows = []
for r in old:
    if r['why'].startswith('CH-TABLES'): continue
    if not r['line'].isdigit(): continue                                   # the Step-0 row "44-46 (old; now 59-61 in checked/)": superseded by the two rows below
    if (r['page'], int(r['line'])) == ('p-0060', 2): continue              # p0060.2 (Latin CAPUT I.) now carries the head ΚΕΦΑΛΑΙΟΝ Αʹ. (title on line 1)
    rows.append((r['page'], int(r['line']), r['text'], r['why']))
rows += [('p-0163', 59, line(163, 59), 'CH-TABLES not Dionysius: foot of p163, the variae-lectiones call glyph and fragment (the title now stands on lines 41-58)'),
         ('p-0163', 60, line(163, 60), 'CH-TABLES not Dionysius: foot of p163, variant 14 (« Οἱ πελέκεις καὶ τὰ γεωμετρικὰ…, the apparatus, not the text)')]
for pg, i, t, w in rows: assert (int(pg[2:]), i) in inrange, (pg, i)
with open(dfile, 'w') as o:
    o.write('page\tline\ttext\twhy\n')
    for pg, i, t, w in rows: o.write(f'{pg}\t{i}\t{t}\t{w}\n')
D = {(int(pg[2:]), i) for pg, i, t, w in rows}

# ---- BANDS: p0060's band A sits beside the head, which is now line 2 ----
bfile = f'{T}/verify/GREEK-BANDS.tsv'
brows = list(csv.reader(open(bfile), delimiter='\t'))
for r in brows[1:]:
    if r[0] == 'p-0060' and r[1] == '1': r[1] = '2'; r[3] = r[3] + '; moved from line 1 to line 2 (CH-TABLES: the title block stands on line 1, the head on line 2)'
for r in brows[1:]: assert (int(r[0][2:]), int(r[1])) not in D, ('band on a dropped line', r[:3])
with open(bfile, 'w') as o:
    for r in brows: o.write('\t'.join(r) + '\n')

# ---- BREAKS (a paragraph begins at the line) ----
HEADS = [(60, 2, 'chapter head'), (60, 3, 'greeting'), (60, 5, 'chapter title'), (60, 9, 'body'),
 (68, 29, 'chapter head'), (68, 31, 'chapter title'), (68, 33, 'body'),
 (82, 34, 'chapter head'), (82, 36, 'chapter title'), (82, 39, 'body'),
 (89, 12, 'chapter head'), (89, 14, 'chapter title'), (89, 16, 'body'),
 (98, 3, 'chapter head'), (98, 5, 'chapter title'), (98, 7, 'body'),
 (100, 20, 'chapter head'), (100, 22, 'chapter title'), (100, 24, 'body'),
 (103, 6, 'chapter head'), (103, 7, 'chapter title'), (103, 10, 'body'),
 (119, 10, 'chapter head'), (119, 12, 'chapter title'), (119, 16, 'body'),
 (129, 2, 'chapter head'), (129, 4, 'chapter title'), (129, 7, 'body'),
 (136, 33, 'chapter head'), (136, 34, 'chapter title'), (136, 37, 'body'),
 (142, 15, 'chapter head'), (142, 17, 'chapter title'), (142, 20, 'body'),
 (146, 18, 'chapter head'), (146, 20, 'chapter title'), (146, 22, 'body'),
 (150, 6, 'chapter head'), (150, 7, 'chapter title'), (150, 9, 'body'),
 (161, 2, 'chapter head'), (161, 3, 'chapter title'), (161, 5, 'body'),
 (163, 41, 'chapter head'), (163, 42, 'chapter title'), (164, 1, 'body')]
# ch. 15 and 16: the English's paragraphs (each start read against the Greek line it renders)
P15 = [(164, 36), (165, 39), (166, 1), (166, 9), (166, 13), (166, 15), (166, 18), (166, 20), (166, 22), (166, 24), (166, 29), (166, 32), (166, 35), (166, 38), (166, 40)]
P16 = [(167, 1), (167, 6), (167, 13), (167, 18), (167, 20), (167, 23), (167, 27), (167, 36), (168, 10), (168, 20), (168, 27), (168, 29), (168, 35), (168, 38),
       (169, 1), (169, 5), (169, 12), (169, 21), (169, 35), (169, 47), (170, 7), (170, 17), (170, 22)]
BREAKS = HEADS + [(p, i, 'paragraph (ch. 15, as the English)') for p, i in P15] + [(p, i, 'paragraph (ch. 15b, as the English)') for p, i in P16]
for p, i, c in BREAKS: assert (p, i) in inrange and (p, i) not in D, (p, i)
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for p, i, c in BREAKS: o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')

# ---- PATCHES (appended; applied in file order by kt-to-site's patched()) ----
pf = f'{T}/verify/GREEK-PATCHES.tsv'
prows = [r for r in csv.DictReader(open(pf), delimiter='\t') if not r['source'].startswith('CH-TABLES')]
HEAD60 = line(60, 1)
assert HEAD60 == 'ΚΕΦΑΛΑΙΟΝ Αʹ.', HEAD60
NEW = [
 # the work title (RESTORED-LINES: four lines never segmented, plate read) goes on line 1; the head moves to line 2 (the Latin CAPUT I. line, no longer dropped)
 (60, 1, 'ΚΕΦΑΛΑΙΟΝ Αʹ.', 'ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ ΠΕΡΙ ΤΗΣ ΟΥΡΑΝΙΑΣ ΙΕΡΑΡΧΙΑΣ', 'RESTORED-LINES: the title block, four lines (ΤΟΥ ΕΝ ΑΓΙΟΙΣ / ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ / ΠΕΡΙ / ΤΗΣ ΟΥΡΑΝΙΑΣ ΙΕΡΑΡΧΙΑΣ) joined; plate read 2026-12-08; variant 19 stands on ΟΥΡΑΝΙΑΣ'),
 (60, 2, 'ΣΑΡΥΤ Ι.', 'ΚΕΦΑΛΑΙΟΝ Αʹ.', 'the head, read at the plate (Kraken put the Latin CAPUT I. on this line)'),
 # the plate's italics: the fifteen chapter titles (open / close)
 (60, 5, 'Ὅτι πᾶσα', '*Ὅτι πᾶσα', 'plate italic: chapter 1 title (opens)'), (60, 8, 'τὰ ἐλλαμπόμενα.', 'τὰ ἐλλαμπόμενα.*', 'plate italic: chapter 1 title (closes)'),
 (68, 31, 'Ὅτι πρεπόντως', '*Ὅτι πρεπόντως', 'plate italic: chapter 2 title (opens)'), (68, 32, 'ἐκφαίνεται.', 'ἐκφαίνεται.*', 'plate italic: chapter 2 title (closes)'),
 (82, 36, 'Τί ἐστιν', '*Τί ἐστιν', 'plate italic: chapter 3 title (opens)'), (82, 37, 'ὄνησις.', 'ὄνησις.*', 'plate italic: chapter 3 title (closes)'),
 (89, 14, 'Τί σημαίνει', '*Τί σημαίνει', 'plate italic: chapter 4 title (opens)'), (89, 14, 'ἐπωνυμία.', 'ἐπωνυμία.*', 'plate italic: chapter 4 title (closes)'),
 (98, 5, 'Διὰ τί', '*Διὰ τί', 'plate italic: chapter 5 title (opens)'), (98, 6, 'ἄγγελοι λέγονται.', 'ἄγγελοι λέγονται.*', 'plate italic: chapter 5 title (closes)'),
 (100, 22, 'Τίς ἡ πρώτη', '*Τίς ἡ πρώτη', 'plate italic: chapter 6 title (opens)'), (100, 23, 'τελευταία.', 'τελευταία.*', 'plate italic: chapter 6 title (closes)'),
 (103, 7, 'Περὶ τῶν σεραφὶμ', '*Περὶ τῶν σεραφὶμ', 'plate italic: chapter 7 title (opens)'), (103, 8, 'ἱεραρχίας.', 'ἱεραρχίας.*', 'plate italic: chapter 7 title (closes)'),
 (119, 12, 'Περὶ τῶν κυριοτήτων', '*Περὶ τῶν κυριοτήτων', 'plate italic: chapter 8 title (opens)'), (119, 14, 'ραρχίας.', 'ραρχίας.*', 'plate italic: chapter 8 title (closes)'),
 (129, 4, 'Περὶ τῶν ἀρχῶν', '*Περὶ τῶν ἀρχῶν', 'plate italic: chapter 9 title (opens)'), (129, 6, 'ἱεραρχίας.', 'ἱεραρχίας.*', 'plate italic: chapter 9 title (closes)'),
 (136, 34, 'Επανάληψις', '*Επανάληψις', 'plate italic: chapter 10 title (opens)'), (136, 35, 'ταξίας.', 'ταξίας.*', 'plate italic: chapter 10 title (closes)'),
 (142, 17, 'Διὰ τί', '*Διὰ τί', 'plate italic: chapter 11 title (opens)'), (142, 18, 'καλοῦνται.', 'καλοῦνται.*', 'plate italic: chapter 11 title (closes)'),
 (146, 20, 'Διὰ τί', '*Διὰ τί', 'plate italic: chapter 12 title (opens)'), (146, 21, 'καλοῦνται.', 'καλοῦνται.*', 'plate italic: chapter 12 title (closes)'),
 (150, 7, 'Διὰ τί', '*Διὰ τί', 'plate italic: chapter 13 title (opens)'), (150, 8, 'Ἡσαΐας.', 'Ἡσαΐας.*', 'plate italic: chapter 13 title (closes)'),
 (161, 3, 'Τί σημαίνει', '*Τί σημαίνει', 'plate italic: chapter 14 title (opens)'), (161, 3, 'ἀριθμός.', 'ἀριθμός.*', 'plate italic: chapter 14 title (closes)'),
 (163, 42, 'Τίνες αἱ', '*Τίνες αἱ', 'plate italic: chapter 15 title (opens)'), (163, 58, 'τῶν ἀγγέλων.', 'τῶν ἀγγέλων.*', 'plate italic: chapter 15 title (closes)'),
]
# the image check's word-division mark '|' (X-|Y: the plate breaks the word here) is not a letter: off, on every kept line that carries it
for (p, i), c in sorted(inrange.items()):
    if (p, i) in D: continue
    for tok in line(p, i).split():
        if '|' in tok: NEW.append((p, i, tok, (tok.replace('|-', '-') if tok.endswith('|-') else tok.replace('-|', '').replace('|', '')), "the word-division mark '|' off" + ('' if tok.endswith('|-') or '-|' in tok or tok.startswith('|') else ' ?')))
NEW += [(83, 25, 'φησι :,', 'φησι,', 'plate read: φησι, Θεοῦ (comma only; Kraken read :,)'),
        (103, 37, 'ἀναπεπλασμένον̓,', 'ἀναπεπλασμένον,', 'IMAGE-CHECK P p0103.37: the combining mark is the glyph of call 17 (the plate prints ἀναπεπλασμένον ¹⁷,)'),
        (129, 4, ' ετι, ̀,', '', 'IMAGE-CHECK R p0129.04: stray, not Greek text')]
NEW.append((69, 28, 'αὐτὸʃ', 'αὐτὸ', 'IMAGE-CHECK R p0069.28: the ʃ is the glyph of call 41 (the plate prints αὐτὸ ⁴¹)'))
for p, i, a, b, w in NEW: assert (p, i) in inrange, (p, i)
with open(pf, 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for r in prows: o.write('\t'.join([r['page'], r['line'], r['from'], r['to'], r['source']]) + '\n')
    for p, i, a, b, w in NEW: o.write('\t'.join([f'p-{p:04d}', str(i), a, b, 'CH-TABLES ' + w]) + '\n')

# ---- APPARATUS: variant 19 on the work title ----
af = f'{T}/notes/APPARATUS.json'
A = json.load(open(af))
v19 = [60, 'ΟΥΡΑΝΙΑΣ', 'Ch. οὐρανίου.']
if v19 not in A['greek']['ch-001']: A['greek']['ch-001'].insert(0, v19)
A['unplaced'] = [u for u in A['unplaced'] if not (u.get('marker') == '19' and u.get('column') == 'title')]
json.dump(A, open(af, 'w'), ensure_ascii=False, indent=1)
print('drops', len(rows), '| breaks', len(BREAKS), '| patches', len(prows), '+', len(NEW), '| greek notes', sum(len(v) for v in A['greek'].values()), '| unplaced', len(A['unplaced']))
