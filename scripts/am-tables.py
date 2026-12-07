#!/usr/bin/env python3
"""Maximus, *Ambigua* (am-001..047, all Greek; adapted from tq-tables.py 2026-12-07): build the verify/ tables kt-to-site needs.
Run AFTER (and then copy verify/GREEK-BANDS.tsv to verify/GREEK-BANDS.mp.tsv: this script reads the .mp copy and writes GREEK-BANDS.tsv, so it is re-runnable)   MP_STRICT=1 MP_WORK=maximus-ambigua MP_DJVU=raw/pg091/091_djvu.xml MP_CMAP=data/pg-column-maps/pg091.json MP_BYCLASS=1 \\
            MP_RANGES=564-771 python3 scripts/mp-bands.py
Writes translate/maximus-ambigua/verify/: GREEK-DROPS.tsv, GREEK-BREAKS.tsv, GREEK-BANDS.tsv, and GREEK-PATCHES.tsv = GREEK-PATCHES.base.tsv (the 226 rows supplied by the
patcher: NEVER edited here, copied first) + the rows this script derives from the translators' OCR tables (kinds stray / space, and the `?:blotted` fills).
Run from ~/patrologia."""
import csv, json, re, os, unicodedata as ud, glob, sys
T = 'translate/maximus-ambigua'; K = 'raw/kraken/maximus-ambigua/checked/'
nfc = lambda s: ud.normalize('NFC', s)
NOREAD = ('—', '-', '', '(omit)', '(delete)', '(none)', '(nothing)', '(not text)')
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
        if ls is None: continue
        for i in range((fl if p == fp else 1), (ll if p == lp else len(ls)) + 1): inrange[(p, i)] = c
def line(p, i): return page_lines(p)[i - 1].strip()

# ---- OCR-table rows ----
rows = []
for f in sorted(glob.glob(f'{T}/am-0[0-9][0-9].en.md')):
    cid = os.path.basename(f)[:6]
    for l in open(f):
        m = re.match(r'\| (p\d{4})\.(\d+)([-–]\d+| / [^|]*?)? \| (.*?) \| (.*?) \| (\w+) \| (\w+) \| ?(.*?) ?\|$', l.rstrip('\n'))
        if m: rows.append(dict(chunk=cid, page=int(m.group(1)[1:]), line=int(m.group(2)), last=(int(m.group(3)[1:]) if m.group(3) and m.group(3)[0] in '-–' else int(m.group(2))), multi=bool(m.group(3)), printed=m.group(4).strip(),
                               reading=m.group(5).strip(), kind=m.group(7), why=m.group(8)))
for r in rows:
    for k_ in ('printed', 'reading'): r[k_] = r[k_].strip().strip('`').strip() if r[k_].strip().startswith('`') else r[k_]
print('OCR rows', len(rows))

# ---- hand lists (plate / structure): drops for lines the OCR tables did not name ----
EXTRA_DROPS = {}; SUPERSEDED_BASE = set()     # SUPERSEDED_BASE: (page, line, from, to) base rows a LATER base row on the same text subsumes (am-manual.py; reported)
exec(open('scripts/am-manual.py').read())

# ---- DROPS ----
drops = {}; NWL = []
for r in rows:
    if r['kind'] == 'stray' and r['reading'] in NOREAD and (r['page'], r['line']) in inrange and nfc(r['printed']).strip() == nfc(line(r['page'], r['line'])):
        drops[(r['page'], r['line'])] = 'not Greek text: ' + r['why'][:60]
    elif r['kind'] == 'stray' and r['reading'] in NOREAD and (r['page'], r['line']) in inrange and \
            any(re.sub(r'\s+', '', nfc(r['printed'])) == re.sub(r'\s+', '', nfc(' '.join(line(r['page'], r['line'] + d) for d in range(n)))) for n in (2, 3, 4)
                if all((r['page'], r['line'] + d) in inrange for d in range(n))):
        n_ = next(n for n in (2, 3, 4) if all((r['page'], r['line'] + d) in inrange for d in range(n)) and re.sub(r'\s+', '', nfc(r['printed'])) == re.sub(r'\s+', '', nfc(' '.join(line(r['page'], r['line'] + d) for d in range(n)))))
        for d in range(n_): drops[(r['page'], r['line'] + d)] = 'not Greek text (a foot note / leak over %d lines): ' % n_ + r['why'][:50]
    elif r['kind'] == 'stray' and r['reading'] in NOREAD:
        NWL.append((r['page'], r['line'], r['printed'][:40]))
