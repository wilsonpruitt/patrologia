#!/usr/bin/env python3
"""Maximus, *Liber asceticus* (la-001..006, all Greek; adapted from od-tables.py 2026-11-28): build the verify/ tables kt-to-site needs.
Run AFTER   MP_STRICT=1 MP_WORK=maximus-liber-asceticus MP_DJVU=raw/pg090/090_djvu.xml MP_CMAP=data/pg-column-maps/pg090.json MP_BYCLASS=1 \\
            MP_RANGES=459-472,483-492 python3 scripts/mp-bands.py
Writes translate/maximus-liber-asceticus/verify/: GREEK-DROPS.tsv, GREEK-BREAKS.tsv (title block + Migne's paragraphs + the SCHOLIA), GREEK-BANDS.tsv (mp-bands' fit, with BAND_OVERRIDE),
GREEK-PATCHES.tsv (rebuilt from the hand patches below + the OCR-table rows of kind stray/space/heading + the CLIPPED pages' line-opening fills: the INK-BLOTTED columns p0459, p0484, p0486, p0488, p0490, p0491). Run from ~/patrologia."""
import csv, json, re, os, unicodedata as ud, glob
T = 'translate/maximus-liber-asceticus'; K = 'raw/kraken/maximus-liber-asceticus/checked/'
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
for f in sorted(glob.glob(f'{T}/la-0[0-9][0-9].en.md')):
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
for pg_ in ('p-0460', 'p-0488'):      # mp-bands found no A on these two pages: the A stands glued to line 1 (table rows «τὰςΑ», «πά-Α», kind stray) -> band A at line 1 like every other page of the work (the gap after is unchanged)
    if not any(l_ == 1 for l_, _ in BAND_SET.get(pg_, [])): BAND_OVERRIDE[pg_] = [[1, 'A']] + BAND_SET[pg_]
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
 # the title block: the plate prints «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ / ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ / ΛΟΓΟΣ ΑΣΚΗΤΙΚΟΣ / Κατὰ πεῦσιν καὶ ἀπόκρισιν.» (read on the plate 2026-11-28; Kraken lost the three capital lines and mangled the italic line, whose «όκ» is under an ink streak)
 (459, 1, 'Κατὰ πεῦσιν καὶ ἀπὸν ς τιν.', 'ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ¶ΛΟΓΟΣ ΑΣΚΗΤΙΚΟΣ¶Κατὰ πεῦσιν καὶ ἀπόκρισιν.', 'title lines lost/mangled by Kraken; plate read: ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ / ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ / ΛΟΓΟΣ ΑΣΚΗΤΙΚΟΣ / Κατὰ πεῦσιν καὶ ἀπό[ink streak]ρισιν.'),
 # Migne's brackets, siglum as the plate prints it (plate seen 2026-11-28 for each of these; the p0459.28 end is under the blot)
 (459, 28, '[Fr. ἡμῖν ἐχαρίσατο]', '[Fr. alterque M. ἡμῖν ἐχαρίσατο]', 'bracket as the image-check readers read it: «[Fr. alterque M. ἡμῖν ἐχαρίσατ-…» (its end under the ink blot: the close supplied)'),
 (459, 30, 'θανάτῳ κατὰ', 'θανάτῳ καταρ-', 'col. 912 line END under the ink blot: καταρ-|γήσας (translator fill: sense and the Latin; NOT read at the plate)'),
 (461, 6, '[Al.', '[All.', 'siglum as the plate prints it («[All.» in Latin italic)'),
 (461, 48, '[ἅπτε-', '[alt. ἅπτε-', 'siglum as the plate prints it: [alt. ἅπτε-|σθαι]'),
 (461, 53, '[al. τὴν', '[ἄλλ. τὴν', 'siglum as the plate prints it: Greek «ἄλλ.» (coordinator and plate)'),
 (463, 15, 'al. γεννηθεὶς]', 'alterque M. γεννηθεὶς]', 'siglum as the plate prints it: [Fr. | alterque M. γεννηθεὶς]'),
 (463, 35, '[αι. κατ-', '[al. κατ-', 'kt-apply NOT FOUND: siglum as the plate prints it: [al. κατ-|άγει. Fr. κατῆγε]'),
 (463, 36, 'Fv. κατῆγε]', 'Fr. κατῆγε]', 'siglum as the plate prints it (Kraken: Fv.)'),
 (463, 39, '[τὸν διάβολον]', '[al. τὸν διάβολον]', 'siglum as the plate prints it'),
 (464, 46, '[Fr. M. N.', '[Fr. al. M. Nob.', 'siglum as the plate prints it'),
 (465, 27, '[Al. καὶ', '[al. καὶ', 'siglum as the plate prints it'),
 (465, 27, 'νική--', 'νική-', 'doubled hyphen'),
 (465, 38, 'οὐκ [οὐ γὰρ]', 'οὐχ [al. οὐ γὰρ]', 'plate prints «ὅτι οὐχ [al. οὐ γὰρ] οἴδασι»'),
 (466, 19, '[M. συχνὴ]', '[Fr. alterque M. συχνὴ]', 'siglum as the plate prints it'),
 (466, 33, ' [al.() εὕροι]', ' [al.', 'plate: «ἀφῇς [al. | εὕροι].» (the line ends at «[al.»; Kraken doubled the bracket)'),
 (466, 43, 'ἑτοίμῳ]', 'ἑτοίμῳ', 'stray column-rule bracket at the line end'),
 (467, 24, '[πιστῶν]ἐκδιηγήσεται', '[Sixt. πιστῶν, fidelium] ἐκδιηγήσεται', 'bracket as the plate prints it'),
 (467, 33, '[Fr. πλημμελημάτων]', '[al. πλημμελημάτων]', 'siglum as the plate prints it (translator: «Fr.»)'),
 (468, 12, '[r. μὴ ἐᾷν ἐν τῷ]', '[Fr. μὴ ἐᾷν ἐν τῷ]', 'siglum as the plate prints it (Kraken: «r.»)'),
 (468, 19, '[ἄλογον-', '[ἄλογον fort. leg. Nobil. quod amen-', 'bracket as the plate prints it: «[ἄλογον fort. leg. Nobil. quod amen-|tem reddit]» (two Latin-italic runs Kraken lost)'),
 (468, 20, 'μίξιν.', 'tem reddit] μίξιν.', 'the close of the bracket above, as the plate prints it'),
 (468, 35, '[τῷ Θεῷ]', '[al. τῷ Θεῷ]', 'siglum as the plate prints it'),
 (469, 19, '[διηνεκῶς καὶ ἀδιαλ.]', '[al. διηνεκῶς καὶ ἀδιαλ.]', 'siglum as the plate prints it'),
 (470, 11, '[… ἐν συνεδρίῳ αὐτῶν παιζ.]', '[Sixt. συνεδρίῳ αὐτῶν παιζ.]', 'bracket as the plate prints it (no ἐν)'),
 (484, 28, 'πβελιν· Ὁρῶν', 'πάλιν· Ὁρῶν', 'kt-apply NOT FOUND: plate «πάλιν· Ὁρῶν» (raised point, capital; the alpha under a blot)'),
 (486, 28, '[Fr. ἀνομήματα]ἡμῶν', '[Fr. alterque M. ἀνομήματα] ἡμῶν', 'siglum as the plate prints it; lost space'),
 (487, 28, '[Fr. ὡς ἀληθῶς.]', '[al. ὡς ἀληθῶς.', 'siglum as the plate prints it: [al. ὡς ἀληθῶς. | Sic et Fr.]'),
 (487, 29, 'ιr.]', 'Sic et Fr.]', 'the close of the bracket above, as the plate prints it'),
 (488, 46, 'Εώρακας ὡς κατενύγη. Ενεἶδες ὅτι]', 'Ἑώρακας ὡς κατενύγη. Fr. εἶδες ὅτι]', 'kt-apply NOT FOUND: bracket as the plate prints it: [Six. | Ἑώρακας ὡς κατενύγη. Fr. εἶδες ὅτι]'),
 (489, 47, 'οὐ παρόψει', 'οὐ παρόψει [Fr. οὐχ ὑπερόψει].', 'bracket as the plate prints it (Kraken lost it)'),
 # blotted line ENDS/OPENINGS that run across a line break (the table rows with « / »): the translator's fill, NOT read at the plate
 (486, 16, 'καὶ Πατριάρχας', 'ρας καὶ Πατριάρχας', 'col. 945 line opening under the ink blot: Πατέ-ρας (translator fill; NOT read at the plate)'),
 (486, 20, 'περ-', 'περι-', 'col. 945 blotted: περι-|έπεις (translator fill, doubt; NOT read at the plate)'),
 (486, 21, 'πεῇ.', 'έπεις.', 'col. 945 blotted: περι-|έπεις (translator fill, doubt; NOT read at the plate)'),
 (490, 16, 'Κυ-', 'Κύ-', 'col. 953 line END blotted: Κύ-|ριος (translator fill; NOT read at the plate)'),
 (490, 17, 'ρυος', 'ριος', 'col. 953 line opening blotted: Κύ-|ριος (translator fill; NOT read at the plate)'),
 (490, 23, 'ἕδω-', 'ἔδω-', 'col. 953 line END blotted: ἔδω-|κεν (translator fill; NOT read at the plate)'),
 (490, 24, 'κεὶν', 'κεν', 'col. 953 line opening blotted: ἔδω-|κεν (translator fill; NOT read at the plate)'),
 (491, 39, 'ἕξω-', 'ἕξο-', 'col. 956 line END blotted: ἕξο-|μεν (translator fill, doubt: the vowel is under the blot; NOT read at the plate)'),
]

