# mid-line speaker-label breaks in the Disputatio (pp. 71-89): a '¶' placed before ΜΑΞ. / ΘΕΟΔ. / ΕΠΙΦ. when the label does not open the line or follow a numeral that opens it (placed from the labels)
SPK = re.compile(r'(?<![Α-Ω])((?:ΜΑΞ|ΘΕΟΔ|ΕΠΙΦ)[ʹ́]?\.)')
NUMS = re.compile(r'^[Α-ΩϚϛ]{1,3}[ʹ΄\']\.\s*')
nmid = 0
for (p_, i_) in sorted(inrange):
    if (p_, i_) in drops or not (71 <= p_ <= 89): continue
    t_ = cur(p_, i_)
    for m_ in SPK.finditer(t_):
        pre = t_[:m_.start()]
        if not pre.strip() or NUMS.match(t_) and len(NUMS.match(t_).group(0)) >= len(pre): continue
        a_ = t_[max(0, m_.start() - 6):m_.end()]
        if t_.count(a_) != 1: print('  MID ambiguous', p_, i_, repr(a_)); continue
        b_ = a_[:len(a_) - len(m_.group(1))].rstrip() + '¶' + m_.group(1)
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='paragraph break before a speaker label that stands mid-line (placed from the label)'); pat.append(q); new.append(q); nmid += 1
        t_ = cur(p_, i_)
print('mid-line speaker breaks', nmid)

# narrative paragraph starts inside a speech line (the English sets them as paragraphs of their own): placed by hand, matched to the English by sequence
HAND_MID = [(77, 30, 'διδασκάλων; καὶ ἤγαγε', 'διδασκάλων;¶καὶ ἤγαγε'), (77, 40, 'ἐνοσήσατε. Καὶ προ-', 'ἐνοσήσατε.¶Καὶ προ-'), (77, 47, 'αὐτοῦ. Καὶ', 'αὐτοῦ.¶Καὶ'),
            (77, 52, 'Νεστορίου. Καὶ παραγαγὼν', 'Νεστορίου.¶Καὶ παραγαγὼν'), (80, 8, 'λέγω. Τότε', 'λέγω.¶Τότε'), (81, 11, 'ὑμῖν. Καὶ', 'ὑμῖν.¶Καὶ')]
for p_, i_, a_, b_ in HAND_MID:
    t_ = cur(p_, i_)
    if t_.count(a_) != 1: print('  HAND_MID NOT APPLICABLE', p_, i_, repr(a_)); continue
    q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='paragraph break before a narrative sentence inside a speech line (hand-placed, matched to the English paragraph by sequence)'); pat.append(q); new.append(q)
    print('  hand-placed paragraph break', p_, i_)
