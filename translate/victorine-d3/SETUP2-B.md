# SETUP2-B: reader B report (idno 90031, cols 544D-634A, chunks 0028-0061)

Sheets read by eye, every printed line, both columns, four crops each, enlarged where in doubt: 543 (544D only) to 633 odd (46 sheets), on a54; sheets 555, 557, 611, 613, 615, 617 on g79 alone (a54 lacks them); g79 also used wherever a54 was worn. 633: top half only, to CAP. LXXXII (634A); lower half is LIBER TERTIUS.
Files: tools/pass2-B.json (32 patches, each find tested once in the TEI slice and once in the chunk, no two overlapping), FLAGS2-B.tsv (588 verdicts), PASS-LOG-B.md.

## Patches (32)
Sense-changing: 0554B ipse>ipso; 0559A exercitatus>exercitatos; 0571D dittography deleted (sentence repeated once in ours); 0579D Salvatoricum>Salvator cum; 0581D ex rationem>ex ratione; 0595D Donamus>Ponamus; 0611B etsi>et si (g79 only); 0615C potes>potest (g79 only); 0551A heading 'a Deo et a se recessit'.
Non-words and letter slips: 0567D eommune, 0569D praehentis, 0573A vinae (vivae), 0575C heading quadruptici (quadruplici; chunk 0040 front-matter heads[] needs the same), 0593A clandit and Ocuti, 0604C tumeus, 0621D magi, 0624D factu.
Stops and italics: 0556B etc. », 0557D colon out of italics, 0560C, 0560D, 0578B, 0607A, 0611A, 0611C (two), 0612A, 0614C (two), 0617A, 0629A.
Heading patches: the find is anchored on '## ' so only the body line matches; the front-matter heads[] line of chunks 0030, 0032 and 0040 carries the same words and needs the same edit.

## PLATE (both prints share the fault; not patched)
0585D title number TIT. CCXVI (needs CXCVI); 0602D 'mondum'; 0604B 'virtututum'; 0629D 'vitae et fuge lutosa'; 0578B 'debitem' (a54) / 'debitum' (g79), expected debitam. g79-only sheets (the other print is absent, so flagged PLATE? and ours kept): 0555B sapienta, 0556B Sis, 0556C simulitudinem, 0558A Fili, 0613A importunat, 0616A seccati, 0616B 'non ipsius' (nos), 0625A 'concedente„'.
## VARIANT (prints differ; a54 rules unless slip)
0547B reficitur; / ,; 0555A, 0555C, 0558C (stops, g79 only); 0558D g79 lacks the fourth 'alii' clause (ours four, kept); 0581A velanime / velamine; 0615C '!' / '?'; 0622D a54 prints the 'aliis in prosperitate' clause twice, g79 once (ours = a54: translator to choose); 0626D 'ad Dona' / bona.
## Foot notes
573/574 (52) after 'possit culpare' end 0574D: "De septem peccatis mortalibus, et de effectibus eorumdem, vide tomum primum in Matthaeum, De Oratione Dominica."; ours [fn: 52] matches.
579/580 (53) after 'novissime factum est' 0580B: "De duabus scholis vide tom. primum circa principium.- Quod praecepta Dei multis nominibus significantur. Ibid.- De his qui in lege ambulant vel stant vel declinant. Ibid.- De tribus viis. Ibid."; ours [fn: 53] matches.
All other sheets: foot nothing (signatures 'PATROL. CLXXVII.' at 553, 585, 617 and '18', '19' only).
## Paragraphs
0600B 'Duas alas habet Deus': ours breaks, the print runs on from the Psal. xvi quotation. Every other print indent checked agrees with ours.
## Form notes (no patch)
Headings CAP. LXI (col 623) and CAP. LXXXII (col 634) stand at the top of their column in print; the TEI sets the head before the pb, so our anchor sits one column early. 0613A CAP. XVII (g79 clips the line to '(VII.'; sequence needs XLVII; ours kept). Greek at 0581C correct (print has no spaces inside the brackets). 0597C animus and 0566B juste already patched by setup.
## Not read
Nothing in 544D-634A was skipped. Caveat: g79-only sheets rest on one print; stops at line ends are the least sure readings.
