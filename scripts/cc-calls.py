# The numbers (1)-(50) printed in the Greek text of the chapters KEY the fifty anonymous scholia (ENGLISH-FIXES §D14: confirmed). Kraken / kt-rules stripped them with the other note calls, so each is put back
# here as text after its anchor word (the apparatus readers' orphanCall rows give page + word; the line is chosen by the chapter / the scholion's lemma, or by the plate where the word repeats).
# SEEN at the plate by the builder: (1) p0493, (13) p0504, (22) p0525, (24) p0527, (35) p0535 [«(55)» in the reader's note: the plate prints (35)], (41) p0543, (44) p0544 [second digit blurred; by sequence and IV.60 = 44], (47) not on the line below.
# Not printed / not recoverable on our scan, so absent: (18) (p0511, ink smear), (27) (ink smear, p0527/p0529).
CALLS = [
 (493, 21, 'ἐνοχλοῦντες', 1), (494, 13, 'Θεὸν', 2), (494, 35, 'ψυχή', 3), (495, 25, 'Θεὸν', 4), (497, 5, 'Θεοῦ', 5), (498, 7, 'γνώσεως', 6), (500, 33, 'σωματικά', 7), (500, 40, 'πάθη', 8),
 (502, 13, 'ἡδονῆς', 9), (502, 32, 'ἐλεημοσύνη', 10), (503, 35, 'μενος', 11), (503, 39, 'θῇ', 12), (504, 29, 'γνώσεως', 13), (505, 34, 'ἐντολῶν', 14), (506, 3, 'ἐλευθερωθῆναι', 15),
 (508, 34, 'ζητοῦσιν', 16), (511, 38, None, 17), (518, 11, 'νοήμασιν', 19), (521, 2, 'ἐπιφορᾶς', 20), (524, 9, 'πης', 21), (525, 18, 'σοφίας', 22), (527, 29, 'λογισμούς', 23), (527, 32, 'φύσιν', 24),
 (528, 45, 'μακάριοι', 25), (529, 9, 'Θεῷ', 26), (531, 19, 'ἡττωμένων', 28), (531, 40, 'φρονοῦσιν', 29), (532, 10, 'λογισμὸς', 30), (532, 24, 'καταξιωθέντων', 31), (532, 35, 'τρεπόμεθα', 32),
 (533, 41, 'πάθος', 33), (534, 23, 'τριος', 34), (535, 30, 'λογισμῷ', 35), (540, 21, 'ἐνάρετον', 36), (540, 28, 'ἔπαινον', 37), (540, 51, 'ἐργαζομένους', 38), (542, 26, 'ἐνεργεῖ', 39),
 (543, 21, 'πται', 40), (543, 34, 'Χριστὸν', 41), (544, 5, 'ἐκκαθαίρουσαι', 42), (544, 7, 'ἐστιν', 43), (544, 18, 'ἀπεργάζεται', 44), (546, 17, 'τριβόλων', 45), (546, 38, 'μίᾳ', 46),
 (547, 5, 'Τριάδος', 47), (548, 17, 'καταφρονοῦντας', 48), (548, 19, 'συκοφαντίας', 49), (549, 1, 'ἐκταρασσόμενα', 50),
]
ncall = 0
for p_, i_, w_, n_ in CALLS:
    t_ = cur(p_, i_)
    if w_ is None:                                   # (17): printed after the numeral, before the first word
        a_ = 'Ὅταν ἀκούσῃς'; b_ = f'({n_}) Ὅταν ἀκούσῃς'
    else:
        m_ = [m for m in re.finditer(r'(?<![\wά-ώἀ-ῼ])' + re.escape(w_) + r'(?![\wά-ώἀ-ῼ])', t_)]
        if not m_: print('  CALL not found', n_, p_, i_, w_); continue
        m_ = m_[0]; a_ = t_[m_.start():m_.end() + 1]; b_ = w_ + f' ({n_})' + t_[m_.end():m_.end() + 1]
    if t_.count(a_) != 1: print('  CALL ambiguous', n_, p_, i_, repr(a_)); continue
    q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source=f'scholion key ({n_}) as printed in the Greek text (kept: it keys anonymous scholion {n_}; apparatus reader orphanCall row; position chosen by the chapter / the scholion; see cc-calls.py)'); pat.append(q); new.append(q); ncall += 1
print('scholion keys (n) restored:', ncall)