for r_ in csv.DictReader(open(f'{T}/IMAGE-CHECK.tsv'), delimiter='\t'):      # the plate verdict R on a (delete) / (none) row whose printed form IS the whole line: a mark between lines (Merton pencil), not text
    m_ = re.match(r'p(\d{4})\.(\d+)$', r_['tag'])
    if m_ and r_['verdict'] == 'R' and r_['reading'].strip() in ('(delete)', '(none)', '(nothing)') and (int(m_.group(1)), int(m_.group(2))) in inrange \
            and nfc(r_['printed']).strip() == nfc(line(int(m_.group(1)), int(m_.group(2)))) and len(r_['printed'].strip()) > 1:
        drops[(int(m_.group(1)), int(m_.group(2)))] = 'image check R (delete): ' + r_['comment'][:50]
for k_, w_ in EXTRA_DROPS.items(): drops[k_] = 'hand: ' + w_
for k_ in list(drops):
    if k_ not in inrange: del drops[k_]
print('stray NOREAD rows that are not a whole line (junk fragments / band letters, handled below):', len(NWL))
with open(f'{T}/verify/GREEK-DROPS.tsv', 'w') as o:
    o.write('page\tline\ttext\twhy\n')
    for (p, i), w in sorted(drops.items()): o.write(f'p-{p:04d}\t{i}\t{line(p, i)}\t{w}\n')

# ---- BANDS ----
bands = list(csv.DictReader(open(f'{T}/verify/GREEK-BANDS.mp.tsv'), delimiter='\t'))
BK = {(b['page'], int(b['line'])): b for b in bands}
for (p, i) in list(drops):
    pg = f'p-{p:04d}'; b = BK.get((pg, i))
    if b:
        j = i + 1
        while (p, j) in drops: j += 1
        if BK.get((pg, j)) is None: b['line'] = str(j); BK[(pg, j)] = b
        del BK[(pg, i)]
bands = [b for b in bands if BK.get((b['page'], int(b['line']))) is b]
bands = [b for b in bands if (int(b['page'][2:]), int(b['line'])) in inrange]
bands.sort(key=lambda b: (b['page'], int(b['line'])))
LOOK = {'Α': 'A', 'Β': 'B', 'Γ': 'C', 'Δ': 'D', 'A': 'A', 'B': 'B', 'C': 'C', 'D': 'D'}
gen_n = 0
for r in rows:
    if r['kind'] != 'stray' or r['reading'] not in NOREAD or (r['page'], r['line']) not in inrange or (r['page'], r['line']) in drops: continue
    pr = r['printed'].strip()
    if pr.split(' ')[0] not in LOOK or len(pr.split(' ')[0]) != 1: continue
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
# generic rules for a band letter glued across a hyphenated break: (a) a line that opens with a capital band letter + lowercase Greek where the previous kept line ends in «-»; (b) a line that ends «-X», X a band letter
def prev_kept(p, i):
    j = i - 1
    while True:
        if j < 1:
            p, j = p - 1, len(page_lines(p - 1) or []) if page_lines(p - 1) else 0
            if j == 0: return None
            continue
        if (p, j) in drops or not page_lines(p)[j - 1].strip(): j -= 1; continue
        return (p, j)
gen2 = 0
for (p, i) in sorted(inrange):
    if (p, i) in drops: continue
    t = line(p, i); pg = f'p-{p:04d}'; b = BK.get((pg, i)); new_ = None; ch = None
    if b and b['strip_from']: continue
    pk = prev_kept(p, i)
    if re.match(r'^[ΑΒΓΔΣΟ][α-ωἀ-ῼ]', t) and pk and page_lines(pk[0])[pk[1] - 1].strip().endswith('-') and (pk[0], pk[1]) in inrange: ch, new_ = t[0], t[1:]
    elif re.search(r'-[ΑΒΓΔ]$', t): ch, new_ = t[-1], t[:-1]
    if new_ is None: continue
    if not b:
        b = dict(page=pg, line=str(i), letter=LOOK.get(ch, 'C'), how='glued across a hyphenated break (stripped)', strip_from='', strip_to=''); bands.append(b); BK[(pg, i)] = b
    b['strip_from'], b['strip_to'] = t, new_; gen2 += 1
