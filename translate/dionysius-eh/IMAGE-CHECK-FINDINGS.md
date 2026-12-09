# EH image check: findings (plate read 2026-12-08)

Scan: 133 ppi, so breathing/accent-only calls are `?` and patched as orthography (GREEK-PATCHES, "orthography:" rows).

## Counts (IMAGE-CHECK.tsv, 1,147 rows)
- Table (560 OCR rows): R 404, ? 109, P 40, M 7.
- Doubts (587 DOUBTS rows read at the plate: 568 witness + 19 head/numeral rows): P 435, R 146, ? 5, M 1. Most doubts-R rows duplicate a table row (kind `witness`, not applied twice); 15 are kind `doubt` and applied.
- M (Migne misprints, verify/PRINT-ERRORS.tsv, 9 rows): p0242.01 τι (for τὸν), p0242.02 κατεληλυνότα, p0242.38 τελεῶν, p0267.10 ἱερουρ-νουμένης, p0268.05 φμοῦ, p0276.38 γκαῖον, p0283.30 ἁγι-στείαις, p0284.06 ποοτιθέντα.

## Named doubts, as the plate prints them (call numbers = Migne foot variants)
- p0186.25 αὐτὴν, call 78 after it (not αὐγήν). P.
- p0196.33 four letters ἱέτω/ἰέτω (breathing unresolved), call 97, raised stop; not ἴτω.
- p0199.19-20 «διαγγέλλουσα;» (Greek question mark), «Αὕτη ²² δ᾽ οὖν»; the ")" was the call glyph.
- p0202.03 σοφο-|νομοθεσίαις (no υ, no circumflex).
- p0185.11 caps ΤΩ ΣΥΜΠΡΕΣΒΥΤΕΡΩ ΤΙΜΟΘΕΩ ΔΙΟΝΥΣΙΟΣ Ο, each Ω with iota; then ΠΡΕΣΒΥΤΕΡΟΣ.
- p0196.36 Ὀζίαν (P). p0196.38 Ἀβιούδ, accent unresolved (?).
- p0215.01 «σμίς ⁸¹ ἰόντα» (no δι-, no α). p0215.35 ἀνιόντων, call 91 (P).
- p0218.30 full stop after παντελῶς, then Οἱ (P).
- p0222.18-26: a plate line was lost (see below); lines as printed in the IMAGE-CHECK p0222.22 row.
- p0222.34 τὸν Θεῖον, capital Θ, call 56 (P).
- p0223.14 call 63 then a raised stop before οὕτω (not comma, not full stop).
- p0236.34 Roman Ι. before Περὶ (head ΚΕΦΑΛΑΙΟΝ Δʹ.).
- p0239.15 παν-|ἱέρους, call 98 on ἱέρους.
- p0239 foot: nothing lost; p0240.01 begins «πληροῦσθαι» (CHUNKS "48 lines" is an overcount: 47).
- p0242.03 ὑφ?ντα: a narrow ι/ε-like glyph (?); patched to ὑφέντα.
- p0242.43 ὑμῶν (P).
- p0242.47-p0243.06: parenthesis opens «(ἐν ᾧ» p0242.47 and closes at p0243.01 «ἁγιάζεται) πρὸς αὐτοῦ»; p0243.06 «διαβαινόντων.» has no ")".
- p0250.34 ὑπερβεβηκυιῶν, call 44 (P). p0251.10 comma after εἰς (P). p0251.16 σοφοποιούντων, call 47 (P).
- p0253.01-02 ἱεραρχι-|κὰ (band A at the line end).
- p0265.40 ἀποκληρώ-|σεις (κ), no call.
- p0266.07 ἐπιτρεπτικῇ (τ, no σ), call 96.
- p0267.10 ἱερουρ-|νουμένης (no γ): M.
- p0268.24 no parenthesis or quotation marks; p0268.39 Θεώσεως, call 9, no quotation mark.
- p0277.31 ἀδοκοῦντες, call 22. p0278.10 χειρίστην ζωὴν., no call. p0278.52 πλατὺς (ς), call 35 on the preceding word.
- p0279.24 ἀπο-|δεκτικαὶ (ε). p0280.26 μακάρισται, no call on it (call 51 on ἁπάντων).
- p0283.02 ἄπασι τοῖς θεοει-|δέσιν. p0284.01 ἕτεροι (ι). p0284.06 ποοτιθέντα, call 90: M.

