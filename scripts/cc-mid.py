# mid-line chapter / scholion numerals -> a '¶' paragraph break placed before them (a patch), after all the other patches
NUM_MID = re.compile(r'(?<=[.·;\]\)])[ ]+([α-ωϛϟ]{1,3}ʹ\.)(?=[ ]|$)')
nmid = 0
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops: continue
    t_ = cur(p_, i_)
    for m_ in NUM_MID.finditer(t_):
        if '¶' in t_[max(0, m_.start() - 2):m_.end()]: continue
        a_ = t_[m_.start() - 1:m_.end()]
        if t_.count(a_) != 1: print('  MID ambiguous', p_, i_, repr(a_)); continue
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=t_[m_.start() - 1] + '¶' + m_.group(1), source='paragraph break before a chapter / scholion numeral that stands mid-line (placed from the numeral)'); pat.append(q); new.append(q); nmid += 1
        t_ = cur(p_, i_)
print('mid-line chapter breaks', nmid)
