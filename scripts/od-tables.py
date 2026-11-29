#!/usr/bin/env python3
"""Maximus, *Expositio orationis dominicae* (od-001..006, all Greek; adapted from qd-tables.py 2026-11-28): build the verify/ tables kt-to-site needs.
Run AFTER   MP_STRICT=1 MP_WORK=maximus-oratio-dominica MP_DJVU=raw/pg090/090_djvu.xml MP_CMAP=data/pg-column-maps/pg090.json MP_BYCLASS=1 \\
            MP_RANGES=439-458 python3 scripts/mp-bands.py
Writes translate/maximus-oratio-dominica/verify/: GREEK-DROPS.tsv, GREEK-BREAKS.tsv (title block + Migne's paragraphs + the SCHOLIA), GREEK-BANDS.tsv (mp-bands' fit, with BAND_OVERRIDE),
GREEK-PATCHES.tsv (rebuilt from the hand patches below + the OCR-table rows of kind stray/space/heading + the CLIPPED pages' line-opening fills: p0442 (col. 877) and p0444 (col. 881)). Run from ~/patrologia."""
import csv, json, re, os, unicodedata as ud, glob
T = 'translate/maximus-oratio-dominica'; K = 'raw/kraken/maximus-oratio-dominica/checked/'
nfc = lambda s: ud.normalize('NFC', s)
NOREAD = ('—', '-', '', '(omit)', '(delete)', '(none)', '(nothing)')   # Mystagogia tables write (none)
def page_lines(p):
    f = f'{K}p-{p:04d}.txt'
    return open(f).read().split('\n') if os.path.exists(f) else None
chunks = []
for r in csv.DictReader(open(f'{T}/CHUNKS.tsv'), delimiter='\t'):
    a = re.match(r'p-(\d+):(\d+)', r['first']).groups(); b = re.match(r'p-(\d+):(\d+)', r['last']).groups()
    chunks.append((r['chunk'], int(a[0]), int(a[1]), int(b[0]), int(b[1])))
inrange = {}
for c, fp, fl, lp, ll in chunks:
    for p in range(fp, lp + 1):
        ls = page_lines(p)
        if ls is None: continue                         # duplicate leaf: no file
        for i in range((fl if p == fp else 1), (ll if p == lp else len(ls)) + 1): inrange[(p, i)] = c
def line(p, i): return page_lines(p)[i - 1].strip()

# ---- OCR-table rows ----
rows = []
for f in sorted(glob.glob(f'{T}/od-0[0-9][0-9].en.md')):
    cid = os.path.basename(f)[:6]
    for l in open(f):
        m = re.match(r'\| (p\d{4})\.(\d+)([-–]\d+| / [^|]*?)? \| (.*?) \| (.*?) \| (\w+) \| (\w+) \| ?(.*?) ?\|$', l.rstrip('\n'))
        if m: rows.append(dict(chunk=cid, page=int(m.group(1)[1:]), line=int(m.group(2)), last=(int(m.group(3)[1:]) if m.group(3) and m.group(3)[0] in '-–' else int(m.group(2))), multi=bool(m.group(3)), printed=m.group(4).strip(),
                               reading=m.group(5).strip(), kind=m.group(7), why=m.group(8)))
for r in rows:
    for k_ in ('printed', 'reading'): r[k_] = r[k_].strip().strip('`').strip() if r[k_].strip().startswith('`') else r[k_]       # the dc cells of dc-003/004 quote their words in backticks
for r in rows:
    if r['reading'].startswith('(Latin'): r['reading'] = '—'      # the translator's note for a leaked Latin heading line, e.g. «(Latin heading CAPITA ALIA)»: a drop
for r in rows:
    if r['page'] == 715 and r['line'] == 1 and r['reading'].startswith('ζουσα ('): r['reading'] = 'ζουσα'      # the table's gloss «(ἀτιμά-ζουσα)» is the translator's explanation of the hyphenated word, not text
print('OCR rows', len(rows))

