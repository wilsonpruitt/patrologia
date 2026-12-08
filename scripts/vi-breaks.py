# paragraph starts, matched BY SEQUENCE to the English: the title block (p37 line 1), each section numeral at a line start (Αʹ–ΜΒʹ, after the patches), each chunk's first line.
NUMB = re.compile(r'^[Α-ΩϚϛ]{1,3}[ʹ΄\']\.')
_hb = {(37, 1): 'title'}
for c_, fp_, fl_, lp_, ll_ in chunks:
    k_ = (fp_, fl_)
    while k_ in drops: k_ = (k_[0], k_[1] + 1)
    _hb.setdefault(k_, 'para')
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops: continue
    t_ = cur(p_, i_)
    if NUMB.match(t_): _hb.setdefault((p_, i_), 'para')
HAND_BREAKS = [(p_, i_, c_) for (p_, i_), c_ in sorted(_hb.items())]
for c_, fp_, fl_, lp_, ll_ in chunks:
    n_ = sum(1 for (p_, i_, _) in HAND_BREAKS if (fp_, fl_) <= (p_, i_) <= (lp_, ll_))
    _s = open(f'{T}/{c_}.en.md').read().split('\n## Notes')[0]
    _en = len([x for x in re.sub(r'^title:.*\n---\n', '', _s.lstrip()).split('\n\n') if x.strip()])
    print('  paragraphs', c_, 'Greek breaks', n_, 'English', _en, '' if n_ == _en else '  <<< DIFFERS')
