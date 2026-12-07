# paragraph starts for the Ambigua (exec'd inside am-tables.py after the patches): chunk first lines; title; address lines of the two letters; each Ambiguum's heading line
# (matched by sequence to the English's AMBIGUUM n, per chunk) and the line after the lemma; sub-headings (Θεωρία …, Ἀπόδειξις …); the numbered paragraphs Α΄. … of Amb 10; hand placements are labelled 'hand'.
import glob as _glob
_hb = {}
def _kept_after(p_, i_):
    j_ = i_ + 1
    while (p_, j_) in inrange and ((p_, j_) in drops or not cur(p_, j_).strip()): j_ += 1
    return (p_, j_) if (p_, j_) in inrange else None
def _kept_before(p_, i_):
    j_ = i_ - 1
    while (p_, j_) in inrange and ((p_, j_) in drops or not cur(p_, j_).strip()): j_ -= 1
    return (p_, j_) if (p_, j_) in inrange else None
for c_, fp_, fl_, lp_, ll_ in chunks:
    k_ = (fp_, fl_)
    while k_ in drops: k_ = (k_[0], k_[1] + 1)
    _hb.setdefault(k_, 'chunk')
_hb[(564, 1)] = 'title'
_hb[(564, 4)] = 'letter-address'      # «Τῷ ἡγιασμένῳ δούλῳ …» (Letter to Thomas)
_hb[(564, 8)] = 'letter-body'
_hb[(585, 2)] = 'hand'                # «ἘΚ ΤΟΥ ΑΥΤΟΥ.» (garbled «εΚτΟΥ ΑΥΤοΥ.»): the Letter to John
_hb[(585, 3)] = 'letter-address'      # «Πρὸς Ἰωάννην ἀρχιεπίσκοπον Κυζίκου …»
_hb[(585, 5)] = 'letter-body'
HEADRE = re.compile(r'^[ἘΕἜἲἒἸἺΊ]\S{0,2}\s*τοῦ\b|^Τοῦ αὐτοῦ\b|^Τοῦ ἁγίου Γρηγορίου|^Εἰς τὴν πρὸς Γ\S{1,4}ον')
HAND_HEADS = {(672, 35): 18, (689, 29): 26, (751, 28): 55, (756, 26): 63}      # no «Ἐκ τοῦ» line the pattern reads: p672.35 garbled; Amb 26 (no heading printed: the new lemma); p751.28 «Ἲκ τοῦ»; Amb 63 (heading «Εἰς τὸν παρόντα λόγον τινὲς ἀποροῦσι …»)
AMBSPAN = set(); AMB_ROWS = []; AMB_MISMATCH = []
for c_, fp_, fl_, lp_, ll_ in chunks:
    ens_ = [int(x) for x in re.findall(r'AMBIGUUM (\d+)', open(f'{T}/{c_}.en.md').read().split('\n## Notes')[0])]
    keys_ = sorted(k for k in inrange if inrange[k] == c_ and k not in drops)
    cand_ = [k for k in keys_ if HEADRE.match(cur(*k)) or k in HAND_HEADS]
    # a regex hit that sits inside the previous heading's lemma (a second «Τοῦ αὐτοῦ» line of a two-line heading) is not a new head
    if len(cand_) != len(ens_): AMB_MISMATCH.append((c_, ens_, cand_)); continue
    for k, n in zip(cand_, ens_):
        AMB_ROWS.append((c_, n, k)); _hb[k] = (f'hand-amb{n}' if k in HAND_HEADS else f'amb{n}')
        j = k; end = None
        for _ in range(25):
            t_ = cur(*j).rstrip(' .,·;:')
            if t_.endswith('»') or t_.endswith('»,'): end = j; break
            nx_ = _kept_after(*j)
            if not nx_:
                q_ = j[0] + 1
                while page_lines(q_) is not None and not any((q_, x_) in inrange and (q_, x_) not in drops and cur(q_, x_).strip() for x_ in range(1, len(page_lines(q_)) + 1)): q_ += 1
                nx_ = next(((q_, x_) for x_ in range(1, len(page_lines(q_) or []) + 1) if (q_, x_) in inrange and (q_, x_) not in drops and cur(q_, x_).strip()), None) if page_lines(q_) is not None else None
            if not nx_: break
            j = nx_
        if end:
            for pp_ in range(k[0], end[0] + 1):
                for jj in range(1, len(page_lines(pp_) or []) + 1):
                    if (k if pp_ == k[0] else (pp_, 1)) <= (pp_, jj) <= (end if pp_ == end[0] else (pp_, 999)): AMBSPAN.add((pp_, jj))
        else: AMBSPAN.add(k)
        if end:
            nx_ = _kept_after(*end)
            if nx_: _hb.setdefault(nx_, f'lemma-end{n}')