# ---- DROPS ----
drops = {}
for r in rows:
    if r['kind'] == 'stray' and r['reading'] in NOREAD and (r['page'], r['line']) in inrange \
            and nfc(r['printed']).strip() == nfc(line(r['page'], r['line'])):
        drops[(r['page'], r['line'])] = 'not Greek text: ' + r['why'][:60]
    elif r['kind'] == 'stray' and r['reading'] in NOREAD:
        print('  NOT A WHOLE-LINE DROP (check):', r['page'], r['line'], repr(r['printed'][:40]), '| line:', repr(line(r['page'], r['line'])[:50]) if (r['page'], r['line']) in inrange else 'out of range')
# hand drops: lines the plate does not bear out (image check R: phantom / misread hyphenation fragment)
EXTRA_DROPS = {}
for k_, w_ in EXTRA_DROPS.items(): drops[k_] = 'hand: ' + w_
with open(f'{T}/verify/GREEK-DROPS.tsv', 'w') as o:
    o.write('page\tline\ttext\twhy\n')
    for (p, i), w in sorted(drops.items()): o.write(f'p-{p:04d}\t{i}\t{line(p, i)}\t{w}\n')

# ---- BANDS ----
bands = list(csv.DictReader(open(f'{T}/verify/GREEK-BANDS.tsv'), delimiter='\t'))
BK = {(b['page'], int(b['line'])): b for b in bands}
for (p, i) in list(drops):                                  # a dropped line hands its band to the next kept line
    pg = f'p-{p:04d}'; b = BK.get((pg, i))
    if b:
        j = i + 1
        while (p, j) in drops: j += 1
        if BK.get((pg, j)) is None: b['line'] = str(j); BK[(pg, j)] = b
        del BK[(pg, i)]
bands = [b for b in bands if BK.get((b['page'], int(b['line']))) is b]
bands = [b for b in bands if (int(b['page'][2:]), int(b['line'])) in inrange]
bands.sort(key=lambda b: (b['page'], int(b['line'])))
# generic: a stray row that is a lone band letter at a line end/start (glued after a hyphen, no space, or before a capital) -> strip it, recording
# the band (the letter IS the band marker, Migne's A-D). Lines without a band entry get one from the letter.
LOOK = {'Α': 'A', 'Β': 'B', 'Γ': 'C', 'Δ': 'D', 'A': 'A', 'B': 'B', 'C': 'C', 'D': 'D'}
gen_n = 0
for r in rows:
    if r['kind'] != 'stray' or r['reading'] not in NOREAD or (r['page'], r['line']) not in inrange or (r['page'], r['line']) in drops: continue
    pr = r['printed'].strip()
    if pr.split(' ')[0] not in LOOK or len(pr.split(' ')[0]) != 1 or pr in ('Α Η,',) and False: continue
    pg = f'p-{r["page"]:04d}'; b = BK.get((pg, r['line']))
    if b and b['strip_from']: continue
    t = line(r['page'], r['line']); new = None
    first = pr.split(' ')[0]
    tail = ' ' + pr.split(' ', 1)[1] if ' ' in pr else ''
    if t.endswith(first + tail): new = t[:-len(first + tail)].rstrip(' ')
    elif t.startswith(first) and re.match(r'[Α-Ω]', t[1:2] or ''): new = t[1:]
    if new is None or new == t: print('  BAND STRIP not applied', pg, r['line'], repr(pr), '|', t[-30:]); continue
    if not b:
        b = dict(page=pg, line=str(r['line']), letter=LOOK[first], how='table: band letter read as text', strip_from='', strip_to=''); bands.append(b); BK[(pg, r['line'])] = b
    b['strip_from'], b['strip_to'] = t, new; gen_n += 1
print('generic band strips', gen_n)
# BAND_SET: mp-bands' fit (djvu letter positions, grid-fitted A-D; written to GREEK-BANDS.tsv by `mp-bands.py`), after the drops / generic strips above, with BAND_OVERRIDE for any page the plate shows otherwise.
# Plate check: p0455.29 (C: the letter was read by Kraken as «[ρασμῷ») and p0441 (A 1, B 16, C 31, D 44 against the gutter letters) agree with the fit; the other pages are the fit, not eyeballed page by page.
BAND_SET = {}
for b_ in bands: BAND_SET.setdefault(b_['page'], []).append([int(b_['line']), b_['letter']])
BAND_OVERRIDE = {}
for k_, v_ in BAND_OVERRIDE.items(): BAND_SET[k_] = v_
# glued-letter strips found by mp-bands / the generic loop (the strip applies to the line's text, whatever band the line carries)
allstrips = {(b['page'], int(b['line'])): (b['strip_from'], b['strip_to']) for b in bands
             if b['strip_from'] and b['strip_from'] == line(int(b['page'][2:]), int(b['line']))}