print('glued band letters stripped across hyphenated breaks', gen2)
BAND_SET = {}
for b_ in bands: BAND_SET.setdefault(b_['page'], []).append([int(b_['line']), b_['letter']])
allstrips = {(b['page'], int(b['line'])): (b['strip_from'], b['strip_to']) for b in bands
             if b['strip_from'] and b['strip_from'] == line(int(b['page'][2:]), int(b['line']))}
bands = []
for pg_, lst_ in BAND_SET.items():
    for ln_, let_ in lst_:
        p_ = int(pg_[2:]); j_ = ln_
        while (p_, j_) in drops: j_ += 1
        if (p_, j_) not in inrange: continue
        sf_, st_ = allstrips.get((pg_, j_), ('', ''))
        bands.append(dict(page=pg_, line=str(j_), letter=let_, how='plate read 2026-11-22 (gutter letter, blob-located)', strip_from=sf_, strip_to=st_))
bands.sort(key=lambda b: (b['page'], int(b['line'])))
bandlines = {(b['page'], int(b['line'])) for b in bands}
STRIP_ONLY = {k: v for k, v in allstrips.items() if k not in bandlines}

# ---- PATCHES: the base rows first (file order), never edited ----
CALL = re.compile(r'\s*\([^()\s]{1,3}\)|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
base_rows = list(csv.DictReader(open(f'{T}/verify/GREEK-PATCHES.base.tsv'), delimiter='\t'))
pat = [dict(page=p['page'], line=p['line'], **{'from': p['from']}, to=p['to'], source=p['source']) for p in base_rows]
_sup = [q for q in pat if (int(q['page'][2:]), int(q['line']), q['from'], q['to']) in SUPERSEDED_BASE]
for q in _sup: print('  BASE ROW SUPERSEDED (dropped, a later base row subsumes it):', q['page'], q['line'], repr(q['from']), '->', repr(q['to']))
pat = [q for q in pat if q not in _sup]
nbase = len(pat)
bd = {(b['page'], int(b['line'])): b for b in bands}
UNSTRIP = set()     # lines whose glued band letter is NOT stripped before the patches, because a base row's `from` carries it (the row removes it itself)
def raw_after_strip(p, i):
    t = line(p, i); b = bd.get((f'p-{p:04d}', i)); st = allstrips.get((f'p-{p:04d}', i))
    if (p, i) in UNSTRIP: return t
    if b and b['strip_from'] and t == b['strip_from']: t = b['strip_to']
    elif st and t == st[0]: t = st[1]
    return t
def apply_rows(p, i, t, upto=None):
    for q in pat[:upto]:
        if q['page'] == f'p-{p:04d}' and int(q['line']) == i:
            a = q['from']
            if ' / ' in a: a = a.split(' / ')[-1]
            if a in t: t = t.replace(a, q['to'], 1)
    return t
def cur(p, i):
    return apply_rows(p, i, CALL.sub('', raw_after_strip(p, i)))
# the base rows must apply to the line as kt-to-site will present it (band strip, then call strip, then the rows in order)
def check_base():
    bad = []
    for n, q in enumerate(pat[:nbase]):
        p, i = int(q['page'][2:]), int(q['line']); a = q['from']
        if ' / ' in a: a = a.split(' / ')[-1]
        t = apply_rows(p, i, CALL.sub('', raw_after_strip(p, i)), upto=n)
        if a not in t and not (q['to'] and q['to'] in t): bad.append((n, p, i, a, t))
    return bad
for _ in range(2):
    bad = check_base()
    for n, p, i, a, t in bad:
        if (p, i) not in UNSTRIP and (f'p-{p:04d}', i) in {**allstrips, **{k: 1 for k in bd}}:
            UNSTRIP.add((p, i))
    if not bad: break
bad = check_base()
for n, p, i, a, t in bad: print('  BASE ROW DOES NOT APPLY', n, p, i, repr(a), '|', repr(t[:80]))
print('base rows', nbase, '| band strips undone so a base row applies', len(UNSTRIP), sorted(UNSTRIP))
for (p, i) in UNSTRIP:    # keep GREEK-BANDS consistent: the strip is not done for that line
    for b in bands:
        if b['page'] == f'p-{p:04d}' and int(b['line']) == i: b['strip_from'], b['strip_to'] = '', ''
    allstrips.pop((f'p-{p:04d}', i), None)
bd = {(b['page'], int(b['line'])): b for b in bands}
with open(f'{T}/verify/GREEK-BANDS.tsv', 'w') as o:
    o.write('page\tline\tletter\thow\tstrip_from\tstrip_to\n')
    for b in bands: o.write('\t'.join([b['page'], b['line'], b['letter'], b['how'], b['strip_from'], b['strip_to']]) + '\n')
print('drops', len(drops), '| bands', len(bands), '| band strips on band lines', sum(1 for b in bands if b['strip_from']), '| strips on other lines (patched)', len(STRIP_ONLY))
STRIP_ONLY = {k: v for k, v in STRIP_ONLY.items() if (int(k[0][2:]), k[1]) not in UNSTRIP}
new, skipped = [], []
for (pg_, i_), (sf_, st_) in sorted(STRIP_ONLY.items()):
    p_ = int(pg_[2:]); k = 0
    while k < min(len(sf_), len(st_)) and sf_[k] == st_[k]: k += 1
    m = 0
    while m < min(len(sf_), len(st_)) - k and sf_[len(sf_) - 1 - m] == st_[len(st_) - 1 - m]: m += 1
    lo = max(0, k - 4); a_ = sf_[lo:len(sf_) - m + min(m, 4)]; b_ = st_[lo:len(st_) - m + min(m, 4)]
    q = dict(page=pg_, line=str(i_), **{'from': a_}, to=b_, source='band letter glued to the line (stripped; the letter is the gutter letter, Migne A-D)'); pat.append(q); new.append(q)

# ---- table rows: stray / space (translator readings, not image-checked: said on the cruces page) and the `?:blotted` fills ----
_cm = {x['pdfPage']: x for x in json.load(open('data/pg-column-maps/pg091.json'))['pages']}
colof = lambda p: _cm[p]['colLeft'] if _cm[p]['greekSide'] == 'left' else _cm[p]['colRight']        # the Greek column (PG 91: left on odd pages)
ICV = {}
for r_ in csv.DictReader(open(f'{T}/IMAGE-CHECK.tsv'), delimiter='\t'): ICV[(r_['tag'], nfc(r_['printed']))] = (r_['verdict'], r_['comment'])
CLIPPAGES = tuple(sorted({int(r_['tag'][1:5]) for r_ in csv.DictReader(open(f'{T}/IMAGE-CHECK.tsv'), delimiter='\t') if r_['verdict'] == '?' and r_['comment'].lower().startswith('blotted')}))
print('BLOTTED pages (derived):', CLIPPAGES)
def blotfill(r):
    v = ICV.get((f'p{r["page"]:04d}.{r["line"]:02d}', nfc(r['printed']))) or ICV.get((f'p{r["page"]:04d}.{r["line"]:02d}–{r["last"]:02d}', nfc(r['printed'])))
    return v is not None and v[0] == '?' and v[1].lower().startswith('blotted')
def bracket_guard(p, i, a, b_):
    """a removal of a «]» / «[» that Migne's own bracket needs is refused: the page text up to the line must not hold an unclosed «[» (for «]»), and no «]» may follow (for «[»)."""
    if a.replace(']', '') == b_ and ']' in a:
        depth = 0
        for j in range(1, i):
            if (p, j) in inrange and (p, j) not in drops:
                t = cur(p, j); depth += t.count('[') - t.count(']'); depth = max(depth, 0)
        t = cur(p, i); pre = t[:t.find(a)] if a in t else ''
        if depth + pre.count('[') - pre.count(']') > 0: return False
    if a.replace('[', '') == b_ and '[' in a:
        t = cur(p, i); post = t[t.find(a) + len(a):] if a in t else ''
        if ']' in post: return False
        for j in (i + 1, i + 2):
            if (p, j) in inrange and (p, j) not in drops and ']' in cur(p, j) and '[' not in cur(p, j).split(']')[0]: return False
    return True

import difflib
BANDCH = 'ΑΒΓΔΣΟCD'
def _cl(p, i, P, R):
    t = nfc(cur(p, i)); t2 = nfc(cur(p, i + 1)); P = nfc(P); R = nfc(R)
    k = 0
    for kk in range(len(P), 1, -1):
        if not t.endswith(P[:kk]): continue
        tl = P[kk:].lstrip(' ')
        if tl == '' or t2.startswith(tl[:max(1, min(5, len(tl)))]): k = kk; break
    if k < 2: return None
    tailP = P[k:].lstrip(' '); sp = len(P[k:]) - len(tailP)
    Pm = P[:k] + P[k + sp:]
    sm = difflib.SequenceMatcher(None, Pm, R, autojunk=False); head = tail = ''
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            if i2 <= k: head += R[j1:j2]
            elif i1 >= k: tail += R[j1:j2]
            else: head += R[j1:j1 + k - i1]; tail += R[j1 + k - i1:j2]
        else:
            ins = R[j1:j2]
            if i2 <= k and not (i1 == i2 == k and ins not in ('-', '')): head += ins
            elif i1 >= k: tail += ins
            else: head += ins
    if head and tail and not head.endswith(('-', ' ')) and not tail.startswith(' ') and ' ' not in R[len(head) - 1:len(head) + 1]: head += '-'       # the reading is ONE word across the break: the head must end in the hyphen the join closes up
    if head == P[:k] and tail == tailP: return None
    out = []
    if head != P[:k]:
        cp = 0
        while cp < min(len(head), k) and head[cp] == P[cp]: cp += 1
        lo = max(0, cp - 4); fr, to = P[:k][lo:], head[lo:]
        if t.count(fr) != 1 or not t.endswith(fr): return None
        out.append(dict(page=f'p-{p:04d}', line=str(i), **{'from': fr}, to=to))
    if tail != tailP:
        cs = 0
        while cs < min(len(tail), len(tailP)) and tail[len(tail) - 1 - cs] == tailP[len(tailP) - 1 - cs]: cs += 1
        hi = min(len(tailP), len(tailP) - cs + 4); fr, to = tailP[:hi], tail[:len(tail) - cs + (hi - (len(tailP) - cs))]
        if not t2.startswith(fr): return None
        out.append(dict(page=f'p-{p:04d}', line=str(i + 1), **{'from': fr}, to=to))
    return out
def crossline(p, i, P, R):
    """a table row whose printed form P spans a line break (the row's line is the head line, or the tail line): split P and the reading R at the break; return patch rows (or None).
    Variants of P without the band letter glued at the break (a letter mp-bands already stripped) are tried too."""
    Ps = [P, re.sub(r'-([' + BANDCH + r'])(?= |[Α-Ωα-ωἀ-ῼ])', '-', P, count=1), re.sub(r'([α-ωἀ-ῼ])([' + BANDCH + r'])(?= )', r'\1', P, count=1)]
    for h in (i, i - 1):
        if (p, h) not in inrange or (p, h + 1) not in inrange or (p, h) in drops or (p, h + 1) in drops: continue
        for Pv in dict.fromkeys(Ps):
            out = _cl(p, h, Pv, R)
            if out: return out
    return None
refused = []
for r in rows:
    if r['kind'] not in ('stray', 'space') and not (r['kind'] in ('ocr', 'doubt') and r['page'] in CLIPPAGES and blotfill(r)): continue
    if (r['page'], r['line']) not in inrange or (r['page'], r['line']) in drops: continue
    a, b_ = r['printed'], r['reading']
    if r['kind'] == 'stray' and nfc(CALL.sub('', a)) == nfc(b_): continue
    if ' / ' in a or '…' in a: skipped.append((r, 'multi-part')); continue
    if r['multi'] and r['last'] != r['line'] + 1: skipped.append((r, 'multi-part')); continue
    if '(' in b_ and b_.startswith('(') and b_ not in NOREAD: skipped.append((r, 'gloss')); continue
    if b_ in NOREAD:
        pr_ = a.strip(); t_ = cur(r['page'], r['line'])
        if r['kind'] == 'stray' and len(pr_) >= 3 and t_.count(pr_) == 1 and not (len(pr_.split(' ')[0]) == 1 and pr_.split(' ')[0] in 'ΑΒΓΔABCD'):
            q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': pr_ + ' ' if t_.startswith(pr_ + ' ') else pr_}, to='',
                     source=f'OCR-TABLE {r["chunk"]} kind=stray (translator reading, not plate-checked): junk fragment removed: {r["why"][:60]}')
            pat.append(q); new.append(q); continue
        if r['kind'] == 'stray' and len(pr_) <= 2 and pr_ not in ('Α', 'Β', 'Γ', 'Δ', 'A', 'B', 'C', 'D') and len(re.findall(r'(?<!\S)' + re.escape(pr_) + r'(?!\S)', t_)) == 1:
            m_ = re.search(r'(?<!\S)' + re.escape(pr_) + r'(?!\S)', t_)
            fr_ = (' ' + pr_) if m_.start() > 0 and t_[m_.start() - 1] == ' ' else (pr_ + ' ')
            if pr_ in ('[', ']', '(', ')') and not bracket_guard(r['page'], r['line'], pr_, ''): refused.append((r['page'], r['line'], pr_)); continue
            q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': fr_}, to='',
                     source=f'OCR-TABLE {r["chunk"]} kind=stray (translator reading, not plate-checked): lone mark removed: {r["why"][:60]}')
            pat.append(q); new.append(q); continue
        skipped.append((r, 'no reading')); continue
    t = cur(r['page'], r['line'])
    a2 = nfc(CALL.sub('', a))
    if nfc(a) not in nfc(t) and a2 not in nfc(t):
        if nfc(b_) in nfc(t) or nfc(CALL.sub('', b_)) in nfc(t): skipped.append((r, 'ALREADY WRITTEN by an earlier (base) row: ' + t[:50])); continue
        a3 = re.sub(r'^[ΑΒΓΔΣΟ](?=[α-ωἀ-ῼ])', '', a2)
        if a3 != a2 and a3 in nfc(t):        # a band letter glued to the form's opening was already stripped upstream
            q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': a3, 'to': CALL.sub('', b_)}, source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} (translator reading, not plate-checked): {r["why"][:70]}')
            pat.append(q); new.append(q); continue
        if (r['page'], r['line'] + 1) in inrange and (r['page'], r['line'] + 1) not in drops:
            cq = crossline(r['page'], r['line'], a2, CALL.sub('', b_))
            if cq:
                for q_ in cq:
                    q_.update(source=f'OCR-TABLE {r["chunk"]} kind={r["kind"]} (a word across a line break; translator reading, not plate-checked): {r["why"][:50]}'); pat.append(q_); new.append(q_)
                continue
        skipped.append((r, 'printed form not in the (stripped, patched) line: ' + t[:60])); continue
    use = a if nfc(a) in nfc(t) else a2
    if r['kind'] == 'stray' and not bracket_guard(r['page'], r['line'], use, CALL.sub('', b_) if use == a2 else b_):
        refused.append((r['page'], r['line'], use)); continue
    blot = r['kind'] in ('ocr', 'doubt')
    if blot:
        src = f'OCR-TABLE {r["chunk"]} kind={r["kind"]} COL. {colof(r["page"])} (ink-blotted in our scan, plate verdict «?»: the translator\'s reading is shown, NOT confirmed at the plate): {r["why"][:60]}'
    else:
        src = f'OCR-TABLE {r["chunk"]} kind={r["kind"]} (translator reading, not plate-checked): {r["why"][:70]}'
    q = dict(page=f'p-{r["page"]:04d}', line=str(r['line']), **{'from': use, 'to': CALL.sub('', b_) if use == a2 else b_}, source=src)
    pat.append(q); new.append(q)
