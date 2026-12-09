# Image check findings: Dionysius, De caelesti hierarchia (CH)

Plate read 2026-12-08 against `raw/kraken/dionysius-ch/pages/` (600 dpi page images; the only scan is 133 ppi, so breathing-only, circumflex-loss and single-mark ἢ/ἡ calls are `?` and patched as orthography).

## Counts (IMAGE-CHECK.tsv)
- Table (418 OCR rows): R 318, ? 58, P 38, M 4 (the 4 Migne misprints in verify/PRINT-ERRORS.tsv: p0068.33 ἐκυέσθαι, p0100.42 παραδσδομένην, p0104.02 ἐκφαντιρία, p0169.40 συζευτικὴν).
- Doubts (DOUBTS.tsv, in span): P 363, R 16.
- Extra rows: R 1, ? 1 (p0069.33, small mark between τας and call 43).

## Plate readings of the named doubts
- p0068.33 ἐκυέσθαι (υ), no foot variant (M). p0069.28 αὐτὸ with call 41 (foot: αὐτούς, D.). p0098.08 αὐτοῖς ⁹⁸ λογίοις (foot 98: lege ἐν τοῖς). p0101.11 ἱεραρχῶν, no call; p0101.12 ἀρχῶν. p0104.27 «αἰσθητῶν συμβόλων νοερῶν ²⁴ θεωρούς;» nothing lost (foot 24 ἢ νοερῶν). p0106.22 ναῶν (α) with call 33 before it. p0131.09 ἢ ἵνα. p0137.12 ἑκάστη with call 77 (foot: Bud. ἑκάστῃ; Ch. S. αὐτῇ). p0151.25 συγγενέσι. p0165.25 ταὐτοκίνητον. p0103.37 ἀναπεπλασμένον, call 17. p0147.23 ἠξίω-|ται, call 89 on θεϊκῆς. p0120.09 προϊοῦσα, call 44 (foot: Ch. προϊοῦσαν). p0104.46 ἀμέσῳ, call 25 (foot: ἀμέσως). p0121.03 full stop (call 50 before it). p0150.08 ὁ ends title line 1. p0153.17 μετουσία (subscript ?). p0153.39 αἰτίας, call 20. p0153.47 τῶν σεραφὶμ. p0153.52 ὁ (accent ?). p0154.21 ᾗ (?), call 34, closing ")" printed after the call. p0168.04 ἀποδέ-|δεικται with a comma, no closing parenthesis. p0166.27 πληθεύει, call 44 (foot: πληθύνει). p0163.59-60 are the Latin header and foot call 13 («Οἱ πέλυκες…», apparatus): deleted from the Greek. Two `plate?` doubts: p0105.42 full stop (R); p0061.12 `(ἣ τὰς…` parenthesis (R).

## English changes needed (for the coordinator)
- ch-002: p0069.28 plate αὐτὸ (variant 41 αὐτούς; English uses αὐτά); p0068.33 plate ἐκυέσθαι (misprint; English assumes ἐκθέσθαι); p0073.22 stop after ἱερῶς; p0073.30 ἐπίπνοια!; p0070.14 stop before ἀλλ᾿.
- ch-004: p0089.29 plate ἑκάστη (call 84); English follows ἑκάστῳ.
- ch-005: p0098.08 plate αὐτοῖς λογίοις; English uses ἐν τοῖς (Migne's conjecture, call 98).
- ch-006: p0100.42 plate παραδσδομένην (misprint); p0101.11 plate ἱεραρχῶν, English has ἱεραρχιῶν.
- ch-007: p0103.37 ἀναπεπλασμένον (English -πλησμένον); p0104.02 ἐκφαντιρία (misprint); p0104.46 ἀμέσῳ (English ἀμέσως); p0106.22 ναῶν (νόων assumed); p0106.26 plate doubled accent πάρόντα.
- ch-008: p0120.09 προϊοῦσα (English προϊοῦσαν); p0121.03 full stop (table assumed comma).
- ch-010: p0137.12 ἑκάστη (English follows ἑκάστῃ).
- ch-012: p0147.11 full stop (table assumed comma).
- ch-013: p0153.39 αἰτίας (English assumed αἴτιος); p0153.47 τῶν σεραφὶμ (table has τὸν).
- ch-015: p0164.18 raised stop after ἐκείνων; p0165.32 ἀκαταλίπτως (English ἀκαταλήπτως); p0166.27 πληθεύει (English πληθύνει); p0166.41 comma after θεῖα.
- ch-016: p0168.04 no closing parenthesis; p0168.01 νόων; p0169.40 συζευτικὴν (misprint for συζευκτικὴν).
- Capital Θ/Λ kept on the plate at p82.41, p83.06, p83.08, p83.25 (no sense change).
- Chapter heads: the plate prints no numeral sign on Β. (ch-002), Δ. (ch-004), Ε. (ch-005), Η. (ch-008); the OCR tables show raw OCR only, so no table row needed editing.

## Greek patches and bands
- `verify/GREEK-PATCHES.tsv`: 108 rows (title greeting p-0060 3-4 as printed with iota under each Ω; chapter heads; call glyphs; orthography for `?` rows). All simulate cleanly against `checked/` plus band strips. Four patches that merely removed band letters (p-0061 1, p-0101 1, p-0131 1, p-0147 1) were dropped because GREEK-BANDS strips them.
- `verify/GREEK-BANDS.tsv`: 9 `strip_from` values updated to the new `checked/` text; 3 stale strips (p-0103 10, p-0104 1, p-0169 42) cleared (kt-apply removed the junk); all 36 remaining strip_from values match `checked/` exactly.
- Step 0: p161 B absent (only A at line 5); p164 D not found; estimated y (p83 C, p90 C, p130 A, p153 C, p131 D) and the ±1-line rows left as recorded, plate confirms letter positions (p130 A1/B16/C27; p131 A1/B14/C~29/D~36; p153 A1/B16/C31/D46).
