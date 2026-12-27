#!/usr/bin/env python3
"""Hesychius of Jerusalem, Sermones (hs-001..005) and Martyrium S. Longini (hs-006, 007): the work folders and verify/ tables kt-to-site needs (2026-12-27;
the pattern of mt-tables.py). Source: translate/palestine-p1/hesychius/ (English FINAL, linked not copied) + raw/kraken/hesychius-p1/checked/ (never re-run kt-apply).
Makes, for each of translate/hesychius-sermones and translate/hesychius-longinus: the chunk files (symlinks), IMAGE-CHECK.tsv (the .ocr.tsv rows, p0780.45+ tags
shifted one line down for the line inserted after p0780.44), verify/{GREEK-DROPS,GREEK-BREAKS,GREEK-BANDS,GREEK-PATCHES,PRINT-ERRORS,RESTORED-LINES}.tsv;
and raw/kraken/<work>/ (checked + regions.json linked). Run from ~/patrologia."""
import csv, glob, json, os, re, unicodedata as ud
nfc = lambda s: ud.normalize('NFC', s)
SRC = 'translate/palestine-p1/hesychius'; K = 'raw/kraken/hesychius-p1'
WORKS = {'hesychius-sermones': ['hs-001', 'hs-002', 'hs-003', 'hs-004', 'hs-005'], 'hesychius-longinus': ['hs-006', 'hs-007']}
shift = lambda p, i: i + 1 if (p == 780 and i >= 45) else i       # the whole line inserted after p0780.44 (REPORT-S-H section 5)
def line(p, i): return nfc(open(f'{K}/checked/p-{p:04d}.txt').read().split('\n')[i - 1])
def tagfix(t):
    m = re.match(r'p(\d{4})\.(\d+)(.*)', t); p, i = int(m.group(1)), int(m.group(2))
    return f'p{p:04d}.{shift(p, i):02d}{m.group(3)}'
chunks = {}
for r in csv.DictReader(open(f'{SRC}/CHUNKS.tsv'), delimiter='\t'):
    a = re.match(r'p-(\d+):(\d+)', r['first']).groups(); b = re.match(r'p-(\d+):(\d+)', r['last']).groups()
    chunks[r['chunk']] = (int(a[0]), int(a[1]), int(b[0]), int(b[1]))
inrange = {}
for c, (fp, fl, lp, ll) in chunks.items():
    for p in range(fp, lp + 1):
        n = len(open(f'{K}/checked/p-{p:04d}.txt').read().rstrip('\n').split('\n'))
        for i in range(fl if p == fp else 1, (ll if p == lp else n) + 1): inrange[(p, i)] = c
ocr = []
for c in chunks:
    for r in csv.DictReader(open(f'{SRC}/{c}.ocr.tsv'), delimiter='\t'): r['tag'] = tagfix(r['tag']); ocr.append(r)
# ---- DROPS: the stray rows whose reading is empty (running leaks, NOTAE lines) ----
DROPS = [(int(r['tag'][1:5]), int(r['tag'][6:8]), r['comment']) for r in ocr if r['kind'] == 'stray' and not r['reading'].strip()]
# ---- BREAKS: sermon titles and bodies, Migne's printed paragraph ends (short lines), the numbered sections of the Martyrdom ----
BREAKS = [(731, 4, 'body I'), (731, 33, 'title II'), (731, 35, 'body II'), (732, 44, 'title III'), (732, 50, 'body III'), (733, 3, 'body IV'),
          (736, 51, 'body V'), (740, 20, 'body VI'), (741, 27, 'printed paragraph'), (743, 45, 'printed paragraph'), (744, 18, 'printed paragraph'),
          (745, 7, 'body VII'), (746, 5, 'title VIII'), (746, 8, 'body VIII'),
          (779, 8, 'section 1'), (779, 25, 'section 2'), (780, 3, 'section 3'), (780, 24, 'section 4'), (780, 40, 'section 5'), (781, 22, 'section 6'),
          (781, 49, 'section 7'), (782, 17, 'section 8'), (783, 8, 'section 10'), (783, 35, 'section 11'), (783, 53, 'section 12'), (784, 27, 'section 13'),
          (784, 43, 'section 14'), (785, 21, 'section 15'), (786, 4, 'section 16')]
# ---- PATCHES: stray / heading rows the rule pass and kt-apply left in checked/ (every one a plate-read R row), then the piece numerals ----
PATCH = []
for r in ocr:
    if r['kind'] in ('stray', 'heading') and r['reading'].strip():
        p, i = int(r['tag'][1:5]), int(r['tag'][6:8])
        if r['reading'] != r['printed']: PATCH.append((p, i, nfc(r['printed']), nfc(r['reading']), 'S-H ' + r['kind'] + ' row: ' + r['comment']))
NUM = [(731, 3, 'Ἡσυχίου ἐκ', 'Αʹ. Ἡσυχίου ἐκ', 'piece numeral I (plate: Αʹ. above the title)'), (731, 33, 'Τοῦ ἁγίου', 'Βʹ. Τοῦ ἁγίου', 'piece numeral II'),
       (732, 44, 'Ἡσυχίου πρεσ', 'Γʹ. Ἡσυχίου πρεσ', 'piece numeral III'), (733, 1, 'Ἡσυχίου πρεσ', 'Δʹ. Ἡσυχίου πρεσ', 'piece numeral IV'),
       (736, 50, 'Τοῦ αὐτοῦ', 'Εʹ. Τοῦ αὐτοῦ', 'piece numeral V (from the brief; plate not looked at again here)'), (745, 5, 'Ἡσυχίου πρεσ', 'VII. Ἡσυχίου πρεσ', 'the plate prints the Latin numeral VII over the Greek'),
       (746, 5, 'Ἡσυχίου πρεσ', 'Ηʹ. Ἡσυχίου πρεσ', 'piece numeral VIII')]