## Lost line (p0222)
A whole plate line between p0222.22 «…εἰ τῆς πρὸς αὐτὸν» and «σάρκα ζωὴν…» was never segmented: «ἐφιέμεθα κοινωνίας, εἰς τὴν θειοτάτην αὐτοῦ κατὰ». Merged as a prefix of line 23 in ruled/ and checked/ (no line shift), logged in verify/RESTORED-LINES.tsv.

## English changes needed (coordinator; prose not touched)
- eh-001 p0186.25: plate αὐτὴν, not αὐγὴν ("beam" [?] and T note 11).
- eh-002 p0196.33: ἱέτω/ἰέτω (four letters), not ἴτω.
- eh-003 p0202.03: compound σοφο-νομοθεσίαις, not "σοφοῦ νομοθεσίαις".
- eh-004 p0215.01: «σμίς ἰόντα», not «σμίας διιόντα».
- eh-005 p0217.27: παν-ἱέρων (Kraken τέρων fixed).
- eh-006 p0222.22-23 and T note 11: the lost line is restored, so the sentence now construes; revise the [?].
- eh-006 p0222.34: plate τὸν Θεῖον (capital), «τὸ θεῖον» is a conjecture. p0221.19 plate πλήθους (same sense).
- eh-008 p0242.01: plate τι (misprint, English keeps τὸν). p0242.02 κατεληλυνότα and p0242.38 τελεῶν are misprints; English follows the conjectures.
- eh-008 p0242.47-p0243.06 and T note 13: parenthesis closes at p0243.01.
- eh-011 p0266.07: plate ἐπιτρεπτικῇ, not ἐπιστρεπτικῇ (T note 3).
- eh-011 p0268.24, p0268.39 (T note 10): no quotation marks or parenthesis printed.
- eh-012 p0277.31: plate ἀδοκοῦντες (ἀδικοῦντες is a conjecture). p0278.52: plate πλατὺς (πλατὺ conjecture).
- eh-004 p0215.35 stays [?]: plate ἀνιόντων. eh-005 p0218.30: the stop is a full stop (resolved).

## kt-apply and hand edits
kt-apply: 263 R rows (applied 200, applied~ 18, already 26, doubt-same 1, NOT FOUND 20 = hand-applied line-break sites). 47 hand edits were made in ruled/ first (line-break halves of words, p0217.28 ἱέρων, p0242.01-02, p0252.04 «νίας.» restored, p0253.08 stray ε emptied, p0201.45 μετ᾿). Audit of every APPLIED row (token diff of ruled vs checked): the first run damaged about 12 lines (a plate= form cut at "call"/";"/"(", doubled application of a word covered by both a table and a doubts row, a hyphen-split word merged onto the wrong line, e.g. p0254.32, p0255.40, p0269.23, p0277.27, p0282.31, p0282.49, p0252.03). All fixed in IMAGE-CHECK.tsv (corrected plate= forms; duplicate doubts rows demoted to kind `witness`) and re-run; the final diff shows no lost letters. Line counts of ruled/ and checked/ are equal on every page; the p0222 line-23 merge survives.

## Greek patches and bands
- GREEK-PATCHES: 154 rows (19 head patches, 1 repaired: p-0276:36 «κεκοιμημένοις»; plus stray/heading R rows and "orthography:" rows for `?`). A simulation of kt-to-site patched() over every row on the final checked/: 0 failures.
- GREEK-DROPS: 19 -> 19 + p-0216:3 «ν.» (§ numeral).
- GREEK-BANDS: 7 strip_from/strip_to rows re-synced, 6 cleared (the glued glyph is gone after kt-apply), 23 unchanged; 0 mismatches against checked/. Step 0 band issues (p185 A, p196 D not found; 48 ±1) were not re-opened.
