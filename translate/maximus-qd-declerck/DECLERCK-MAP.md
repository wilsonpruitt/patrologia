# Declerck map (CCSG 10) — structure and counts

Made 2026-12-05 from the page images (pdf 257–425, concordances pdf 427–434 used as a check). No Greek transcribed.
Data: `DECLERCK-MAP.tsv` (331 rows = 239 text units + 92 cross-reference stubs).

## Structure
- ed. page = pdf page − 254 (Greek text = Declerck pp. 3–171; Qu. 1 begins pdf 257).
- **Main series (Vat.gr.1703 order), Qu. 1–195**: pp. 3–136. Headings carry cross-refs to the other recensions in parentheses
  (I,n = selectio I; II,n; III,n), plus Migne's column at the right margin where Migne prints it.
- **Selectio I, Qu. I,1–I,83**: pp. 137–164 (title "ἐρωτήσεις διάφοροι καὶ ἐκλογαὶ…"). Only some I-numbers carry text:
  I,1–12, 25, 27–31, 33–37, 45, 67–72, 77–79, 81–83 (36 units). The rest (47) are bare heading stubs like `Qu. I,13 (19)` pointing to the main-series unit that holds the text.
- **Selectio II, Qu. II,1–II,27**: pp. 165–169. Text only at II,6, 7, 8, 9, 14, 18, 23 (7 units); 20 stubs.
- **Selectio III, Qu. III,1–III,26**: pp. 170–171. Text only at III,1; 25 stubs.
- Total text-bearing units = 195 + 36 + 7 + 1 = **239**. Stubs = 47 + 20 + 25 = 92 (marked `STUB`, lines 0, in the TSV; do not translate).
- Line numbers restart at 1 in every unit and count the question too (heading excluded). `lines` = last printed line number
  (taken from the running heads / margin 5-markers). Reliable to ±1 on a few units (I,6-type short ones, II,6, II,18, Qu. 110).
- Concordance "Comb." column = Combefis = Migne numbering (1–79); it agreed with every margin PG column I read.

## Counts (239 text units)
- With a PG column (in Migne): **79** (46 in the main series + 33 in selectio I). They map one-to-one onto Migne's Qu. 1–79 (`migne_q`).
- Without a PG column (NOT in Migne): **160** = 149 main + 3 in I (I,81, 82, 83) + 7 in II + 1 in III.
- **Total printed lines of the not-in-Migne units: 2,692** (main 2,587; I 23; II 62; III 20). At ≈9 words/line ≈ 24,000 Greek words.
  (All 239 units: 3,782 lines; the 79 Migne units: 1,090 lines.)
- **Migne's 79: none missing.** Every Comb. number 1–79 appears in Declerck, either as a main-series unit with a PG margin or as a selectio-I text unit.
  Comb. 68–70 are bracketed in the concordance (see below).

## Odd cases
- Lacunae printed as `***`: Qu. 1 (opens with a gap), Qu. 167 (ends with one), **Qu. 168 (question lost; one fragment line)**,
  **Qu. 188 (breaks off at line 14, no answer)**, **Qu. 195 (question breaks off at line 4, no answer; last unit of the main series)**.
- Qu. 192 is 15 lines and Qu. 191 is 63 lines (long, one gospel scene); Qu. 80 is 134 lines (longest), Qu. 17 91, Qu. I,68 51.
- Qu. 38 carries a bracketed alternative `[Περὶ τοῦ αὐτοῦ ἄλλως]` at lines 24–28 (counted in its 28).
- Qu. I,69, I,70, I,71 are printed wholly in square brackets (Comb. [68], [69], [70]; his notes trace them to Isidore of Pelusium's letters, not Maximus). They do have PG columns (841D–844B).
- Qu. 32 is headed as by "Cyril of Alexandria" (title line inside the unit). Qu. 95–102 are Gregory Nazianzen, 105 Gregory, 107–110 Basil, 137 Gregory (his source footnotes); he does not mark them doubtful.
- Qu. 16 prints a variant text ("Textus selectoris") in the apparatus; apparatus, out of scope.
- No unit is printed twice; the 92 stubs are the only duplicated headings. Margin folio marks (e.g. 47v) were told apart from PG columns by the A–D letters.
- Multi-column PG ranges are recorded as printed (e.g. Qu. 17 = 852C-856B).
- `crossrefs` = the parenthesised refs as printed in the heading (for stubs: the target main Qu. number, then any other refs).