for p_, i_, a_, b_, why_ in MANUAL:
    t_ = cur(p_, i_)
    if a_ in t_:
        if t_.count(a_) > 1: print('  MANUAL ambiguous (first occurrence taken)', p_, i_, repr(a_))
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='HAND (coordinator/plate or table, not a table row): ' + why_); pat.append(q); new.append(q)
    elif b_ and b_ in t_: print('  MANUAL already applied', p_, i_, repr(a_))
    else: print('  MANUAL NOT APPLICABLE', p_, i_, repr(a_), '|', repr(t_[:70]))
nhand = len(pat); nclip = 0
SKIP_ROWS = {(459, 1)}      # rows replaced by the hand patches above (the bracket-sigla / scholia-key / bracket rows); (442, 2) multi row is a hand patch too
CLIPPAGES = (459, 484, 486, 488, 490, 491)      # cols. 912, 941, 945, 949, 953, 956: INK BLOTS in our only scan hide line ends (912, 956) or line openings; the translators supplied the hidden letters (sense, LXX, facing Latin), NOT read at the plate
colof = lambda p: (2 * p - 7 if p <= 472 else 2 * p - 27) + (1 if p % 2 else 0)
ICV = {}                    # image-check verdicts by (tag, printed): a row the plate settled (R applied by kt-apply, M Migne's print error, P printed kept) or a non-blot '?' is NOT a blotted fill
for r_ in csv.DictReader(open(f'{T}/IMAGE-CHECK.tsv'), delimiter='\t'): ICV[(r_['tag'], nfc(r_['printed']))] = (r_['verdict'], r_['comment'])
def blotfill(r):
    v = ICV.get((f'p{r["page"]:04d}.{r["line"]:02d}', nfc(r['printed'])))
    return v is None or (v[0] == '?' and 'blot' in v[1].lower())
