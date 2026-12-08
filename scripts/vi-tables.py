#!/usr/bin/env python3
"""Maximus, *Vita* (vi-001..006; copied from ac-tables.py 2026-12-07); the lines below say Acta where untouched. Original: Maximus, *Acta* (ac-001..011 Greek; ac-012..019 + ac-015b Latin-only, which this script does not touch; copied from ct-tables.py 2026-12-07): build the verify/ tables kt-to-site needs.
Run AFTER   MP_STRICT=1 MP_WORK=maximus-acta MP_DJVU=raw/pg090/090_djvu.xml MP_CMAP=data/pg-column-maps/pg090.json MP_BYCLASS=1 \\
            MP_RANGES=58-114 python3 scripts/mp-bands.py
Writes translate/maximus-acta/verify/: GREEK-DROPS.tsv, GREEK-BREAKS.tsv (title block + Migne's paragraphs + the SCHOLIA), GREEK-BANDS.tsv (mp-bands' fit, with BAND_OVERRIDE),
GREEK-PATCHES.tsv (rebuilt from the hand patches below + the OCR-table rows of kind stray/space/heading + the CLIPPED pages' line-opening fills: the INK-BLOTTED columns p0459, p0484, p0486, p0488, p0490, p0491). Run from ~/patrologia."""
import csv, json, re, os, unicodedata as ud, glob
T = 'translate/maximus-vita'; K = 'raw/kraken/maximus-vita/checked/'
nfc = lambda s: ud.normalize('NFC', s)
NOREAD = ('—', '-', '', '(omit)', '(delete)', '(none)', '(nothing)', '(not text)')   # Mystagogia tables write (none)
def page_lines(p):
    f = f'{K}p-{p:04d}.txt'
    return open(f).read().split('\n') if os.path.exists(f) else None
chunks = []
for r in csv.DictReader(open(f'{T}/CHUNKS.tsv'), delimiter='\t'):
    if not re.match(r'p-(\d+):(\d+)$', r['first']): continue                # the Latin-only chunks carry p-0070:L.01: not Greek, not here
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
for f in sorted(glob.glob(f'{T}/vi-00[0-9].en.md')):
    cid = os.path.basename(f)[:6]
    if cid not in {c_[0] for c_ in chunks}: continue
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
UNDROP = set()
EXTRA_DROPS_ADD = {}
MANUAL = []
exec(open('scripts/vi-manual.py').read())
for k_, w_ in EXTRA_DROPS_ADD.items(): drops[k_] = 'hand: ' + w_
for k_ in UNDROP: drops.pop(k_, None)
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
for pg_ in ():      # mp-bands found no A on these two pages: the A stands glued to line 1 (table rows «τὰςΑ», «πά-Α», kind stray) -> band A at line 1 like every other page of the work (the gap after is unchanged)
    if not any(l_ == 1 for l_, _ in BAND_SET.get(pg_, [])): BAND_OVERRIDE[pg_] = [[1, 'A']] + BAND_SET[pg_]
BAND_OVERRIDE.update({'p-0037': [[4, 'A'], [19, 'B'], [34, 'C']], 'p-0041': [[1, 'A'], [15, 'B'], [28, 'C'], [43, 'D']], 'p-0045': [[1, 'A'], [16, 'B'], [29, 'C'], [44, 'D']], 'p-0047': [[1, 'A'], [14, 'B'], [29, 'C'], [45, 'D']],
                      'p-0049': [[1, 'A'], [13, 'B'], [27, 'C'], [38, 'D']], 'p-0051': [[1, 'A'], [16, 'B'], [26, 'C'], [39, 'D']]})   # plate seen (gutter letters) where mp-bands' fit missed or misplaced one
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
MANUAL = []
exec(open('scripts/vi-manual.py').read())   # hand patches (plate / tables), see that file

