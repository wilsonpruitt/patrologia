# Maximus, Computus ecclesiasticus (2026-12-06): the chronological lists L1 / L2 and the dated events, exec'd INSIDE cp-tables.py in two phases (PHASE = 1: drops, 2: patches + breaks).
# The Kraken lines of the lists are a Greek NAME on one line and the garbled numerals on lines of their own. The numerals were read at the plate (LIST-READINGS.tsv, «greek_on_plate»),
# so each ruler row is REPLACED by ONE Greek line  «name — years — year from Adam»  (the English's row), the garbled numeral lines are dropped, and every row opens a paragraph.
# The 8 names Kraken lost (Levi, Aoth, Tola, Jair, Abijah, Asa, Ahaz, Ochus: IMAGE-CHECK-C) are written after the row they follow (a «¶» inside the patch).
import csv as _csv
LISTRD = [r for r in _csv.DictReader(open(f'{T}/LIST-READINGS.tsv'), delimiter='\t')]
def _tagpl(tag):
    m = re.match(r'p(\d{4})\.(\d+)', tag); return int(m.group(1)), int(m.group(2))
LOST = {'Levi': 'Λευΐ', 'Aoth': 'Αὼθ', 'Tola': 'Θόλα', 'Jair': 'Ἰαὴρ', 'Abijah': 'Ἀβιά', 'Asa': 'Ἀσά', 'Ahaz': 'Ἀχάζ', 'Ochus': 'Ὦχος'}
CONT = {(646, 7): (646, 8), (646, 33): (646, 34)}      # a name set on two printed lines: the second line joins the row (p0646.07-08 «σὺν τῇ / μητρὶ Εἰρήνῃ», p0646.33-34 «σὺν τῇ μητρὶ / Θεοδώρᾳ»)
L1_FIRST, L1_LAST = (643, 45), (646, 47)
L1 = []                      # rows, in order: dict(name_en, tag, lost, years, yfa)
for r in LISTRD:
    if r['row'] == 'dated events' or r['field'] in ('field',): continue
    pl = _tagpl(r['tag'])
    if not (L1_FIRST <= pl <= L1_LAST): continue
    gp = r['greek_on_plate']
    if r['field'] == 'years':
        L1.append(dict(en=r['row'], tag=r['tag'], lost=('+' in r['tag']), years=None if gp.startswith('(none') else gp, yfa=None))
    elif r['field'] == 'year from Adam':
        assert L1 and L1[-1]['en'] == r['row'], (r['tag'], r['row'])
        L1[-1]['yfa'] = None if gp.startswith('(none') else gp
    else: print('  LIST: unexpected field', r['tag'], r['field'])
assert len(L1) == 184, len(L1)
for x in L1: x['pl'] = _tagpl(x['tag'])
# lines of the L1 region that are NOT a name line (the garbled numerals), the continuation lines, and the Kraken lines of the L1 region that we keep
NAMELINES = {x['pl'] for x in L1 if not x['lost']}
L1_DROP = {}
if PHASE == 1:
    for p_ in range(643, 647):
        for i_ in range(1, len(page_lines(p_)) + 1):
            if not (L1_FIRST <= (p_, i_) <= L1_LAST) or (p_, i_) not in inrange: continue
            if (p_, i_) in NAMELINES or (p_, i_) in CONT.values(): continue
            L1_DROP[(p_, i_)] = 'list: garbled numeral fragment (the figures were read at the plate: LIST-READINGS.tsv)'
    for k_, w_ in L1_DROP.items(): drops[k_] = w_
    # L2 (p0646.48-87): the numeral lines are dropped; the heading + row lines stay and get their plate figure in phase 2
    L2_KEEP = {48, 49, 50, 51, 53, 54, 55, 56, 57, 58, 59, 60, 61, 64, 65, 68, 71, 73, 75, 78, 80, 83, 85, 87}
    for i_ in range(48, 88):
        if i_ not in L2_KEEP: drops[(646, i_)] = 'list: garbled numeral fragment (read at the plate: LIST-READINGS.tsv)'
    drops[(642, 59)] = 'foot-note line of p0642 (fn 91, 92) read into the text (image check C: not text); kt-apply turned it into «—»'
