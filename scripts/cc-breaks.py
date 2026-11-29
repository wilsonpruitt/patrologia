# paragraph starts: the title block, the prologue, each century heading (the plate's «ΤΟΥ ΑΥΤΟΥ» and its heading line are two paragraphs, as the English's «Of the same.» / «SECOND CENTURY»; the first century's two lines are one),
# each of the 400 chapters, «Τέλος…», «ΑΝΕΠΙΓΡΑΦΟΥ ΣΧΟΛΙΑ», each of the 50 scholia, and each chunk's first line (a chunk opens a paragraph of its own, as the English's chunk does).
# Chapter / scholion numerals at a line start are found from the patched text; the others are placed by hand below.
_hb = {(493, 2): 'title', (493, 3): 'para', (494, 6): 'para', (505, 13): 'para', (505, 14): 'para', (522, 12): 'para', (522, 13): 'para', (537, 17): 'para', (537, 18): 'para', (550, 10): 'para', (550, 12): 'para'}
for c_, fp_, fl_, lp_, ll_ in chunks:
    k_ = (fp_, fl_)
    while k_ in drops: k_ = (k_[0], k_[1] + 1)
    _hb.setdefault(k_, 'para')
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops: continue
    if re.match(r'^[α-ωϛϟ]{1,3}ʹ\.', cur(p_, i_)): _hb.setdefault((p_, i_), 'para')
HAND_BREAKS = [(p_, i_, c_) for (p_, i_), c_ in sorted(_hb.items())]
