# The numbers (1)-(12) printed in the Greek text of the chapters KEY the twelve anonymous scholia (ENGLISH-FIXES: confirmed by subject, 12 of 12; T note at the scholia heading). Kraken / kt-rules stripped them with the other
# note calls (digits mostly lost), so each is put back here as text after its anchor word (the apparatus readers' orphanCall rows give page + word + line).
# The call for scholion 4 at I.75 (p0569.12) is PRINTED «(3)» (Migne's misprint for (4)): kept as printed. Plate-seen by the coordinator: p0569 (3), the others from the readers' anchorLine quotations.
CALLS = [
 (559, 1, 'γνώσεως', 1), (566, 46, 'φιλάργυρος', 2), (568, 2, 'λόγοις', 3), (569, 12, 'Ἰουδαῖοι', 3), (571, 8, 'ἀξίωμα', 5), (579, 42, 'κεῖν', 6), (581, 27, 'Λόγος', 7),
 (581, 37, 'ρῶν', 8), (582, 29, 'παρουσίας', 9), (586, 39, 'ἕξεως', 10), (587, 16, 'Δαβὶδ', 11), (587, 44, 'λόγον', 12),
]
for p_, i_, a_, b_, why_ in ((568, 1, 'κόσμος,ἰδίοις', 'κόσμος ἰδίοις', 'the lettered call (m) after κόσμος was read as a comma'),):
    t_ = cur(p_, i_)
    if a_ in t_:
        q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source='HAND (plate seen, applied after the table rows): ' + why_); pat.append(q); new.append(q)
    else: print('  CALLFIX not applicable', p_, i_, a_)
ncall = 0
for p_, i_, w_, n_ in CALLS:
    t_ = cur(p_, i_)
    m_ = [m for m in re.finditer(r'(?<![\wά-ώἀ-ῼ])' + re.escape(w_) + r'(?![\wά-ώἀ-ῼ])', t_)] if w_ not in ('κεῖν', 'ρῶν') else [m for m in re.finditer(re.escape(w_) + r'(?![\wά-ώἀ-ῼ])', t_)]
    if not m_: print('  CALL not found', n_, p_, i_, w_); continue
    m_ = m_[0]; a_ = t_[m_.start():m_.end() + 1]; b_ = (('χεῖν' if w_ == 'κεῖν' else w_) + f' ({n_})') + t_[m_.end():m_.end() + 1]
    if t_.count(a_) != 1: print('  CALL ambiguous', n_, p_, i_, repr(a_)); continue
    q = dict(page=f'p-{p_:04d}', line=str(i_), **{'from': a_}, to=b_, source=f'scholion key ({n_}) as printed in the Greek text (kept: it keys anonymous scholion; apparatus reader orphanCall row; position chosen by the reader\'s anchorLine; see ct-calls.py)'); pat.append(q); new.append(q); ncall += 1
print('scholion keys (n) restored:', ncall)
