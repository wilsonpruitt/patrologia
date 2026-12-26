# CENSUS, C3 (11526), 2026-12-25

Files: CENSUS-NEGATIVES.tsv, CENSUS-SCRIPTURE.tsv, CENSUS-VERSES.tsv, CENSUS-SHARED.tsv, CENSUS-DOUBLES.tsv, CENSUS-TERMS.tsv. Scripts census_*.py (adapted from C2).

## Negatives
56,144 words in the 49 chunks (notes and anchors left out); 1,221 negatives (non, nec, ne, neque, nisi, nihil, nullus-forms, nunquam, nemo, haud) = 2.2%. Highest density chunk 0005 (56 in 1,397 words, 4.0%), then 0044 (46), 0048 (45). Per chunk: CENSUS-NEGATIVES.tsv. No negative was found missing or added by the plate comparison (all 29 sweep "neg1" flags viewed: noise).

## Scripture
271 notes (TEI count by the chunker): 184 locator and quotation agree with the Clementine chapter, 56 flagged by the script (most are quotation-extraction misses where the note belongs to a later quotation), 20 unparsed abbreviations (Cant., Agg., Mich., Thren., Tob., Habac., I Paral.), 7 "Ibid." continuations, 4 with no quotation. After checking the 56 against the verse text, the locators that DO NOT FIT, as printed (the s262 OCR agrees with the TEI in each; reads at 300 dpi were done only for Ps XX):
- 0272C (Psal. XX): "Oblitus est Deus, avertit faciem suam" is Ps 9:32 (Clementine).
- 0353B (Psal. CLII): "Anima mea sicut terra sine aqua" is Ps 142:6.
- 0358D (Rom. XVIII): "legis est charitas" is Rom 13:10. 0367D (Rom. XVIII.): "O altitudo divitiarum" is Rom 11:33 (OCR of the plate reads xvii).
- 0383C (II Cor. XXI): "dijudicaremus" is 1 Cor 11:31.
- 0360B (Psal. I): "Omnia quaecunque voluit fecit" is Ps 134:6 (the piece's own lemma).
- 0375B (Psal. XV): "Miserator et misericors Dominus" is Ps 102:8 or 110:4 or 144:8.
- 0376B (Job XXXI): "laudabant astra matutina" is Job 38:7.
- 0398D (Psal. LVIII): "Multiplicati sunt super capillos" is Ps 68:5.
- 0390A (Job XVII): "Neque enim reprehendit me cor meum" is Job 27:6.
- 0379A (Psal. XLIV): "Justus Dominus in omnibus viis suis" is Ps 144:17.
- 0351A (Psal. CX): "eloquia tua, super mel ori meo" is Ps 118:103.
- 0347C (Psal. X): "Desiderium pauperum exaudivit Dominus" is Ps 9:38 (Hebrew numbering).
- 0404A (Psal. CXXXVII): "Imperfectum meum viderunt oculi tui" is Ps 138:16 (Hebrew numbering).
- 0332A (Deut. XXXII): "Scio quod post mortem meam inique agetis" is Deut 31:29.
- 0389D (Jer. IV): "Velociores fuerunt persecutores nostri aquilis coeli" is Lam 4:19.
All are Migne's own (or his source's); none was patched (rule: never patch what s262 prints). The plate print was confirmed only by OCR for most; a plate read at 300 dpi before any [sic:] is owed.

## Verses expounded by annotation (CENSUS-VERSES.tsv)
II = Ps 2:1-3 (+ further lemmas); XXX = Ps 4:9 (the numeral is wrong, see RULING 3); XXV = 25:1,2,4...; XXVIII = 28:1-4,7-8...; XL = 40:10; XLIV = 44:10; LXXIV = 74:9; LXXX = 80:6 and (second piece) 80:11; LXXXIV = 84:11; XCVIII = 98:6; CIV = 104:12; CXIII = 113:4; CXVII = 117:15; CXVIII = 118:22, 118:135, 118:136 (three pieces); CXXI = 121:1; CXXXIV = 134:6 and 134:7; CXXXVIII = 138:16; CXXXVI = 136:2; CXXXIX = 139:2; CXLIII = 143:1; LXXI = 71:6; XC = 90:5; Habacuc = Hab 3:2. Wording differences: the lemma of XXX prints "requiescum" (Clementine requiescam), on the plate; no other lemma was seen to differ in a way a word-share test shows (share >= 0.8).

## Shared runs (8+ words, CENSUS-SHARED.tsv): 488 runs
11093 (Miscellanea): 152 runs, 1,707 words, longest 40: see ATTRIBUTION.md. Others: 11535 (37 runs, 402 words), 11527 (27, 264), 11544 (23, 241), 11052 (25, 239), 11528 (18, 174), 11065, 11082, 11529, 11083. Outside 11093 the longest runs are 14-19 words and are Scripture quotations (Phil. 2:6, Ps 134:6, Is 11:2, Ps 41:4 etc.). "live" column: runs against works already in src/english are marked live.

## Doubles inside the work (CENSUS-DOUBLES.tsv)
229 runs of 8+ words. None is a repeated passage: the longest (36 words) is the lemma of Ps XC (0387C) repeated inside the piece (0392B, 0396D), then recited lemmas (Ps II at 0269B/C; Ps CXLIII 0379/0384B/C; Ps XCVIII 0329B/C/0334C). The two LXXX pieces, the two CXXXIV pieces and the three CXVIII pieces start from different verses: no double.

## Term table
CENSUS-TERMS.tsv (forms by sheet column). Totals: virtus 119, tentatio 118, mons 76, cogitatio 74, desiderium 63, amor 60, vitium 57, meritum 51, gratia 48, spiritualis 45, ratio 45, collis 45, contemplatio 39, charitas 38, timor 34, vox Domini 35, superbia 32, intelligentia 25, affectus 25, concupiscentia 25, affectio 24, carnalis 22, humilitas 20, daemones 18, nubes 11, malignus spiritus 14 (all word orders), litteralis 3, moralis 2, mysticus 4, allegoria 6, tonitruum 1, sensualitas 0, meditatio 1, speculatio 3.