bands = []
for pg_, lst_ in BAND_SET.items():
    for ln_, let_ in lst_:
        p_ = int(pg_[2:]); j_ = ln_
        while (p_, j_) in drops: j_ += 1                     # a band on a dropped line goes to the next kept line
        if (p_, j_) not in inrange: continue                 # beyond the end of the work's range (p0709 ends at line 37)
        sf_, st_ = allstrips.get((pg_, j_), ('', ''))
        bands.append(dict(page=pg_, line=str(j_), letter=let_, how='plate read 2026-11-22 (gutter letter, blob-located)', strip_from=sf_, strip_to=st_))
bands.sort(key=lambda b: (b['page'], int(b['line'])))
bandlines = {(b['page'], int(b['line'])) for b in bands}
STRIP_ONLY = {k: v for k, v in allstrips.items() if k not in bandlines}      # glued letters on a line that carries no band: removed by a patch
with open(f'{T}/verify/GREEK-BANDS.tsv', 'w') as o:
    o.write('page\tline\tletter\thow\tstrip_from\tstrip_to\n')
    for b in bands: o.write('\t'.join([b['page'], b['line'], b['letter'], b['how'], b['strip_from'], b['strip_to']]) + '\n')
print('drops', len(drops), '| bands', len(bands), '| band strips on band lines', sum(1 for b in bands if b['strip_from']), '| strips on other lines (patched)', len(STRIP_ONLY))

