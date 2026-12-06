# applied AFTER the OCR-table rows: POST += [(page, line, from, to, why)]
POST += []
for _l, _n in ((597, (27, 39)), (598, (3, 10, 19, 38)), (599, (10, 25, 33, 43))):
    for _i in _n: POST += [(_l, _i, 'Ϟ', 'ϟ', 'koppa numeral (90-99) in the plate\'s form ϟ (the table rows wrote the capital Ϟ)')]
POST += [(600, 8, 'ΣΧΟΛΙΑ', 'ΣΧΟΛΙΑ.', 'heading as the plate prints it (the asterisk call stripped; the foot note is on the cruces page)')]
POST += [(600, 9, 'ἐπιτυγχανόντων τῶν', 'ἐπιτυγχανόντων τινῶν τῶν', 'scholion 1: the plate prints τινῶν (blind read R3 on p0600; BLIND-FIXES R3 F6)')]
