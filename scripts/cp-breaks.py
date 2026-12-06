# paragraph starts, Maximus *Computus*: the title block (lines 14, 16, 17, 20 of p0616), each chapter heading + chapter numeral, the sub-items «αʹ. βʹ.» of Part III ch. 8,
# the Part headings, each chunk's first line, the list rows (cp-lists.py), the dated events. Chapter numerals are found from the patched text (capital-letter numerals «Αʹ.»; the stigma may be lower case);
# a chapter's HEADING (an italic paragraph in the English) is the run of lines just before the numeral, taken only where the English has a heading for that chapter
# (the n-th Greek chapter is matched BY SEQUENCE to the n-th «**N.**» paragraph of the English); hand additions below.
NUMC = re.compile(r'^[ΑΒΓΔΕϚϛΖΗΘΙΚΛΜΝΞΟΠϘϟΡΣΤΥΦΧΨΩ]{1,3}ʹ\.?(?=\s|$)')
_hb = {(616, 14): 'title', (616, 16): 'para', (616, 17): 'para', (616, 20): 'para'}
for c_, fp_, fl_, lp_, ll_ in chunks:
    k_ = (fp_, fl_)
    while k_ in drops: k_ = (k_[0], k_[1] + 1)
    _hb.setdefault(k_, 'para')
# English: which chapters (in order) have a heading paragraph before them
_eh = []
for f_ in sorted(glob.glob(f'{T}/cp-0[0-9][0-9].en.md')):
    body_ = open(f_).read().partition('\n## Notes')[0]
    body_ = re.sub(r'^title:.*\n---\n', '', body_)
    paras_ = [p_ for p_ in re.split(r'\n\s*\n', body_) if p_.strip() and not p_.strip().startswith('[fig:')]
    for i_, p_ in enumerate(paras_):
        if re.match(r'(\[\d{4}\]\s*)?\*\*\d+\.\*\*', p_.strip()):
            prev_ = paras_[i_ - 1].strip() if i_ else ''
            _eh.append(bool(re.match(r'(\[\d{4}\]\s*)?\*[^*]', prev_) and i_ > 0 and not prev_.startswith('**')))
SUBITEMS = {(642, 38)}      # «ϛʹ. Ἄλλως.»: a sub-item of Part III ch. 8, not a chapter
_eh[0] = False      # I.1 follows the address (italic), not a chapter heading
_keys = [k for k in sorted(inrange) if k not in drops and cur(*k).strip()]
_txt = {k: cur(*k) for k in _keys}
_starts = [(n_, k) for n_, k in enumerate(_keys) if NUMC.match(_txt[k]) and k not in LIST_BREAKS and k not in SUBITEMS and k not in {(638, 45)}]      # (638, 45): «τὸν / ϛʹ ἐννεακαιδεκαετηρίδα», a numeral inside a sentence
# the English numbers: Part II ch. 2 has no numeral on the plate: a hand break at p0635.92 stands in for it
_starts_all = sorted(_starts + [(_keys.index((635, 92)), (635, 92))], key=lambda x: x[0])
if len(_starts_all) + 0 != len(_eh) - sum(1 for _ in ()): print('  BREAKS: Greek chapter starts', len(_starts_all), '| English chapters', len(_eh))
HEAD = {}
OPENER = re.compile(r'^(\[[^\]]*\]\s*)*(Περὶ|Πῶς|Τίς|Τίνες|Τίνος|Τίνα|Τί |Ποῖα|Ποῖος|Διὰ τί|Ὑπόδειξις|Ἀπόδειξις|Ἐξήγησις|Ὅτι|Ἐκ ποῖον)')      # a heading's own first words: the walk back stops there (a «·» inside a heading must not end it)
for (n_, k), has_head in zip(_starts_all, _eh):
    _hb.setdefault(k, 'para')
    if not has_head: continue
    j = n_ - 1; hs = _keys[j]                                        # the last heading line is the line before the numeral; extend upward over lines that do not end a sentence
    while j - 1 >= 0 and not OPENER.match(_txt[_keys[j]]) and not re.search(r'[.·;;]\s*$', _txt[_keys[j - 1]]) and (n_ - j) < 9: j -= 1; hs = _keys[j]
    _hb.setdefault(hs, 'para'); HEAD[k] = hs
for k, hs in {(621, 46): (621, 42)}.items():      # ch. 12's heading holds a «·» inside it («…ψῆφον· καὶ διὰ τί …»)
    _hb.pop(HEAD[k], None); _hb[hs] = 'para'; HEAD[k] = hs
for k in LIST_BREAKS: _hb[k] = 'para'
for k, v in {(633, 53): 'para', (639, 9): 'para', (635, 92): 'para'}.items(): _hb[k] = v
# sub-items of Part III ch. 8 («αʹ.» … «θʹ.» at a line start): each its own paragraph
for n_, k in enumerate(_keys):
    if re.match(r'^[α-θϛ]ʹ\.', _txt[k]) or k in SUBITEMS: _hb.setdefault(k, 'para')
BREAKS_EXTRA = []
exec(open('scripts/cp-breaks-hand.py').read())
for k, v in BREAKS_EXTRA: _hb[k] = v
for k in [k for k in _hb if k in drops]: del _hb[k]
HAND_BREAKS = [(p_, i_, c_) for (p_, i_), c_ in sorted(_hb.items())]
if os.environ.get('CP_DEBUG'):
    for (n_, k), h in zip(_starts_all, _eh + [None] * 9): print('START', k, h, _txt[k][:30])
if os.environ.get('CP_DEBUG'): print('EH', _eh[:12], len(_eh))
if os.environ.get('CP_DEBUG'): print('HEAD', list(HEAD.items())[:5], (618, 1) in _hb, (618, 1) in drops, (618,1) in _keys)