for n_, k_ in {3: (574, 12), 6: (587, 24), 18: (672, 39), 71: (766, 40)}.items(): _hb.setdefault(k_, f'hand-lemma-end{n_}')       # lemma ends with no closing « » » on the line (garbled / not printed) or in the next chunk: the line after the lemma, placed by hand
print('Ambigua heads matched by sequence:', len(AMB_ROWS), '| chunks where Greek and English counts differ:', AMB_MISMATCH)
SUBRE = re.compile(r'^(Ἄλλ\S*\s|Ἀπόδειξις|Θεωρία|Θεώρημα|Ἐξήγησις|Θ\S{2,5}ρία|Πῶς ἐστι|Πῶς ἡδ|Πῶς καὶ|Περὶ τῶν πέντε|Ὅτι)')
HROWS = {(r_['page'], r_['line']) for r_ in rows if r_['kind'] == 'heading'}
SUBS = []
for k in sorted(inrange):
    if k in drops or k in AMBSPAN or k in _hb: continue
    t_ = cur(*k)
    if not t_.strip(): continue
    pk_ = _kept_before(*k); pt_ = cur(*pk_).rstrip() if pk_ else ''
    if pk_ is None: prev_ok = True
    else: prev_ok = bool(re.search(r'[.·;»:]$', pt_))
    if not prev_ok: continue
    if (SUBRE.match(t_) and len(t_) <= 130 and re.search(r'[.;]$|-$', t_) or (k in HROWS and SUBRE.match(t_))) or re.match(r'^[Α-ΩϚ]{1,3}ʹ\.', t_):
        lab_ = 'num' if re.match(r'^[Α-ΩϚ]{1,3}ʹ\.', t_) else 'sub'
        _hb.setdefault(k, lab_)
        if lab_ == 'sub':
            SUBS.append(k)
            nx_ = _kept_after(*k)
            if nx_ and nx_[0] == k[0] and t_.endswith('.') and len(t_) <= 100: _hb.setdefault(nx_, 'sub-end')
# ---- sub-headings from verify/SUBHEADS.tsv (114 rows, one to one with the English's sub-headings; read at the plate 2026-12-07): every row not already a break gets kind `sub`, and each sub-heading's last line is followed by a `sub-end` break so the heading is its own paragraph (the heading ends at the first line ending . ; · » or .»; the rule above only caught one-line headings) ----
def _next_any(k_):
    n_ = _kept_after(*k_)
    if n_: return n_
    q_ = k_[0] + 1
    while page_lines(q_) is not None:
        for x_ in range(1, len(page_lines(q_)) + 1):
            if (q_, x_) in inrange and (q_, x_) not in drops and cur(q_, x_).strip(): return (q_, x_)
        q_ += 1
    return None
SUBHEAD_ROWS = []
for r_ in csv.DictReader(open(f'{T}/verify/SUBHEADS.tsv'), delimiter='\t'):
    k_ = (int(r_['page'][2:]), int(r_['line']))
    assert k_ in inrange and k_ not in drops, ('SUBHEADS row not a kept line', k_)
    SUBHEAD_ROWS.append(k_)
    if k_ not in _hb: _hb[k_] = 'sub'; SUBS.append(k_); print('  sub break added from SUBHEADS.tsv:', k_, cur(*k_)[:50])
SUBEND_ADDED = []
for k_ in SUBHEAD_ROWS:
    if _hb.get(k_) == 'hand-amb63': continue
    j_ = k_
    for _ in range(5):
        t_ = cur(*j_).rstrip()
        if re.search(r'[.;·]$|[.;·]»$|»$', t_) and not t_.endswith('-'): break
        n_ = _next_any(j_)
        if not n_: break
        j_ = n_
    else: print('  SUB-HEADING END NOT FOUND', k_)
    nx_ = _next_any(j_)
    if nx_ and nx_ not in _hb: _hb[nx_] = 'sub-end'; SUBEND_ADDED.append((k_, j_, nx_))
print('sub-heading rows', len(SUBHEAD_ROWS), '| sub-end breaks added by the heading-end rule', len(SUBEND_ADDED))
for k_, j_, nx_ in SUBEND_ADDED: print('   SUBEND', k_, '->', j_, '|', ' / '.join(cur(*x_)[:40] for x_ in [k_] + ([j_] if j_ != k_ else [])), '| next:', cur(*nx_)[:30])
print('sub-heading lines (Θεωρία / Ἄλλη … / Ἀπόδειξις …):', len(SUBS))
HAND_BREAKS = [(p_, i_, c_) for (p_, i_), c_ in sorted(_hb.items())]
