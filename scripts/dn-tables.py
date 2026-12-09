#!/usr/bin/env python3
"""Pseudo-Dionysius, *De divinis nominibus* (dn-001..022, all Greek): the verify/ tables kt-to-site needs (2026-12-09; the pattern of eh-tables.py).
NOT kt-apply (it would rebuild checked/ from ruled/ and lose hand repairs): this script only writes verify/ tables, the two chunk-range starts and notes/APPARATUS.json.
Writes translate/dionysius-dn/:
  CHUNKS.tsv + dn-015.md 'range:'  dn-015 ends at p-0429:26 (the completion «σαι.» of ἀνυμνή-|σαι., RESTORED-LINES)
  CHUNKS.tsv + dn-001.md / dn-017.md 'range:'  dn-001 starts at p-0293:3 and dn-017 at p-0445:15: the Latin «CAPUT» lines that stand where the title block / the ch.8 head
                           are printed (the Greek lines themselves were lost by Kraken: RESTORED-LINES) host the hand-set Greek
  verify/GREEK-DROPS.tsv   unchanged (Step-0 rows)
  verify/GREEK-BREAKS.tsv  work title / ch. head / greeting / italic title / body of each chapter; the four Hierotheus headings and the body after each
  verify/GREEK-PATCHES.tsv appended 'DN-TABLES' rows (idempotent): title block p0293.3, ch.8 head p0445.15, ch.5 title ἐν, italic `*...*` on the 13 chapter titles and the 4 Hierotheus headings
Run from ~/patrologia, AFTER notes/place.py. Idempotent."""
import csv, json, re, unicodedata as ud
T = 'translate/dionysius-dn'; K = 'raw/kraken/dionysius-dn/checked/'
nfc = lambda s: ud.normalize('NFC', s)
CALLRE = re.compile(r'\s*\([^()\s]{1,3}\)|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
def rawline(p, i): return nfc(open(f'{K}p-{p:04d}.txt').read().split('\n')[i - 1].strip())

# ---- chunk ranges ----
cf = f'{T}/CHUNKS.tsv'; s = open(cf).read()
s = s.replace('dn-001\tp-0293:4\t', 'dn-001\tp-0293:3\t').replace('dn-017\tp-0445:16\t', 'dn-017\tp-0445:15\t').replace('dn-015\tp-0428:1\tp-0429:25\t', 'dn-015\tp-0428:1\tp-0429:26\t'); open(cf, 'w').write(s)
for f, a, b in (('dn-001', 'p-0293:4', 'p-0293:3'), ('dn-017', 'p-0445:16', 'p-0445:15')):
    mf = f'{T}/{f}.md'; t = open(mf).read(); t = t.replace(f'range: {a} –', f'range: {b} –', 1); open(mf, 'w').write(t)
mf = f'{T}/dn-015.md'; t = open(mf).read(); t = t.replace('– p-0429:25', '– p-0429:26', 1); open(mf, 'w').write(t)   # the last word of ch.6, «σαι.» (RESTORED-LINES), stands on line 26
chunks = []
for r in csv.DictReader(open(cf), delimiter='\t'):
    a = re.match(r'p-(\d+):(\d+)', r['first']).groups(); b = re.match(r'p-(\d+):(\d+)', r['last']).groups()
    chunks.append((r['chunk'], int(a[0]), int(a[1]), int(b[0]), int(b[1])))
assert chunks[0][2] == 3 and chunks[16][2] == 15 and chunks[14][4] == 26
# reading order (DN 2): the map's readKey; a chunk range is a pair of reading-order keys
cm = {p['pdfPage']: p for p in json.load(open('data/pg-column-maps/pg003.json'))['pages']}
key = lambda p: cm[p].get('readKey', p)
inrange = {}
for c, fp, fl, lp, ll in chunks:
    for p in sorted((q for q in cm if key(fp) <= key(q) <= key(lp)), key=key):
        n = len(open(f'{K}p-{p:04d}.txt').read().split('\n'))
        for i in range((fl if p == fp else 1), (ll if p == lp else n) + 1): inrange[(p, i)] = c

# ---- DROPS (Step-0 rows, unchanged) ----
dfile = f'{T}/verify/GREEK-DROPS.tsv'
rows = [(r['page'], int(r['line']), r['text'], r['why']) for r in csv.DictReader(open(dfile), delimiter='\t')]
for pg, i, t, w in rows: assert (int(pg[2:]), i) in inrange, (pg, i)
D = {(int(pg[2:]), i) for pg, i, t, w in rows}
for r in csv.DictReader(open(f'{T}/verify/GREEK-BANDS.tsv'), delimiter='\t'): assert (int(r['page'][2:]), int(r['line'])) not in D, ('band on a dropped line', r)
assert (293, 3) not in D and (445, 15) not in D

# ---- BREAKS ----
CH = [dict(head=(293, 4), greet=(293, 5), title=(293, 7, 293, 8), body=(293, 10)),
      dict(head=(318, 18), title=(318, 20, 318, 21), body=(318, 22)),
      dict(head=(340, 1), title=(340, 3, 340, 5), body=(340, 8)),
      dict(head=(347, 1), title=(347, 3, 347, 6), body=(347, 7)),
      dict(head=(408, 3), title=(408, 4, 408, 4), body=(408, 6)),
      dict(head=(428, 1), title=(428, 3, 428, 3), body=(428, 5)),
      dict(head=(433, 6), title=(433, 7, 433, 7), body=(433, 9)),
      dict(head=(445, 15), title=(445, 16, 445, 17), body=(445, 19)),
      dict(head=(455, 9), title=(455, 10, 455, 11), body=(455, 13)),
      dict(head=(468, 34), title=(468, 36, 468, 37), body=(468, 38)),
      dict(head=(474, 35), title=(474, 36, 474, 38), body=(474, 40)),
      dict(head=(485, 2), title=(485, 3, 485, 4), body=(485, 6)),
      dict(head=(489, 11), title=(489, 12, 489, 12), body=(489, 14))]
HIER = [(323, 26, 323, 27, 323, 28, 'Theological Elements'), (357, 6, 357, 7, 357, 8, 'Hymns of Eros'), (357, 16, 357, 16, 357, 17, 'Hymns of Eros (same)'), (357, 33, 357, 33, 357, 34, 'Hymns of Eros (same)')]
BREAKS = [(293, 3, 'work title')]; ITAL = []
for n, c in enumerate(CH, 1):
    BREAKS.append((*c['head'], f'ch.{n} head'))
    if 'greet' in c: BREAKS.append((*c['greet'], 'greeting'))
    BREAKS.append((c['title'][0], c['title'][1], f'ch.{n} title')); ITAL.append(c['title'])
    BREAKS.append((*c['body'], f'ch.{n} body'))
for p1, l1, p2, l2, pb, lb, w in HIER:
    BREAKS.append((p1, l1, f'quoted-work heading (Hierotheus, {w})')); BREAKS.append((pb, lb, 'body of the quotation')); ITAL.append((p1, l1, p2, l2))
for p, i, c in BREAKS: assert (p, i) in inrange and (p, i) not in D, (p, i, c)
BREAKS.sort(key=lambda b: (key(b[0]), b[1]))
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for p, i, c in BREAKS: o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')

# ---- PATCHES ----
pf = f'{T}/verify/GREEK-PATCHES.tsv'
prows = [r for r in csv.DictReader(open(pf), delimiter='\t') if not r['source'].startswith('DN-TABLES')]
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
TITLE = 'ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ ΠΕΡΙ ΘΕΙΩΝ ΟΝΟΜΑΤΩΝ'
NEW = []
def add(p, i, a, b, why): NEW.append(dict(page=f'p-{p:04d}', line=str(i), **{'from': a, 'to': b}, source='DN-TABLES ' + why))
assert cur(293, 3) == 'ΣΑΡΥΤΙ.'
add(293, 3, 'ΣΑΡΥΤΙ.', TITLE, 'RESTORED-LINES: the title block, four plate lines (ΤΟΥ ΕΝ ΑΓΙΟΙΣ / ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ / ΠΕΡΙ / ΘΕΙΩΝ ΟΝΟΜΑΤΩΝ) joined, read at the plate 2026-12-09 and again at build; they stand on p0293.3, the Latin «CAPUT I.» line Kraken did read (the Greek lines were never segmented)')
assert cur(445, 15) == 'ΣΑΡΟΤ vΙIΙ.'
add(445, 15, 'ΣΑΡΟΤ vΙIΙ.', 'ΚΕΦΑΛΑΙΟΝ Ηʹ.', 'RESTORED-LINES: the ch.8 head (plate y~1990, between lines 14 and 15, Kraken lost it), hosted on the Latin «CAPUT VIII.» line p0445.15 (plate read: Η with the prime)')
assert cur(408, 4) == 'Περὶ ὄντος, ἓν ᾧ καὶ περὶ παραδειγμάτων.'
add(408, 4, 'ἓν ᾧ', 'ἐν ᾧ', 'plate read at build: the ch.5 title prints ἐν ᾧ (image check R: «ἓν ᾧ» → ἐν ᾧ), the ch.8 title has the same phrase')
for (p1, l1, p2, l2) in ITAL:
    a = cur(p1, l1, NEW); b = cur(p2, l2, NEW)
    if (p1, l1) == (p2, l2): add(p1, l1, a, '*' + a + '*', 'plate italic: title / heading (one line)')
    else: add(p1, l1, a, '*' + a, 'plate italic: title / heading (opens)'); add(p2, l2, b, b + '*', 'plate italic: title / heading (closes)')
assert rawline(491, 45).endswith('ἀποκα-') and rawline(492, 1).startswith('\u0314μῃς')
add(491, 45, 'ἀποκα-', 'ἀποκά-', 'plate read at build: the line ends «ἀποκά-» (acute on κά)')
add(492, 1, '\u0314μῃς', 'μῃς', 'plate read at build: the stray combining rough breathing before μῃς is the gutter blot of band A, not a breathing (it made «ἀποκἁμῃς»)')
# call marks Kraken read as glyphs (translate/dionysius-dn/CALL-GLYPHS.md; the Letters' pattern in ep-tables.py): Migne prints each variant call as a small superscript numeral
# after a word; Kraken read them as »/ʃ/«/v/᾿ glued to the word, and the gutter band letters (C, D, A, B) and a stray Latin q the same way. None is Greek: each is stripped on the
# Greek column (the plate-checked 'a' rows; 41 built » ʃ « minus the printed quotation pair «Ἐν ὕλῃ … ὕλη·» at p0365.1-2, which stays).
CALLGLYPH = [
 (294, 6, 'ἀγνωσία»', 'ἀγνωσία'), (294, 22, 'ἀοριστίαʃ', 'ἀοριστία'), (294, 29, 'αὐτὴ»', 'αὐτὴ'), (295, 26, 'παρακινουμένωνʃ', 'παρακινουμένων'),
 (298, 39, 'ἀρχηγικὴ»', 'ἀρχηγικὴ'), (318, 33, 'ἀνατίθεσθαι».', 'ἀνατίθεσθαι.'), (319, 8, 'βιάσαιντο«η,', 'βιάσαιντο,'), (321, 10, 'οὐδενὶ»', 'οὐδενὶ'),
 (321, 12, 'πολλὰ»', 'πολλὰ'), (321, 20, 'ἑκάστῳ»', 'ἑκάστῳ'), (325, 15, 'δὲ᾿', 'δὲ'), (325, 23, 'προσαγωγῇ»,', 'προσαγωγῇ,'), (325, 44, ',)»', ',)'),
 (340, 23, '«τῆς', 'τῆς'), (342, 17, 'συνησθήμεθαʃ,', 'συνησθήμεθα,'), (342, 19, 'ῥητὰ»', 'ῥητὰ'), (347, 11, 'εἶναι»', 'εἶναι'), (348, 11, 'ἀναγωγικαὶ»', 'ἀναγωγικαὶ'),
 (350, 25, 'ὄνταv,', 'ὄντα,'), (351, 4, 'αὐτὰς»', 'αὐτὰς'), (351, 11, 'περιέχουσαʃ', 'περιέχουσα'), (351, 25, 'θεολόγωνʃ', 'θεολόγων'), (353, 32, 'ἓν»,', 'ἓν,'),
 (353, 47, 'τελικὴ»,', 'τελικὴ,'), (354, 9, 'ὁμοταγῶν»,', 'ὁμοταγῶν,'), (358, 22, 'τἀγαθοῦ»,', 'τἀγαθοῦ,'), (360, 31, 'δὲ»', 'δὲ'), (360, 51, 'ἐπὶ»', 'ἐπὶ'),
 (363, 46, 'συγγίνονται»', 'συγγίνονται'), (410, 30, 'ʃἄλλων', 'ἄλλων'), (410, 45, 'προῦφέστηκεʃ,', 'προῦφέστηκε,'), (413, 5, 'ἕνωσινv,', 'ἕνωσιν,'),
 (429, 6, 'ροῦ»,', 'ροῦ,'), (429, 18, 'γὰρ᾿', 'γὰρ'), (434, 10, 'ἡ᾿', 'ἡ'), (435, 1, '-A', '-'), (435, 44, 'τοῦ-«', 'τοῦ-'), (446, 24, 'ἀπειραγάθου»', 'ἀπειραγάθου'),
 (446, 44, 'φυλάττειʃ·', 'φυλάττει·'), (456, 11, 'q,Βἁπάντων', 'ἁπάντων'), (469, 9, 'ἐπιβάλλουσα»', 'ἐπιβάλλουσα'), (469, 11, 'ἀλύτου»', 'ἀλύτου'), (470, 12, 'αἰῶνός»', 'αἰῶνός'),
 (475, 29, 'ἐπισκοπήσωμεν».', 'ἐπισκοπήσωμεν.'), (477, 14, 'εργήσωμεν»,', 'εργήσωμεν,'), (491, 37, '«προσυπακούειν', 'προσυπακούειν'),
]
for p, i, a, b in CALLGLYPH:
    assert nfc(rawline(p, i)).count(nfc(a)) == 1, (p, i, a, rawline(p, i))
    add(p, i, a, b, 'call mark / gutter blob read as a glyph (superscript variant call, band letter or stray Latin letter on the plate), not Greek: stripped (CALL-GLYPHS.md)')
for r in NEW: assert (int(r['page'][2:]), int(r['line'])) in inrange
with open(pf, 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for r in prows + NEW: o.write('\t'.join([r['page'], r['line'], r['from'], r['to'], r['source']]) + '\n')
# ---- APPARATUS ----
# c7.69 (p0492, anchor μῃς): the call stands after the fragment μῃς of ἀποκά-|μῃς, the first word of col. 984; the joined word sits BEFORE the [0984] anchor in the built text, so
# the note can only follow the word where it stands: anchor = the joined word ἀποκάμῃς on p0491 (the previous column). c6.47/48 (p0447, joint call after ἀπόν-|τας): see CONF 'twins'.
af = f'{T}/notes/APPARATUS.json'
A = json.load(open(af))
for k, its in A['greek'].items():
    for it in its:
        if it[0] == 492 and it[1] == 'μῃς' and it[2].strip() == 'ἀποκάμοις, D.':
            old = f"492|μῃς|{it[2].strip()}"; it[0] = 491; it[1] = 'ἀποκάμῃς'
            A['greekLines'].pop(old, None)
json.dump(A, open(af, 'w'), ensure_ascii=False, indent=1)
print('drops', len(rows), '| breaks', len(BREAKS), '| patches', len(prows), '+', len(NEW), '| greek notes', sum(len(v) for v in A['greek'].values()), '| unplaced', len(A.get('unplaced', [])))