for r in rows:
    if (r['page'], r['line']) in SKIP_ROWS or (r['page'], r['printed']) in {(460, '[πάσας'), (460, 'δύναται]')}: continue   # p0460.25–28: Migne's own bracket round a doubled stretch (plate seen): kept      # the two bracket rows of p0444.19 are the hand patches above
    CLIP = r['page'] in CLIPPAGES and r['kind'] in ('ocr', 'doubt') and '(kept)' not in r['reading'] and not r['reading'].startswith('[?]') and r['printed'] != r['reading'] and not r['reading'].startswith('(') and blotfill(r)
    if (r['kind'] not in ('stray', 'space', 'heading') and not CLIP) or (r['page'], r['line']) not in inrange or (r['page'], r['line']) in drops: continue
    a, b_ = r['printed'], r['reading']
    if r['kind'] == 'stray' and nfc(CALL.sub('', a)) == nfc(b_): continue          # a note call and nothing else: stripped by pattern
    if CLIP and ' / ' not in a and '-' in a and '-' in b_ and a.split('-', 1)[1].strip() and (r['page'], r['last']) in inrange:       # hyphen join: «ἀν-κατὰ» -> «ἀν-θρώποις κατὰ»: the tail opens line `last`
        ha, ta = a.split('-', 1); hb, tb = b_.split('-', 1); li = r['last']; t_ = cur(r['page'], li)
        if nfc(t_).startswith(nfc(ta.strip())) and nfc(ta.strip()) != nfc(tb.strip()):
            n_ = len(ta.strip()); ctx_ = t_[n_:n_ + 10]
            q = dict(page=f'p-{r["page"]:04d}', line=str(li), **{'from': t_[:n_] + ctx_}, to=tb.strip() + ctx_,
                     source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} COL. {colof(r["page"])} (ink-blotted in our scan: the hidden letters are supplied by the translator from the sense, the Septuagint and the facing Latin, NOT read at the plate): {r["why"][:60]}')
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
                 source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} COL. {colof(r["page"])} (ink-blotted in our scan: the hidden letters are supplied by the translator from the sense, the Septuagint and the facing Latin, NOT read at the plate): {r["why"][:60]}')
        pat.append(q); new.append(q); nclip += 1; continue
    q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': use, 'to': CALL.sub('', b_) if use == a2 else b_},
             source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} (translator reading, not plate-checked): {r["why"][:70]}')
    pat.append(q); new.append(q); nclip += 1 if CLIP else 0