PATCH += NUM
# ---- BANDS: letters of the gutter, found by image analysis of the plate (+ the 11 letters glued to Greek lines in the OCR); only the letters found are placed ----
BANDS = {731: 'A3 B19 C33', 732: 'A1', 733: 'A1 B11 C25 D40', 734: 'A1 B16 C31 D45', 735: 'A1 B16 D45', 736: 'A1 B16 C32 D47', 737: 'A1 B16 C31 D46', 738: 'B16',
         739: 'A1 C31 D45', 740: 'A1 B16', 741: 'A1 B16 C30 D45', 742: 'A1', 743: 'A1', 744: 'A1 B16 C30 D45', 745: 'A1', 779: 'A3 C32', 780: 'A1 B15 C29 D43',
         781: 'A1 B16 C31 D45', 782: 'A1 B16 C30 D45', 783: 'A2 B16 D45', 785: 'A1 B16 D46', 786: 'A1 B18'}
GLUED = {(733, 11), (737, 31), (739, 1), (743, 1), (744, 1), (744, 16), (745, 1), (779, 3), (779, 32), (781, 1), (785, 1)}
BR = {(p, i) for p, i, _ in BREAKS}; DR = {(p, i) for p, i, _ in DROPS}
def build(work, cids):
    T = f'translate/{work}'; V = f'{T}/verify'; KW = f'raw/kraken/{work}'
    os.makedirs(V, exist_ok=True); os.makedirs(KW, exist_ok=True)
    def link(dst, src):
        if os.path.lexists(dst): os.remove(dst)
        os.symlink(os.path.relpath(src, os.path.dirname(dst)), dst)
    for c in cids:
        for ext in ('.md', '.en.md'): link(f'{T}/{c}{ext}', f'{SRC}/{c}{ext}')
    link(f'{T}/GLOSSARY.md', f'{SRC}/GLOSSARY.md'); link(f'{KW}/checked', f'{K}/checked'); link(f'{KW}/regions.json', f'{K}/regions.json')
    mine = lambda p, i: inrange.get((p, i)) in cids
    rows = [r for r in ocr if r['chunk'] in cids]
    with open(f'{T}/IMAGE-CHECK.tsv', 'w') as o:
        o.write('sheet\tslot\tchunk\ttag\tprinted\treading\tkind\tverdict\tcomment\n')
        for r in rows: o.write('\t'.join(r[k].replace('\t', ' ').replace('\n', ' ') for k in ('sheet', 'slot', 'chunk', 'tag', 'printed', 'reading', 'kind', 'verdict', 'comment')) + '\n')
    with open(f'{V}/PRINT-ERRORS.tsv', 'w') as o:
        o.write('chunk\ttag\tprinted\treading\tcomment\n')
        for r in rows:
            if r['verdict'] == 'M': o.write('\t'.join([r['chunk'], r['tag'], r['printed'], r['reading'], r['comment']]) + '\n')
    open(f'{V}/RESTORED-LINES.tsv', 'w').write(open(f'{SRC}/RESTORED-LINES.tsv').read() if os.path.exists(f'{SRC}/RESTORED-LINES.tsv') else '')
    nd = nb = 0
    with open(f'{V}/GREEK-DROPS.tsv', 'w') as o:
        o.write('page\tline\ttext\twhy\n')
        for p, i, w in DROPS:
            if mine(p, i): o.write(f'p-{p:04d}\t{i}\t{line(p, i)}\tnot Greek text: {w}\n'); nd += 1
    with open(f'{V}/GREEK-BREAKS.tsv', 'w') as o:
        o.write('page\tline\tcaput\ty\tdrop\n')
        for p, i, w in BREAKS:
            if mine(p, i): assert (p, i) not in DR, (p, i); o.write(f'p-{p:04d}\t{i}\t{w}\t\t\n'); nb += 1
    with open(f'{V}/GREEK-PATCHES.tsv', 'w') as o:
        o.write('page\tline\tfrom\tto\tsource\n')
        for p, i, a, b, w in PATCH:
            if mine(p, i): o.write(f'p-{p:04d}\t{i}\t{a}\t{b}\t{w}\n')
    nbd = 0
    with open(f'{V}/GREEK-BANDS.tsv', 'w') as o:
        o.write('page\tline\tletter\thow\tstrip_from\tstrip_to\n')
        for p, spec in BANDS.items():
            for tok in spec.split():
                i = int(tok[1:])
                if p in (731,) and tok[0] == 'A': i = 3
                if mine(p, i) and (p, i) not in DR:
                    how = 'letter glued to the Greek line in the OCR (plate evidence), glyph removed by the patch row' if (p, i) in GLUED else 'letter found in the gutter by image analysis of the plate (line +-1)'
                    o.write(f'p-{p:04d}\t{i}\t{tok[0]}\t{how}\t\t\n'); nbd += 1
    print(work, 'chunks', cids, '| ocr rows', len(rows), '| drops', nd, '| breaks', nb, '| bands', nbd)
for w, c in WORKS.items(): build(w, c)