for p_, i_, a_, b_, why_ in MANUAL:
    t_ = cur(p_, i_)
    if a_ == '*': a_ = t_            # whole-line replacement from the second copy (p39)
    if a_ in t_:
        if t_.count(a_) > 1: print('  MANUAL ambiguous (first occurrence taken)', p_, i_, repr(a_))
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='HAND (coordinator/plate or table, not a table row): ' + why_); pat.append(q); new.append(q)
    elif b_ and b_ in t_: print('  MANUAL already applied', p_, i_, repr(a_))
    else: print('  MANUAL NOT APPLICABLE', p_, i_, repr(a_), '|', repr(t_[:70]))
nhand = len(pat); nclip = 0
SKIP_ROWS = {(55, 4)}   # p0055.04: plate prints «μεταβραχὺ» as one word, no accent on μετα: the table's «μετὰ βραχὺ» changes a letter without the plate: left printed (R7 build, plate seen)
SKIP_ROWS |= set()
_SKIP_OLD = {(72, 36)}   # BLIND-FIXES 11 (2026-12-07): the rows whose reading holds the translator's «…» shorthand (p0069.1, p0072.55) or changes a real word's letters/accents without the plate (p0095.1, p0107.1, p0082.4, p0068.40, p0106.37): replaced by the plate-read hand patches in ac-manual.py (or left as printed)
CLIPPAGES = ()   # set below from IMAGE-CHECK.tsv (every page with a ?:blotted_scan / ?:clipped_scan verdict)      # cols. 912, 941, 945, 949, 953, 956: INK BLOTS in our only scan hide line ends (912, 956) or line openings; the translators supplied the hidden letters (sense, LXX, facing Latin), NOT read at the plate
colof = lambda p: 2 * p - 7 + (1 if p % 2 else 0)
ICV = {}                    # image-check verdicts by (tag, printed): a row the plate settled (R applied by kt-apply, M Migne's print error, P printed kept) or a non-blot '?' is NOT a blotted fill
for r_ in csv.DictReader(open(f'{T}/IMAGE-CHECK.tsv'), delimiter='\t'): ICV[(r_['tag'], nfc(r_['printed']))] = (r_['verdict'], r_['comment'])
CLIPCOLS_PAGES = (582,)      # CLIPPED left margin (cols 977, 1001, 1005, 1033); every other page below is BLOTTED
# DERIVED from IMAGE-CHECK.tsv: every page with a ?:blotted_scan / ?:clipped_scan verdict
CLIPPAGES = ()   # Vita: p37 (clipped) and p39 (smeared) are patched by hand from the second copy; no table-clip fills
print('CLIPPAGES (blotted + clipped, derived):', CLIPPAGES)
def blotfill(r):
    v = ICV.get((f'p{r["page"]:04d}.{r["line"]:02d}', nfc(r['printed']))) or ICV.get((f'p{r["page"]:04d}.{r["line"]:02d}–{r["last"]:02d}', nfc(r['printed'])))
    return v is None or (v[0] == '?' and ('blot' in v[1].lower() or 'clipped scan' in v[1].lower()))
for r in rows:
    if (r['page'], r['line']) in SKIP_ROWS or (r['kind'] in ('stray', 'space', 'heading') and '…' in r['reading']): continue   # a «…» in a reading is the translator's shorthand, never text   # p0460.25–28: Migne's own bracket round a doubled stretch (plate seen): kept      # the two bracket rows of p0444.19 are the hand patches above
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