# ---- PATCHES ----
pf = f'{T}/verify/GREEK-PATCHES.tsv'
pat = []            # rebuilt on every run (hand patches + OCR-table rows)
CALL = re.compile(r'\s*\([^()\s]{1,3}\)|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
bd = {(b['page'], int(b['line'])): b for b in bands}
def cur(p, i):
    t = line(p, i); b = bd.get((f'p-{p:04d}', i)); st = allstrips.get((f'p-{p:04d}', i))
    if b and b['strip_from'] and t == b['strip_from']: t = b['strip_to']
    elif st and t == st[0]: t = st[1]
    t = CALL.sub('', t)
    for q in pat:
        if q['page'] == f'p-{p:04d}' and int(q['line']) == i:
            a = q['from']
            if ' / ' in a: a = a.split(' / ')[-1]
            if a in t: t = t.replace(a, q['to'], 1)
    return t
new, skipped = [], []
for (pg_, i_), (sf_, st_) in sorted(STRIP_ONLY.items()):           # glued band letters on lines that carry no band: removed here
    p_ = int(pg_[2:]); k = 0
    while k < min(len(sf_), len(st_)) and sf_[k] == st_[k]: k += 1
    m = 0
    while m < min(len(sf_), len(st_)) - k and sf_[len(sf_) - 1 - m] == st_[len(st_) - 1 - m]: m += 1
    lo = max(0, k - 4); a_ = sf_[lo:len(sf_) - m + min(m, 4)]; b_ = st_[lo:len(st_) - m + min(m, 4)]
    q = dict(page=pg_, line=str(i_), **{'from': a_}, to=b_, source='band letter glued to the line (stripped; the letter is the gutter letter, Migne A-D)'); pat.append(q); new.append(q)
# hand patches. (page, line, from, to, why). `from` is matched on the line AFTER the band strip and the removal of note calls.
KT = 'kt-apply NOT FOUND (a word split across lines): '
MANUAL = [
 # the title block: Kraken garbled the Greek capitals (plate: «ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ / ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ ΤΟΥ ΠΑΤΕΡ ΗΜΩΝ, ΠΡΟΣ ΕΝΑ ΦΙΛΟΧΡΙΣΤΟΝ / ΕΡΜΗΝΕΙΑ ΣΥΝΤΟΜΟΣ»)
 (439, 25, 'ΤΟΥ ΑΓΙΟΥ ΜΑΕΙΟΥ', 'ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ', 'title line garbled by Kraken; the plate prints ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ'),
 (439, 26, 'μοΝαχοΥ καὶ ΟνολΟγητοΥ', 'ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ', 'title line garbled by Kraken (plate: ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ)'),
 (439, 27, 'viΣ ταν uΡΟΣεγxαν τὸΥ μΑΤεP iιν, uΡΟΣ ενΑ cιλΟχρΙΣτοΝ', 'ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ ΤΟΥ ΠΑΤΕΡ ΗΜΩΝ, ΠΡΟΣ ΕΝΑ ΦΙΛΟΧΡΙΣΤΟΝ', 'title line garbled by Kraken (plate: ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ ΤΟΥ ΠΑΤΕΡ ΗΜΩΝ, ΠΡΟΣ ΕΝΑ ΦΙΛΟΧΡΙΣΤΟΝ)'),
 # kt-apply NOT FOUND: a word split across two lines
 (440, 44, 'τὸ πάρας πεγρα', 'τὸ πέρας περιγρα-', 'kt-apply NOT FOUND (a word split across lines): πέρας περιγρα-|φόμενον (p0440.44-45; Kraken πάρας πεγρα φόμενον)'),
 # col. 877 (p0442): the plate prints «ἧς ἐν» at the end of line 2 and, at the start of line 3, Migne's bracket variant «[…l. σὺν Θεῷ]» (its opening clipped in our scan: «[…l.», probably «[al.»); Kraken put the bracket's text at the end of line 2
 (442, 2, 'γέννησιν· σὺν Θεῷ]', 'γέννησιν· ἧς ἐν', 'col. 877: the plate prints «ἧς ἐν» at the end of this line; the bracket «σὺν Θεῷ]» belongs to the start of the next (Kraken misplaced it)'),
 (442, 3, 'iσὺν Θεῷ', '[…l. σὺν Θεῷ]', 'col. 877: Migne\'s bracketed variant, shown as a bracket, not as running text; its opening («[al.»?) is clipped in our scan, hence «[…l.»'),
 # col. 881 (p0444): Migne's brackets as the plate prints them (openings clipped)
 (444, 10, 'ἐπιζητεῖ]', '[alter cudex ἐπιζητεῖ]', 'bracket as the plate prints it (sic «cudex»); the bracket opening is clipped in our scan'),
 (444, 19, '[r. ,', '[Cat. Fr. Venet., …', 'bracket as the plate prints it: «[Cat. Fr. Venet., …» (the rest clipped in our scan; the closing «ῥήματα]» is from the myriobiblos transcription, on the next line)'),
 (444, 20, '· δι᾿', 'ῥήματα]· δι᾿', 'col. 881: the end of the bracket «… ῥήματα]·» (clipped at the line opening; from the myriobiblos transcription)'),
 # Migne's brackets: the sigla the plate prints (image check readers A and B, apparatus readers, ENGLISH-FIXES §A)
 (445, 6, 'γυμνάσαντες γυμνάζοντες]', 'γυμνάσαντες [Venet. et Fr. γυμνάζοντες]', 'bracket as the plate prints it: [Venet. et Fr. γυμνάζοντες] (Kraken lost the opening and the siglum)'),
 (445, 41, 'ἐναγόμεθα ἐπειγόμεθα]', 'ἐναγόμεθα [in cat. ἐπειγόμεθα]', 'bracket as the plate prints it: [in cat. ἐπειγόμεθα]'),
 (446, 9, 'ἀκινησία ἐξορία]', 'ἀκινησία [cat. ἐξορία]', 'bracket as the plate prints it: [cat. ἐξορία]'),
 (447, 5, 'μέσην [,', 'μέσην [alter codex,', 'bracket as the plate prints it: [alter codex, | γῆν, μέσην]'),
 (447, 26, 'πραό-]', 'πραό-', 'stray column-rule bracket at the line end (no opening bracket)'),
 (448, 16, '[F. τὸν Χριστοῦ μαθητὴν]', '[Fr. alterque Reg. τὸν Χριστοῦ μαθητὴν]', 'bracket as the plate prints it: [Fr. alterque Reg. τὸν Χριστοῦ μαθητὴν]'),
 (448, 23, '[ καὶ ἀλλοκότων]', '[alter codex, καὶ ἀλλοκότων]', 'bracket as the plate prints it: [alter codex, καὶ ἀλλοκότων]'),
 (449, 6, '(Δα. Ἑλληνικὸς λόγος)', '(Marg. Ἑλληνικὸς λόγος)', "Migne's marginal gloss in parentheses, as the plate prints it (Kraken: «Δα.»)"),
 (449, 11, 'Ὁ δὲ (ἤγουν ὁ Ἰουδαῖκὸς', 'Ὁ δὲ, (Marg. ὁ Ἰουδαϊκὸς', "Migne's marginal gloss in parentheses, as the plate prints it (Kraken: «ἤγουν», Ἰουδαῖκὸς)"),
 (449, 29, 'οὐκ ὃν', 'οὐχ ὃν', 'the plate prints οὐχ ὃν (IMAGE-CHECK p0449.29: the aspirated οὐχ confirms the rough breathing); Kraken read οὐκ'),
 (450, 17, 'συλλήγουσι [v.', 'συλλήγουσι [Venet.', 'bracket as the plate prints it: [Venet. συλ-|λέγουσαι· Fr. συνάγουσαι]'),
 (450, 31, 'ἂν-]', 'ἂν-', 'stray column-rule bracket at the line end'),
 (452, 29, 'πεποιηκόσι,Σ', 'πεποιηκόσι,', 'band letter (C) read as Σ'),
 (453, 34, '[ζωῆς δηλονότι]', '[marg. ζωῆς δηλονότι]', "Migne's marginal gloss, as the plate prints it"),
 (454, 10, '[vel Fr. ἀποκναιόμενος]', '[Ven. et Fr. ἀποκναιόμενος]', 'bracket as the plate prints it (Kraken: «vειΕr.»)'),
 (454, 30, 'μνήμῃ[r. μνήμην]', 'μνήμῃ [Fr. μνήμην]', 'bracket as the plate prints it (Kraken: «r.»)'),
 (454, 55, '[r. ἥτις ἔσται]διάθεσις', '[Fr. ἥτις ἔσται] διάθεσις', 'bracket as the plate prints it (Kraken: «r.»); lost space'),
 (455, 29, '[ρασμῷ', 'ρασμῷ', 'the band letter C read as «[» (plate: the letter C stands in the gutter beside this line)'),
 (456, 48, 'τὸν [Fr.', 'τὸν [marg. Fr.', "Migne's marginal note in brackets, as the plate prints it"),
 (457, 14, '[ὁ Θεὸς δηλονότι, καὶ', '[marg. ὁ Θεὸς δηλονότι, καὶ', "Migne's marginal gloss, as the plate prints it"),
 (443, 19, 'δηλαδὴ τοῦ τε', 'δηλαδὴ τοῦ τε-', 'OCR-TABLE od-002 kind=space: word split across the line break (τε-|χθέντος; the hyphen was lost)'),
 (455, 1, 'αἰτῶν δια-', 'αἰτῶν διά-', 'OCR-TABLE od-006 kind=space: accent lost (διά-|κειται)'),
 (455, 2, 'κειταιπροσευχόμενος', 'κειται προσευχόμενος', 'OCR-TABLE od-006 kind=space: words joined'),
 (445, 28, 'εἶναι(.', 'εἶναι.', 'note-call remnant «(»: the plate prints the editor\'s key (j) before the full stop (IMAGE-CHECK p0445.28)'),
 (441, 44, 'ὁ Αόγος', 'ὁ Λόγος', 'Λ read as Α by Kraken (not in the witness; the plate cannot print Αόγος)'),
 (441, 36, 'τῶν λα-', 'τῶν λε-', 'plate p0441 prints «τῶν λε-|χθέντων» (blind read R1, 2026-11-28, plate seen); Kraken λα-'),
 (451, 40, 'ἀγγέλους με-', 'ἀγγέλους μι-', 'plate read 2026-11-28 (600 dpi): μι-|μούμενοι (Kraken με-)'),
 (454, 16, 'ἔφεαιν', 'ἔφεσιν', 'plate read 2026-11-28: ἔφεσιν (Kraken ἔφεαιν)'),
 (458, 29, 'μιένη,', 'μένη,', 'plate read 2026-11-28: γινο-|μένη (the first letter blotted; Kraken μιένη)'),
 (458, 30, 'τὸν ἡμῖν αὐτοῖς', 'τον ἡμῖν αὐτοῖς', 'plate read 2026-11-28: τοιοῦ-|τον (no accent on the plate; the line opening is blotted)'),
 (458, 33, 'ούσεως,', 'φύσεως,', 'plate read 2026-11-28: φύσεως (the φ blotted into a black mass; Kraken ούσεως)'),
 # the scholia: the sources after the numerals as the plate prints them (αʹ. Fr. · βʹ. · γ. Ven. et Fr. · δʹ. Fr. · εʹ. Fr. · ϛʹ. Fr. · ζʹ. Fr. · ηʹ.)
 (458, 6, 'αʹ. Fν.', 'αʹ. Fr.', 'scholion key as the plate prints it (Kraken: Fν.)'),
 (458, 13, 'γ.v.εr.', 'γ. Ven. et Fr.', 'scholion key as the plate prints it (Kraken: «γ.v.εr.»)'),
 (458, 19, 'δʹ. Εν.', 'δʹ. Fr.', 'scholion key as the plate prints it (Kraken: Εν.)'),
 (458, 23, 'εʹ. Εr.', 'εʹ. Fr.', 'scholion key as the plate prints it (Kraken: Εr.)'),
 (458, 25, 'ϛʹ. Εr.', 'ϛʹ. Fr.', 'scholion key as the plate prints it (Kraken: Εr.)'),
]

for p_, i_, a_, b_, why_ in MANUAL:
    t_ = cur(p_, i_)
    if a_ in t_:
        if t_.count(a_) > 1: print('  MANUAL ambiguous (first occurrence taken)', p_, i_, repr(a_))
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='HAND (coordinator/plate or table, not a table row): ' + why_); pat.append(q); new.append(q)
    elif b_ and b_ in t_: print('  MANUAL already applied', p_, i_, repr(a_))
    else: print('  MANUAL NOT APPLICABLE', p_, i_, repr(a_), '|', repr(t_[:70]))
