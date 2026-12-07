# paragraph starts (exec'd inside tq-tables.py after the patches): the title block (¶ in its patch), the address (p0125.2), the prologue (p0125.5), then for every ΠΡΟΛΟΓΟΣ / «Ἐκ τῶν Φωτίου» / ΕΡΩΤΗΣΙΣ heading /
# «Ἀπόκρισις» / ΣΧΟΛΙΑ heading: the heading and the line after it; each scholion numeral at a line start (mid-line numerals: ¶ patch rows below); each chunk's first line.
_hb = {(125, 2): 'para', (125, 5): 'para'}
def _kept(p_, i_):
    j_ = i_ + 1
    while (p_, j_) in inrange and (p_, j_) in drops: j_ += 1
    return (p_, j_) if (p_, j_) in inrange else None
def _next_kept(p_, i_):                       # the next kept non-empty line, on this page or the next
    k_ = _kept(p_, i_)
    while k_ and not cur(*k_).strip(): k_ = _kept(*k_)
    if k_: return k_
    q_ = p_ + 1
    while page_lines(q_) is not None:
        for j_ in range(1, len(page_lines(q_)) + 1):
            if (q_, j_) in inrange and (q_, j_) not in drops and cur(q_, j_).strip(): return (q_, j_)
        q_ += 1
        if q_ > 396: break
    return None
for c_, fp_, fl_, lp_, ll_ in chunks:
    k_ = (fp_, fl_)
    while k_ in drops: k_ = (k_[0], k_[1] + 1)
    _hb.setdefault(k_, 'para')
PR_ = '[\u02b9\u0374]'      # the numeral sign appears in both codepoints in the text (U+02B9 and U+0374)
NUM_START = re.compile(r'^[α-ωϛϟ]{1,3}' + PR_ + r'\.')
HEADS = re.compile(r'^(ΠΡΟΛΟΓΟΣ|Ἐκ τῶν Φωτίου\.|Ἀπόκρισις\.|ΣΧΟΛΙΑ[.:]?$|ΣΧΟΛΙΟΝ\.?$)')
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops: continue
    t_ = cur(p_, i_).strip()
    if not t_: continue
    if t_.startswith('ΕΡΩΤΗΣΙΣ'):
        _hb.setdefault((p_, i_), 'para')
        if '¶' not in t_.split('ΕΡΩΤΗΣΙΣ', 1)[1]:
            n_ = _next_kept(p_, i_)
            if n_: _hb.setdefault(n_, 'para')
    elif HEADS.match(t_):
        _hb.setdefault((p_, i_), 'para')
        if t_.rstrip('.:') in ('ΠΡΟΛΟΓΟΣ', 'Ἐκ τῶν Φωτίου', 'Ἀπόκρισις', 'ΣΧΟΛΙΑ', 'ΣΧΟΛΙΟΝ'):
            n_ = _next_kept(p_, i_)
            if n_: _hb.setdefault(n_, 'para')
    elif NUM_START.match(t_):
        _hb.setdefault((p_, i_), 'para')
# scholion numerals printed without the prime or OCR-garbled (the numeral is the expected next in its block; text untouched): break placed by hand
for k_ in [(234,40),(286,29),(335,48),(349,14),(368,6),(369,37),(369,53),(370,54),(371,5),(394,38)]:
    _hb.setdefault(k_, 'para')
HAND_BREAKS = [(p_, i_, c_) for (p_, i_), c_ in sorted(_hb.items())]
# mid-line scholion numerals -> a '¶' paragraph break placed before them (a patch), after all the other patches
NUM_MID = re.compile(r'(?<=[.·;\]\)])[ ]+([α-ωϛϟ]{1,3}' + PR_ + r'\.)(?=[ ]|$)')
nmid = 0; MIDLIST = []
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops: continue
    t_ = cur(p_, i_)
    for m_ in NUM_MID.finditer(t_):
        if '¶' in t_[max(0, m_.start() - 2):m_.end()]: continue
        a_ = t_[m_.start() - 1:m_.end()]
        if t_.count(a_) != 1: print('  MID ambiguous', p_, i_, repr(a_)); continue
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=t_[m_.start() - 1] + '¶' + m_.group(1), source='paragraph break before a scholion numeral that stands mid-line (placed from the numeral)'); pat.append(q); new.append(q); nmid += 1; MIDLIST.append((p_, i_, m_.group(1)))
        t_ = cur(p_, i_)
print('mid-line scholion numerals ->', nmid, MIDLIST[:12])