# ---- AUTO: kt-apply NOT FOUND rows whose verdict is R (backticks in the sheet cell defeated its matcher): apply to the (patched) line if the form occurs exactly once ----
AUTO_LEFT = []
for r_ in csv.DictReader(open(f'{T}/verify/APPLIED.tsv'), delimiter='\t'):
    if r_['status'] != 'NOT FOUND': continue
    v_ = ICV.get((r_['tag'], nfc(r_['from'])))
    if r_['to'] == 'same' or '…' in r_['to'] or '…' in r_['from']: continue        # «same» = the reader's note that the printed words stand (p0072.36): nothing to apply
    if v_ is None or v_[0] != 'R': AUTO_LEFT.append((r_['tag'], r_['from'], r_['to'], v_[0] if v_ else 'noverdict')); continue
    _m = re.match(r'p(\d{4})\.(\d+)$', r_['tag'])
    if not _m: AUTO_LEFT.append((r_['tag'], r_['from'], r_['to'], 'R: multi-line tag (hand patch)')); continue
    p_, i_ = int(_m.group(1)), int(_m.group(2))
    if (p_, i_) not in inrange or (p_, i_) in drops: continue
    a_ = r_['from'].strip('`'); b_ = r_['to'].strip('`'); t_ = cur(p_, i_)
    if nfc(b_) in nfc(t_) and nfc(a_) not in nfc(t_): continue
    if nfc(t_).count(nfc(a_)) == 1:
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='image-check R (kt-apply NOT FOUND, applied here): ' + r_['tag']); pat.append(q); new.append(q)
    else: AUTO_LEFT.append((r_['tag'], a_, b_, 'R: occurs %d times in line' % nfc(t_).count(nfc(a_))))
for x_ in AUTO_LEFT: print('  AUTO LEFT', x_)
POST = []
POST = []

for p_, i_, a_, b_, why_ in POST:
    t_ = cur(p_, i_)
    if a_ in t_:
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='HAND (plate seen, applied after the table rows): ' + why_); pat.append(q); new.append(q)
    else: print('  POST NOT APPLICABLE', p_, i_, repr(a_), '|', repr(t_[:70]))
pass
with open(pf, 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for q in pat: o.write('\t'.join([q['page'], q['line'], q['from'], q['to'], q['source']]) + '\n')
print('patches', len(pat), '(strips', len(STRIP_ONLY), '| hand', nhand - len(STRIP_ONLY), '| table', len(pat) - nhand, ', of them col. 1181 line openings', nclip, ') | skipped', len(skipped))
for r, why in skipped: print('  SKIP', r['chunk'], r['page'], r['line'], r['kind'], repr(r['printed'][:30]), '->', repr(r['reading'][:30]), '|', why)


# ---- BREAKS (after patches, so the lines are the patched ones) ----
# The title block (3 paragraphs: «ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ», «ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ …», «ΕΡΜΗΝΕΙΑ ΣΥΝΤΟΜΟΣ»), then Migne's paragraphs, matched BY SEQUENCE to the English's paragraphs
# (every chunk's first line opens a paragraph by itself: od-002..006 open inside a paragraph begun in the chunk before); the five lemma blocks of the Prayer (no lemma heads on the plate: the lemma is the
# first words of its paragraph, a paragraph of its own); then ΣΧΟΛΙΑ and its eight scholia (one paragraph each). Paragraph starts are PLACED BY HAND from the English (Kraken keeps no indentation).
HAND_BREAKS = []
exec(open('scripts/vi-breaks.py').read())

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
# ---- GREEK-CALLS.tsv: the note calls (Combefis's raised marks) the OCR tables logged as stray on the Greek lines (or the hand patches record as such), stripped from the Greek and listed here ----
with open(f'{T}/verify/GREEK-CALLS.tsv', 'w') as o:
    o.write('page\tline\tprinted\tread as\twhy\n'); ncall = 0
    for r in rows:
        if r['kind'] == 'stray' and re.search(r'call|parenthesis|Scripture', r['why'], re.I) and (r['page'], r['line']) in inrange:
            o.write(f"p-{r['page']:04d}\t{r['line']}\t{r['printed']}\t{r['reading']}\t{r['why']}\n"); ncall += 1
    for p_, i_, a_, b_, why_ in MANUAL:
        if 'note call' in why_: o.write(f'p-{p_:04d}\t{i_}\t{a_}\t{b_}\t{why_}\n'); ncall += 1
print('Greek note calls recorded', ncall)
