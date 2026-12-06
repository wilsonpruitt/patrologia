# paragraph starts: the title block (4 paragraphs: «ΤΟΥ ΕΝ ΑΓΙΟΙΣ … ΟΜΟΛΟΓΗΤΟΥ» (title, with the ¶ split of the hand patch), «ΚΕΦΑΛΑΙΑ Σʹ», «Περὶ θεολογίας …», «ΕΚΑΤΟΝΤΑΣ Αʹ.»),
# each of the 200 chapters, the second century's heading (p0575.51), the scholia heading (p0600.08), each of the 12 scholia, and each chunk's first line.
# Chapter / scholion numerals at a line start are found from the patched text; mid-line ones by ct-mid.py.
_hb = {(555, 1): 'title', (555, 2): 'para', (555, 4): 'para', (575, 51): 'para', (600, 8): 'para'}
for c_, fp_, fl_, lp_, ll_ in chunks:
    k_ = (fp_, fl_)
    while k_ in drops: k_ = (k_[0], k_[1] + 1)
    _hb.setdefault(k_, 'para')
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops: continue
    if re.match(r'^[α-ωϛϟ]{1,3}ʹ\.', cur(p_, i_)): _hb.setdefault((p_, i_), 'para')
HAND_BREAKS = [(p_, i_, c_) for (p_, i_), c_ in sorted(_hb.items())]
