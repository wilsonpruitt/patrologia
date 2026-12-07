# paragraph starts, matched BY SEQUENCE to the English's paragraphs: each chunk's first line, each Relatio / Disputatio / fragment numeral at a line start, each speaker label that opens a line,
# the hand-listed titles and headings, and in the offices (pp. 106-114) each troparion / heirmos / theotokion / heading (a line that follows a line ending in a full stop and opens with a capital),
# less the false starts listed. Counts are checked against the English paragraph count of every chunk (printed).
NUMB = re.compile(r'^[Α-ΩϚϛ]{1,3}[ʹ΄\']\.')
LBL = re.compile(r'^(?:ΜΑΞ|ΘΕΟΔ|ΕΠΙΦ)[ʹ́]?\.')
HEAD_HAND = {(58, 24): 'title', (69, 1): 'title', (71, 1): 'title', (71, 2): 'title', (93, 1): 'title', (93, 6): 'heading', (104, 1): 'title', (104, 2): 'heading', (104, 4): 'para', (105, 15): 'para', (105, 46): 'para', (106, 24): 'heading',
             (69, 3): 'para', (83, 34): 'para', (86, 7): 'para', (112, 37): 'heading', (112, 40): 'para', (113, 26): 'para', (113, 36): 'para'}
OFF_REMOVE = {(110, 11), (111, 5), (111, 48), (113, 32), (114, 17), (114, 22), (114, 27)}
_hb = dict(HEAD_HAND)
for c_, fp_, fl_, lp_, ll_ in chunks:
    k_ = (fp_, fl_)
    while k_ in drops: k_ = (k_[0], k_[1] + 1)
    _hb.setdefault(k_, 'para')
UP = 'ἈἉἊἌἍἎἏἘἙἜἝἨἩἬἭἮἯἸἹἼἽὈὉὌὍὙὝὨὩὬὭὮὯᾨΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ'
_prev = None
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops: continue
    t_ = cur(p_, i_)
    if not t_.strip(): continue
    if p_ <= 97:
        if NUMB.match(t_) or LBL.match(t_): _hb.setdefault((p_, i_), 'para')
        if p_ in (93, 94, 95, 96, 97) and t_.startswith('Τοῦ αὐτοῦ'): _hb.setdefault((p_, i_), 'heading')
    elif p_ >= 106 and (p_, i_) >= (106, 8):
        if _prev is not None and re.search(r'[.·;:»]$', _prev) and t_[0] in UP: _hb.setdefault((p_, i_), 'para')
    _prev = t_
for k_ in OFF_REMOVE: _hb.pop(k_, None)
HAND_BREAKS = [(p_, i_, c_) for (p_, i_), c_ in sorted(_hb.items())]
_cnt = {}
for c_, fp_, fl_, lp_, ll_ in chunks:
    _cnt[c_] = sum(1 for (p_, i_, _) in HAND_BREAKS if (fp_, fl_) <= (p_, i_) <= (lp_, ll_)) + sum(cur(p_, i_).count('¶') for (p_, i_) in inrange if (fp_, fl_) <= (p_, i_) <= (lp_, ll_) and (p_, i_) not in drops)
    _s = open(f'{T}/{c_}.en.md').read().split('\n## Notes')[0]
    _en = len([x for x in re.sub(r'^title:.*\n---\n', '', _s.lstrip()).split('\n\n') if x.strip()])
    print('  paragraphs', c_, 'Greek breaks', _cnt[c_], 'English', _en, '' if _cnt[c_] == _en else '  <<< DIFFERS')