nhand = len(pat); nclip = 0
SKIP_ROWS = {(458, 6), (458, 13), (458, 19), (458, 23), (458, 25), (458, 27)}      # rows replaced by the hand patches above (the bracket-sigla / scholia-key / bracket rows); (442, 2) multi row is a hand patch too
CLIPPAGES = (442, 444)      # cols. 877 and 881: our only scan clips the left edge of the Greek column; the line openings are supplied from the table (myriobiblos + the facing Latin), NOT read at the plate
for r in rows:
    if (r['page'], r['line']) in SKIP_ROWS or r['printed'] in ('[r. ,', '[r. ῥήματα]'): continue      # the two bracket rows of p0444.19 are the hand patches above
    CLIP = r['page'] in CLIPPAGES and r['kind'] in ('ocr', 'doubt') and '(kept)' not in r['reading'] and not r['reading'].startswith('[?]') and r['printed'] != r['reading']
    if (r['kind'] not in ('stray', 'space', 'heading') and not CLIP) or (r['page'], r['line']) not in inrange or (r['page'], r['line']) in drops: continue
    a, b_ = r['printed'], r['reading']
    if r['kind'] == 'stray' and nfc(CALL.sub('', a)) == nfc(b_): continue          # a note call and nothing else: stripped by pattern
    if CLIP and ' / ' not in a and '-' in a and '-' in b_ and a.split('-', 1)[1].strip() and (r['page'], r['last']) in inrange:       # hyphen join: «ἀν-κατὰ» -> «ἀν-θρώποις κατὰ»: the tail opens line `last`
        ha, ta = a.split('-', 1); hb, tb = b_.split('-', 1); li = r['last']; t_ = cur(r['page'], li)
        if nfc(t_).startswith(nfc(ta.strip())) and nfc(ta.strip()) != nfc(tb.strip()):
            n_ = len(ta.strip()); ctx_ = t_[n_:n_ + 10]
            q = dict(page=f'p-{r["page"]:04d}', line=str(li), **{'from': t_[:n_] + ctx_}, to=tb.strip() + ctx_,
                     source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} COL. {2 * r["page"] - 7 + (1 if r["page"] % 2 else 0)} (our scan clips the left margin: this text is supplied from the myriobiblos transcription and the facing Latin, NOT read at the plate): {r["why"][:60]}')
            pat.append(q); new.append(q); nclip += 1
            if nfc(ha.strip()) != nfc(hb.strip()) and li > 1:
                pl_ = cur(r['page'], li - 1)
                if pl_.rstrip().endswith(ha.strip().split(' ')[-1] + '-'):
                    q = dict(page=f'p-{r["page"]:04d}', line=str(li - 1), **{'from': ha.strip().split(' ')[-1] + '-'}, to=hb.strip().split(' ')[-1] + '-', source=f'OCR-TABLE {r["chunk"]} (the head of the split word, same row)')
                    pat.append(q); new.append(q)
            continue
    if r['multi'] or ' / ' in a or '…' in a: skipped.append((r, 'multi-part')); continue
    if b_ in NOREAD:
        pr_ = a.strip(); t_ = cur(r['page'], r['line'])
        if r['kind'] == 'stray' and len(pr_) >= 3 and t_.count(pr_) == 1 and not (len(pr_.split(' ')[0]) == 1 and pr_.split(' ')[0] in 'ΑΒΓΔABCD'):
            q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': pr_ + ' ' if t_.startswith(pr_ + ' ') else pr_}, to='',
                     source=f'OCR-TABLE {r["chunk"]} kind=stray (translator reading, not plate-checked): junk fragment removed: {r["why"][:60]}')
            pat.append(q); new.append(q); continue
        if r['kind'] == 'stray' and len(pr_) <= 2 and pr_ not in ('Α', 'Β', 'Γ', 'Δ', 'A', 'B', 'C', 'D') and len(re.findall(r'(?<!\S)' + re.escape(pr_) + r'(?!\S)', t_)) == 1:
            m_ = re.search(r'(?<!\S)' + re.escape(pr_) + r'(?!\S)', t_)
            fr_ = (' ' + pr_) if m_.start() > 0 and t_[m_.start() - 1] == ' ' else (pr_ + ' ')
            q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': fr_}, to='',
                     source=f'OCR-TABLE {r["chunk"]} kind=stray (translator reading, not plate-checked): lone mark removed: {r["why"][:60]}')
            pat.append(q); new.append(q); continue
        skipped.append((r, 'no reading')); continue
    t = cur(r['page'], r['line'])
    a2 = nfc(CALL.sub('', a))
    if nfc(a) not in nfc(t) and a2 not in nfc(t):
        if nfc(b_) in nfc(t) or nfc(CALL.sub('', b_)) in nfc(t): continue                  # already done (kt-apply or a hand patch)
        skipped.append((r, 'printed form not in the (stripped, patched) line: ' + t[:60])); continue
    use = a if nfc(a) in nfc(t) else a2
    if CLIP and nfc(t).startswith(nfc(use)) and nfc(use) != nfc(t):          # a fill at the (clipped) line opening: anchor it on the line's start (first occurrence)
        ctx_ = t[len(use):len(use) + 10]
        a_full, b_full = use + ctx_, (CALL.sub('', b_) if use == a2 else b_) + ctx_
        q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': a_full}, to=b_full,
                 source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} COL. {2 * r["page"] - 7 + (1 if r["page"] % 2 else 0)} (our scan clips the left margin: this text is supplied from the myriobiblos transcription and the facing Latin, NOT read at the plate): {r["why"][:60]}')
        pat.append(q); new.append(q); nclip += 1; continue
    q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': use, 'to': CALL.sub('', b_) if use == a2 else b_},
             source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} (translator reading, not plate-checked): {r["why"][:70]}')
    pat.append(q); new.append(q); nclip += 1 if CLIP else 0
