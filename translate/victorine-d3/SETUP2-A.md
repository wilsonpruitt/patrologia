# SETUP2-A: reader A report (idno 90031, cols 469C-544C, chunks 0000-0027)

Sheets read by eye, every printed line, both columns, four crops each: 469 to 543 odd (38 sheets). Package ends at 544C; 544D (TIT. CXIX opening) is on sheet 543 but belongs to the next package and was not read.
Files: tools/pass2-A.json (12 patches, each find tested once in the TEI slice and once in its chunk), FLAGS2-A.tsv (462 verdicts), PASS-LOG-A.md.

## Patches (12)
Sense-changing (a non-word or a change of sentence): 0472A putaro>putare; 0481D muttas>multas; 0501A 'astrictus, homo' > 'astrictus. Homo'; 0521A poeniientia>poenitentia; 0522C emim>enim; 0530C cognoceres>cognosceres.
Stops only: 0501B (two commas), 0502B (comma after pietatis), 0504D (spaced hyphen > raised point), 0508B (comma after 'qui' removed), 0520A (TIT. LXXXIX 'De Dei. mulieris' > 'De Dei, mulieris'; chunk 0018 front-matter `heads:` line 13 carries the same fault and needs the same comma, the find is anchored on '## '), 0544B (full stop after existimes).

## PLATE (both prints share the fault; not patched)
0475C 'ex verbo bono verum bonum' (vero); 0477A 'sive virtute' (sine); 0481D/0482B 'contrairet', 'reformabit pacatus sit totus'; 0486D 'vel peractum'; 0493A 'excipiens. corda'; 0498A 'tranfusa'; 0504A 'adversitate ... adversitate' (prosperitate); 0513D 'quomodo au quando'; 0516B 'aescen-/dentem' (ours has descendentem); 0535C 'haberem sacramenti'; 0535D 'promit it'; 0536D 'abrenuntatione'; 0537D 'tribula-/lationis'; 0541D 'ut, sicut Deus vos reficere dignatus' (verb wanting); 0523B 'Creator is'; stop lacking before a capital: 0501C, 0516B, 0521D, 0534C, 0534D, 0535D.
## VARIANT (prints differ; a54 rules; no patch)
0479A lupidatis (a54) / lapidatis; 0479B buytrum / butyrum; 0479D demonstaret / straret; 0506A quia / qui ab initio; 0508D Magnan ecessitate / Magna necessitate; 0509A moveris, / noveris; 0519A infirmitate. descendit / infirmitate, descendit; 0522A habet s / habetis; 0528A delexit / dilexit; 0530C malignitas. quanto / no stop.
## Foot notes
497/498 (48) after 'pervenientes' end 0497D: "Idem videre est apud S. Ignatium ... De duobus vexillis. - ED. PATROL."; ours [fn: 48] matches.
501/502 (48*) mark after 'habebit regem in patria' (end of TIT. LVI, 0502C): "De misericordia et veritate quomodo inter se disceptariut [sic, a54; disceptantur?], vide circa principium, inter Exegetica in Scripturam sacram." OURS HAS NEITHER MARK NOR NOTE: a lost foot note, not patched (nothing to anchor a find; needs [fn: 48*]-type insertion by the coordinator).
503/504 (49) "Eadem, paucis mutatis, leguntur in titulo 60.": mark printed at the head of the first text line of TIT. LXII; ours puts [fn: 49] inside the heading (position differs, text matches).
511/512 (50): "De mutabilitate rerum temporalium. Vide inter Homilias, hom. 13 in Ecclesiasten." mark after 'videntur' end of 0511A; ours matches.
519/520 (51): "Vulgat. non habet et praecavens in futurum." mark inside the italic quote at 0520B; ours matches.
All other sheets: foot nothing (rule fragments and signatures 'PATROL. CLXXVII.' / '17' on 521 only).
## Form notes (no patch)
0469 ours has '(I Cor. II)' in italics, print roman; 0540A '(Job XXXIX)' printed inside the italic quote and kept so in ours; 0544A the locator prints as '[Sap. x]' in square brackets, ours '(Sap. X) )'.
## Paragraphs
0470C: ours breaks at 'Videte', the print has no indent there. Every other print indent checked (TIT. openers, 'Duo:', 'Similiter', 'Insipientem', 'Cathedra doctoris', 'Sacramentum', 'Vis scire', 'In duobus') agrees with ours.
## Not read / caveat
Nothing in 469C-544C was skipped. Caveat: six of the nonwords above (cognoceres, emim, and the three VARIANT rows) were caught only on a second, machine-assisted pass over the OCR-listed flags after the first read missed cognoceres; the first read was by eye on all sheets, but I would not call letter-level reading exhaustive.