POST = [
 (484, 22, 'ων, ἔλεγεν', 'νύων, ἔλεγεν', 'col. 941 line opening under the ink blot: μη-νύων (translator fill; NOT read at the plate)'),
 (484, 39, ' [μάταιον θυμίαμα,] βδέλυ-', ' [Sixt. μάταιον θυμίαμα, non satis apte], βδέλυ-', 'bracket as the plate prints it'),
 (486, 18, 'ἐγκαταλείπῃς', 'ἐγκαταλ[ε]ίπῃς', 'the plate prints a lone bracketed ε: ἐγκαταλ[ε]ίπῃς (ENGLISH-FIXES §A)'),
 (488, 45, 'Ἰδὲ ὅτι', 'Ἰδὲ ὅτι [al. πῶς] ἐνετράπη [Six.', 'bracket as the plate prints it: «ὅτι [al. πῶς] ἐνετράπη [Six. | Ἑώρακας …» (Kraken lost this run of the line)'),
]
for p_, i_, a_, b_, why_ in POST:
    t_ = cur(p_, i_)
    if a_ in t_:
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='HAND (plate seen, applied after the table rows): ' + why_); pat.append(q); new.append(q)
    else: print('  POST NOT APPLICABLE', p_, i_, repr(a_), '|', repr(t_[:70]))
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
 (459, 1, 'title'), (459, 2, 'para'), (459, 3, 'para'), (460, 4, 'para'), (460, 24, 'para'), (460, 43, 'para'),
 (460, 51, 'para'), (461, 22, 'para'), (461, 43, 'para'), (462, 15, 'para'), (462, 47, 'para'), (463, 1, 'para'),
 (463, 9, 'para'), (463, 40, 'para'), (464, 3, 'para'), (464, 25, 'para'), (464, 38, 'para'), (465, 1, 'para'),
 (465, 32, 'para'), (465, 50, 'para'), (466, 14, 'para'), (466, 47, 'para'), (467, 1, 'para'), (467, 5, 'para'),
 (467, 16, 'para'), (467, 26, 'para'), (468, 4, 'para'), (468, 26, 'para'), (468, 42, 'para'), (469, 18, 'para'),
 (469, 30, 'para'), (470, 39, 'para'), (470, 49, 'para'), (471, 1, 'para'), (471, 14, 'para'), (471, 32, 'para'),
 (471, 53, 'para'), (472, 42, 'para'), (483, 10, 'para'), (483, 47, 'para'), (484, 1, 'para'), (484, 21, 'para'),
 (484, 50, 'para'), (486, 55, 'para'), (487, 27, 'para'), (487, 44, 'para'), (488, 1, 'para'), (489, 1, 'para'),
 (490, 9, 'para'), (490, 27, 'para'), (490, 52, 'para'), (491, 14, 'para'), (491, 47, 'para'), (491, 48, 'para'),
 (491, 50, 'para'), (492, 14, 'para'),
]
breaks = {(p, i): c for p, i, c in HAND_BREAKS}
for k in breaks:
    assert k in inrange and k not in drops, k
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for (p, i), c in sorted(breaks.items()): o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')
from collections import Counter
print('breaks', len(breaks), Counter(breaks.values()), '| hand-placed: all (', len(HAND_BREAKS), ')')
if os.environ.get('LA_DUMP'):
    with open(os.environ['LA_DUMP'], 'w') as o:
        for (p, i), c in sorted(inrange.items()):
            if (p, i) in drops: continue
            o.write(f'{p}.{i:02d}\t{cur(p, i)}\n')