print('table rows added', len(pat) - nbase - len(STRIP_ONLY), '| refused by the bracket guard (the «]»/«[» stays):', len(refused))
for x_ in refused: print('  REFUSED', x_)

POST = []
exec(open('scripts/am-post.py').read())
for p_, i_, a_, b_, why_ in POST:
    t_ = cur(p_, i_)
    if a_ in t_:
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='HAND (plate seen, applied after the table rows): ' + why_); pat.append(q); new.append(q)
    else: print('  POST NOT APPLICABLE', p_, i_, repr(a_), '|', repr(t_[:70]))

# ---- the calls (n) printed in the Greek, restored as text (tq-calls.py appends rows) ----
exec(open('scripts/am-calls.py').read())

# ---- BREAKS ----
HAND_BREAKS = []
exec(open('scripts/am-breaks.py').read())
with open(f'{T}/verify/GREEK-PATCHES.tsv', 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for q in pat: o.write('\t'.join([q['page'], q['line'], q['from'], q['to'], q['source']]) + '\n')
print('patches', len(pat), '(base', nbase, '| derived', len(pat) - nbase, ') | skipped', len(skipped))
for r, why in skipped: print('  SKIP', r['chunk'], r['page'], r['line'], r['kind'], repr(r['printed'][:30]), '->', repr(r['reading'][:30]), '|', why)

breaks = {(p, i): c for p, i, c in HAND_BREAKS}
for k in breaks:
    assert k in inrange and k not in drops, k
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for (p, i), c in sorted(breaks.items()): o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')
from collections import Counter
print('breaks', len(breaks), Counter(breaks.values()))
if os.environ.get('LA_DUMP'):
    with open(os.environ['LA_DUMP'], 'w') as o:
        for (p, i), c in sorted(inrange.items()):
            if (p, i) in drops: continue
            o.write(f'{p}.{i:02d}\t{cur(p, i)}\n')