for q in pat:
    if 'ΕΡΩΤΗΣΙΣ ' in q['to'] and 'ΕΡΩΤΗΣΙΣ Αʹ.' not in q['to']: q['to'] = q['to'].replace('ΕΡΩΤΗΣΙΣ ', 'ΕΡΩΤ. ')      # the plate prints «ΕΡΩΤ.» for every question but the first
with open(pf, 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for q in pat: o.write('\t'.join([q['page'], q['line'], q['from'], q['to'], q['source']]) + '\n')
print('patches', len(pat), '(strips', len(STRIP_ONLY), '| hand', nhand - len(STRIP_ONLY), '| table', len(pat) - nhand, ', of them col. 1181 line openings', nclip, ') | skipped', len(skipped))
for r, why in skipped: print('  SKIP', r['chunk'], r['page'], r['line'], r['kind'], repr(r['printed'][:30]), '->', repr(r['reading'][:30]), '|', why)

# ---- BREAKS (after patches, so the lines are the patched ones) ----
# The title block (3 paragraphs: «ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ», «ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ …», «ΕΡΜΗΝΕΙΑ ΣΥΝΤΟΜΟΣ»), then Migne's paragraphs, matched BY SEQUENCE to the English's paragraphs
# (every chunk's first line opens a paragraph by itself: od-002..006 open inside a paragraph begun in the chunk before); the five lemma blocks of the Prayer (no lemma heads on the plate: the lemma is the
# first words of its paragraph, a paragraph of its own); then ΣΧΟΛΙΑ and its eight scholia (one paragraph each). Paragraph starts are PLACED BY HAND from the English (Kraken keeps no indentation).
HAND_BREAKS = [
 (439, 25, 'title'), (439, 27, 'para'), (439, 28, 'para'), (439, 29, 'para'), (440, 29, 'para'), (440, 51, 'para'), (441, 38, 'para'), (442, 1, 'para'), (442, 12, 'para'), (442, 34, 'para'), (442, 41, 'para'),     # od-001: title, prologue (4), the mysteries
 (443, 15, 'para'), (443, 27, 'para'), (444, 3, 'para'), (444, 24, 'para'), (445, 2, 'para'), (445, 10, 'para'), (445, 12, 'para'), (445, 40, 'para'),                                                       # od-002 (the first paragraph opens the chunk; 445.10 = the lemma «Πάτερ ἡμῶν …»)
 (446, 5, 'para'), (446, 17, 'para'), (446, 44, 'para'), (447, 23, 'para'), (447, 54, 'para'), (448, 45, 'para'),                                                                                          # od-003
 (449, 3, 'para'), (451, 1, 'para'), (451, 10, 'para'), (451, 12, 'para'), (451, 33, 'para'),                                                                                                              # od-004 (451.10 = the lemma «Γενηθήτω τὸ θέλημά σου …»)
 (452, 10, 'para'), (452, 12, 'para'), (452, 24, 'para'), (452, 33, 'para'), (453, 5, 'para'), (453, 20, 'para'), (453, 49, 'para'), (453, 51, 'para'),                                                    # od-005 (452.10 = the lemma «Τὸν ἄρτον …», 453.49 = «Καὶ ἄφες ἡμῖν …»)
 (455, 22, 'para'), (455, 24, 'para'), (455, 41, 'para'), (456, 23, 'para'), (456, 54, 'para'), (457, 19, 'para'), (457, 43, 'para'),                                                                     # od-006 (455.22 = the lemma «Καὶ μὴ εἰσενέγκῃς …»)
 (458, 5, 'para'), (458, 6, 'para'), (458, 7, 'para'), (458, 13, 'para'), (458, 19, 'para'), (458, 23, 'para'), (458, 25, 'para'), (458, 27, 'para'), (458, 32, 'para')]                                     # ΣΧΟΛΙΑ, scholia 1-8
breaks = {(p, i): c for p, i, c in HAND_BREAKS}
for k in breaks:
    assert k in inrange and k not in drops, k
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for (p, i), c in sorted(breaks.items()): o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')
from collections import Counter
print('breaks', len(breaks), Counter(breaks.values()), '| hand-placed: all (', len(HAND_BREAKS), ')')
if os.environ.get('OD_DUMP'):
    with open(os.environ['OD_DUMP'], 'w') as o:
        for (p, i), c in sorted(inrange.items()):
            if (p, i) in drops: continue
            o.write(f'{p}.{i:02d}\t{cur(p, i)}\n')