else:
    from collections import OrderedDict
    # ---- L1 rows ----
    byline = OrderedDict(); prev_anchor = None
    for x in L1:
        if x['lost']:
            name = LOST[x['en']]; anchor = prev_anchor
        else:
            anchor = x['pl']; prev_anchor = anchor
            name = cur(*anchor)
            if anchor in CONT: name += ' ' + cur(*CONT[anchor])
        name = re.sub(r'\s+', ' ', name.replace('»', '').replace(']', '')).strip()
        if x['en'] == 'Adam': name = re.sub(r'^Ὁ\s+', '', name)
        txt = name + ''.join(' — ' + v for v in (x['years'], x['yfa']) if v)
        byline.setdefault(anchor, []).append(txt)
    for (p_, i_), parts in byline.items():
        a_ = cur(p_, i_)
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to='¶'.join(parts), source='list row: name from the Kraken line (image-checked), numerals as the plate prints them (LIST-READINGS.tsv, stint A2; one Greek line per row, as the English)')
        pat.append(q); new.append(q); LIST_BREAKS.add((p_, i_))
    # ---- L2 rows (p0646.50-87): the plate's row text + the plate figure(s) ----
    PL = {}
    for r in LISTRD:
        if L1_LAST < _tagpl(r['tag']) <= (646, 87) and r['row'] != 'dated events': PL[(r['tag'], r['field'])] = r['greek_on_plate']
    # (line carrying the row's end, tag, row-start line)
    ROWS2 = [(50, 'p0646.50', 50), (51, 'p0646.51', 51), (53, 'p0646.53', 53), (54, 'p0646.54', 54), (55, 'p0646.55', 55), (57, 'p0646.56', 56),
             (61, 'p0646.61', 61), (64, 'p0646.64', 64), (65, 'p0646.65', 65), (68, 'p0646.68', 68), (71, 'p0646.71', 71), (73, 'p0646.73', 73), (75, 'p0646.75', 75),
             (78, 'p0646.78', 78), (80, 'p0646.80', 80), (83, 'p0646.83', 83), (87, 'p0646.85', 85)]
    for ln_, tag_, st_ in ROWS2:
        t_ = cur(646, ln_)
        yr = PL[(tag_, 'year of ruler')]; ya = PL.get((tag_, 'year from Adam'))
        t2 = re.sub(r'\s+[α-ωϛϟ]{1,4}ʹ\.?$', '', t_) if tag_ == 'p0646.55' else t_      # p0646.55: Kraken's own «λαʹ» at the line end is replaced, not doubled
        txt = t2.rstrip() + ' ' + yr + (' — ' + ya if ya else '')
        q = dict(page='p-0646', line=str(ln_), **{'from': t_}, to=txt, source='list row (L2): the figure(s) as the plate prints them (LIST-READINGS.tsv)')
        pat.append(q); new.append(q); LIST_BREAKS.add((646, st_))
    for ln_ in (48, 58): LIST_BREAKS.add((646, ln_))
    # ---- dated events: the plate's numerals into the prose ----
    EV = [r for r in LISTRD if r['row'] == 'dated events']
    for r in EV:
        p_, i_ = _tagpl(r['tag']); t_ = cur(p_, i_); gp = r['greek_on_plate']; f = r['field']
        num = r'[^\s.,»;·]+'
        if gp in t_: continue
        if f == 'year of the captivity': m_ = re.search(r'(ἤγουν τὸ )(' + num + r')', t_)
        elif f.startswith('year of'): m_ = re.search(r'(ἔτει )(' + num + r')', t_)
        elif f == 'year from Adam': m_ = re.search(r'(τὸ )(' + num + r')(?=[.,»]*$|[.,»]*\s)', t_) if re.search(r'Ἀδὰμ τὸ|Αδὰμ τὸ|τὸ ', t_) else None
        elif f == 'year from Christ': m_ = re.search(r'(Χριστοῦ δὲ τὸ |Χριστοῦ τὸ |Χριστοῦ )(' + num + r')', t_) or re.search(r'(τὸ )(' + num + r')\.$', t_)
        elif f == 'day of month': m_ = re.search(r'(τὴν )(' + num + r')( τοῦ)', t_)
        elif f == 'month': m_ = re.search(r'(τοῦ )(' + num + r')( μηνὸς)', t_)
        elif f == 'synod number': m_ = re.search(r'(ἡ )(' + num + r')( γέγονε)', t_)
        else: m_ = None
        if not m_: print('  EVENT numeral not located', r['tag'], f, repr(t_)); continue
        old = m_.group(2)
        if old == gp: continue
        if f.startswith('year of') and old != gp and not t_.count(m_.group(1) + old) == 1: print('  EVENT ambiguous', r['tag'], f); continue
        if f == 'year of the captivity' and old.startswith('ο') and False: pass
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': m_.group(1) + old}, to=m_.group(1) + gp, source=f'dated event ({f}): the numeral as the plate prints it (LIST-READINGS.tsv, stint A2): Kraken «{old}»')
        pat.append(q); new.append(q)
