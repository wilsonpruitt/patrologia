#!/usr/bin/env python3
"""Pseudo-Dionysius, *Epistulae* I-X (ep-001..007, all Greek): the verify/ tables kt-to-site needs (2026-12-09; the pattern of dn-tables.py / eh-tables.py).
NOT kt-apply (it would rebuild checked/ from ruled/ and lose hand repairs): this script only writes verify/ tables (and, for the call-92 repair, a patch row).
Writes translate/dionysius-ep/verify/:
  GREEK-DROPS.tsv   the 24 Step-0 rows + p0533.4-5 (Latin «EPISTOLAE» title lines inside the chunk), MINUS p0537.4 (the Latin «EPISTOLA V.» line, which hosts the restored Ep. V address)
  GREEK-BREAKS.tsv  work title, then head / address / (subtitle) / body of each letter (hand-set rows with line ranges and 'restored' rewritten as plain line numbers)
  GREEK-PATCHES.tsv appended 'EP-TABLES' rows (idempotent): title block p0533.3 (lines 1-2 from RESTORED-LINES + line 3; a ¶ splits it into two Greek paragraphs, ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ / ΕΠΙΣΤΟΛΑΙ., as the English sets THE LETTERS and an italic line: the aligner's italic-subhead rule needs one Greek paragraph per English one), Ep. V address on p0537.4, italic `*...*` on the ten addresses,
                    p0546.40 the «»» glued to ἀφορίζεσθαι (= variant call 92, not Greek) off, and the same for the seven other calls Kraken read as » or ʃ (p0543.47, p0548.4, .6, .26, p0549.15, p0554.29, p0556.43, .49; a glued latin «v», p0559.28)
notes/APPARATUS.json: c2.4 (p0548 l.16) re-anchored αὐτόν -> αὐτὸν (the word as the plate prints it; the acute matched a later αὐτόν beyond the next column anchor and the note was dropped, as EH's p0278 μέν). CHUNKS.tsv and ep-00N.md ranges are NOT touched. Run from ~/patrologia, AFTER notes/place.py. Idempotent."""
import csv, json, re, unicodedata as ud
T = 'translate/dionysius-ep'; K = 'raw/kraken/dionysius-ep/checked/'
nfc = lambda s: ud.normalize('NFC', s)
CALLRE = re.compile(r'\s*\([^()\s]{1,3}\)|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
def rawline(p, i): return nfc(open(f'{K}p-{p:04d}.txt').read().split('\n')[i - 1].strip())

# chunk membership
inrange = {}
for r in csv.DictReader(open(f'{T}/CHUNKS.tsv'), delimiter='\t'):
    a = re.match(r'p-(\d+):(\d+)', r['first']).groups(); b = re.match(r'p-(\d+):(\d+)', r['last']).groups()
    for p in range(int(a[0]), int(b[0]) + 1):
        n = len(open(f'{K}p-{p:04d}.txt').read().split('\n'))
        for i in range(int(a[1]) if p == int(a[0]) else 1, (int(b[1]) if p == int(b[0]) else n) + 1): inrange[(p, i)] = r['chunk']

# ---- DROPS ----
dfile = f'{T}/verify/GREEK-DROPS.tsv'
rows = [(r['page'], int(r['line']), r['text'], r['why']) for r in csv.DictReader(open(dfile), delimiter='\t')]
rows = [r for r in rows if not (r[0] == 'p-0537' and r[1] == 4)]
for pg, i, t, w in (('p-0533', 4, 'ΕΡΙΣΤΟLΑΕ.', 'not Dionysius: Latin title line «EPISTOLAE.» (plate: SANCTI / DIONYSII AREOPAGITAE / EPISTOLAE.)'), ('p-0533', 5, 'sSS ΕPΙΣΤΟΣΑ', 'not Dionysius: Latin title line («SANCTI … EPISTOLAE», junk)')):
    if not any(r[0] == pg and r[1] == i for r in rows): rows.append((pg, i, t, w))
rows.sort(key=lambda r: (r[0], r[1]))
for pg, i, t, w in rows: assert (int(pg[2:]), i) in inrange, (pg, i)
D = {(int(pg[2:]), i) for pg, i, t, w in rows}
for r in csv.DictReader(open(f'{T}/verify/GREEK-BANDS.tsv'), delimiter='\t'): assert (int(r['page'][2:]), int(r['line'])) not in D, ('band on a dropped line', r)
with open(dfile, 'w') as o:
    o.write('page\tline\ttext\twhy\n')
    for r in rows: o.write(f'{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\n')

# ---- BREAKS ----  (page, head line, address first line, address last line (or None), subtitle (first,last) or None, body line)
EP = [(533, 6, 7, 7, None, 10), (534, 1, 4, 4, None, 5), (535, 9, 11, 11, None, 15), (536, 3, 5, 5, None, 6), (537, 3, 4, 4, None, 7), (539, 2, 3, 3, None, 4),
      (539, 18, 20, 20, None, 21), (542, 4, 5, 5, (542, 6, 542, 6), 8), (552, 3, 5, 5, (552, 7, 552, 9), 13), (559, 3, 4, 8, None, 9)]
BREAKS = [(533, 3, 'work title')]; ITAL = []
for n, (p, h, a1, a2, sub, b) in enumerate(EP, 1):
    BREAKS += [(p, h, f'Ep. {n} head'), (p, a1, f'Ep. {n} address')]
    ITAL.append((p, a1, p, a2))
    if sub: BREAKS.append((p, sub[1], f'Ep. {n} subtitle (italic)'))
    BREAKS.append((p, b, f'Ep. {n} body'))
for p, i, c in BREAKS: assert (p, i) in inrange and (p, i) not in D, (p, i, c)
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for p, i, c in BREAKS: o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')

# ---- PATCHES ----
pf = f'{T}/verify/GREEK-PATCHES.tsv'
prows = [r for r in csv.DictReader(open(pf), delimiter='\t') if not r['source'].startswith('EP-TABLES')]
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
NEW = []
def add(p, i, a, b, why): NEW.append(dict(page=f'p-{p:04d}', line=str(i), **{'from': a, 'to': b}, source='EP-TABLES ' + why))
TITLE = 'ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ¶ΕΠΙΣΤΟΛΑΙ.'
assert cur(533, 3) == 'ΕΠΙΣΤΟΛΑΙ.'
add(533, 3, 'ΕΠΙΣΤΟΛΑΙ.', TITLE, 'RESTORED-LINES: the title block, three plate lines (ΤΟΥ ΕΝ ΑΓΙΟΙΣ / ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ / ΕΠΙΣΤΟΛΑΙ.) joined; lines 1-2 were never segmented by Kraken (plate read 2026-12-09, again at build), line 3 is p0533.3')
assert rawline(537, 4) == 'ΕΡΙΣΤΟLΑ Ν.'
add(537, 4, 'ΕΡΙΣΤΟLΑ Ν.', 'ΔΩΡΟΘΕῼ ΛΕΙΤΟΥΡΓῼ.', 'RESTORED-LINES: the Ep. V address (italic caps; Kraken lost it), hosted on the Latin «EPISTOLA V.» line p0537.4')
assert rawline(546, 40).startswith('ἀφορίζεσθαι»')
add(546, 40, 'ἀφορίζεσθαι»', 'ἀφορίζεσθαι', 'the glued «»» is not Greek: it is variant call 92 (apparatus governs; PLATE-FIXES § 4), not shown in the Greek column')
# call marks Kraken read as glyphs (the plate prints Migne's variant calls as superscript numerals, e.g. «99» at p0548.4): «»» / «ʃ» glued to a word are the calls, not Greek; each stands on a word with a placed variant. The real quotation marks «Ἔξιθι,» (p0544.25, printed «  ») stay.
for p, i, a in ((543, 47, 'αὐτῷ»'), (548, 4, 'πάντα»'), (548, 6, 'σώζοντοςʃ'), (548, 26, 'ʃ Ἄπαγε'), (549, 15, 'δικαιωτοῦ»'), (554, 29, 'γράμμασιʃ'), (556, 43, 'ἀνακλινεῖʃ'), (556, 49, 'πλησμέναʃ'), (559, 28, 'ἀγαθότητιv')):
    assert a in rawline(p, i), (p, i, a)
    add(p, i, a, a.replace('»', '').replace('ʃ ', '').replace('ʃ', '').replace('v', ''), 'a call mark read as a glyph (variant call), not Greek')
for (p1, l1, p2, l2) in ITAL:
    a = cur(p1, l1, NEW); b = cur(p2, l2, NEW)
    if (p1, l1) == (p2, l2): add(p1, l1, a, '*' + a + '*', 'plate italic: address (one line)')
    else: add(p1, l1, a, '*' + a, 'plate italic: address (opens)'); add(p2, l2, b, b + '*', 'plate italic: address (closes)')
for r in NEW: assert (int(r['page'][2:]), int(r['line'])) in inrange
with open(pf, 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for r in prows + NEW: o.write('\t'.join([r['page'], r['line'], r['from'], r['to'], r['source']]) + '\n')
print('drops', len(rows), '| breaks', len(BREAKS), '| patches', len(prows), '+', len(NEW))

# ---- APPARATUS ---- (c2.4: see the docstring)
af = f'{T}/notes/APPARATUS.json'
A = json.load(open(af)); nfix = 0
for k, its in A['greek'].items():
    for it in its:
        if it[0] == 548 and it[1] == 'αὐτόν' and it[2].strip() == 'αὐτῶν, Ch.':
            old = f"548|αὐτόν|{it[2].strip()}"; it[1] = 'αὐτὸν'; nfix += 1
            if old in A['greekLines']: A['greekLines'][f"548|αὐτὸν|{it[2].strip()}"] = A['greekLines'].pop(old)
json.dump(A, open(af, 'w'), ensure_ascii=False, indent=1)
print('apparatus re-anchored', nfix)
