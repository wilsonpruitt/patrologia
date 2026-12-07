# BLIND FIXES — Maximus *Acta*, coordinator rulings on the blind read (2026-12-07). Reports: `data/briefs/MAXIMUS-ACTA-BLIND-READ-R{1..4}.md`.
Apply to the cards `translate/maximus-acta/ac-0NN.en.md` (the site chunk ↔ card map: 0001 ac-001, 0002 002, 0003 003, 0004 012, 0005 004, 0006 005, 0007 006, 0008 007, 0009 008,
0010 013, 0011 014, 0012 015, 0013 009, 0014 015b, 0015 016, 0016 017, 0017 018, 0018 019, 0019 010, 0020 011), then rebuild (Sonnet). Targeted Edits; renumber notes if one is added.

## R2 (0006–0010): 0 findings.

## R3 (0011–0015)
1. **F1 ACCEPTED (polarity-class, ac-015b §XXVII, col. 190).** Migne prints «solum supersubstantialis theologiæ ac incarnatæ dispensationis non abnegant et subvertunt mysterium»:
   *solum … non* = «all but» (a calque of μόνον οὐ). English → «they all but deny and subvert the mystery of the supra-essential theology and of the incarnate economy»; T note: «Migne
   prints *solum … non abnegant*, a rendering of the Greek idiom μόνον οὐ, "all but".» Fix the cruces entry that construes it as *non solum*.
2. **F2 ACCEPTED (ac-016 §XXX, col. 191).** «… fide nostra Christianorum, qui ex diametro … a veritate decidunt»: the *qui* are the adversaries, not the Christians: replace the English's
   added «[the faith of men] who» with «and they, diametrically, like their predecessors, … fall away from the truth» (the reader's wording; fit to the sentence).
3. **F3 ACCEPTED (ac-016 §XXXIII, cols. 192/193).** *duas et tantum quemadmodum naturas*: render *tantum* («only two»): the opponents' position is «one and two, that is, three».
4. **Term:** the heresy triad «confusio … phantasia … divisio» gets ONE rendering inside the triad: «phantasm» (ac-014 §XV «semblance» → «phantasm»). The by-sense ruling stands elsewhere.
5. **BUILD BUG (not English):** `src/greek/maximus-confessor-acta/0014.md` repeats the p98 L foot lines («…aposto-|operationem dogmatizant … anathematizantes, liquido, et absque ullo
   tegente velamine sanctos prophetas et aposto-»): the restored foot lines entered twice (LATIN-RESTORED-LINES vs the scaffold's own). The plate prints them ONCE. Fix at the source
   (kt-apply-latin ACTA branch / ac-015b.lines.tsv), and move `[0190]` to «los atque doctores» (col. 190 begins there; the English already has it there). Check every Latin-only chunk
   for the same doubling (grep each restored line's text: count must be 1).

## R1 (0001–0005)
6. **F1 ACCEPTED (ac-002, account §5, col. 117/120).** «ὧν χωρίς» = without which DOCTRINES (antecedent the doctrines, not the Church): fix the English per the report.
7. **F2 ACCEPTED (ac-002, account §9, col. 124 B).** The adulterator is the man who does not confess Christ to be what he is: «he who does not confess him … adulterates the whole
   mystery» — fix per the report.
8. **F3 ACCEPTED, certain (ac-003, heading of the letter to Anastasius, col. 132; plate p-0069 read by R1).** The plate prints «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΑΒΒΑ ΜΑΞΙΜΟΥ / ΠΡΟΣ ΑΝΑΣΤΑΣΙΟΝ
   ΜΟΝΑΖΟΝΤΑ.» clean, nothing between: English heading «OF OUR FATHER AMONG THE SAINTS, ABBA MAXIMUS, TO ANASTASIUS THE MONK» (or the work's form for ἐν ἁγίοις); correct the crux
   that calls the line garbled / the Latin leaked. Greek: see item 11.
9. **F4 ACCEPTED (ac-003, letter to Anastasius, col. 132 B–C).** «ἀλλοιουμένην καὶ μεταπίπτουσαν» agree with κίνησιν: it is the MOTION that is altered/changes, the thing «altered by no
   principle of change» — fix per the report (Latin *alterabilem … motionem* agrees).
10. **For Wilson, not a fix:** ac-004 col. 137 C «and both the qualities and their causes» (printed καὶ αἱ ποιότητες …; Migne's note (a) gives κἂν αἱ ποιητικαί): the T note exists;
    Wilson may want the crux more visible.

## BUILD BUG 2 — unchecked OCR-table patches (`verify/GREEK-PATCHES.tsv` rows «OCR-TABLE … translator reading, not plate-checked»)
11. The builder applied the translators' OCR-table rows of kind heading/stray/space as patches. Most are sound (spaces; band letters; speaker labels ΜΑΞ./ΘΕΟΔ., which the readers saw
    printed; section numerals in sequence; headings rebuilt from garbled capitals). **Three classes must change:**
    - **A reading containing «…» is the translator's SHORTHAND, never text: never apply it literally.** p-0069.1 → «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΑΒΒΑ ΜΑΞΙΜΟΥ» / «ΠΡΟΣ ΑΝΑΣΤΑΣΙΟΝ ΜΟΝΑΖΟΝΤΑ.»
      (two heading lines, plate per R1); **p-0072.55 → «ἐπαχθῆναι, τὸν ὑπερήφανον καὶ» (drop only the «]»)** — the built Greek of 0005 shows «… καὶ» there now. Grep the built Greek
      for «…»: the count must be 0 unless the plate prints one.
    - **A patch that changes a LETTER of a real word** (not spacing, a band letter, a stray mark, a speaker label, a numeral or a rebuilt heading): read the plate before applying,
      else leave the printed form. Known: **p-0095.1 «Ασαιτὸν» → «σαι τὸ»** (the τὸν→τὸ change is unchecked: plate-read p95 line 1; if τὸν, keep τὸν and the English follows the
      sense as now); **p-0107.1 «θεορῆμον» → «θεορρῆμον»** (one ρ may be the print: plate-read; if one ρ, keep it, no note).
    - List every OCR-TABLE patch of the third kind you find beyond these two, with your plate verdict.

## R4 (0016–0020)
12. **F1 ACCEPTED (ac-018, col. 197).** *Martini summi et vere universalis papæ*: render *summi*: «… the supreme and truly universal pope».
13. **F2 ACCEPTED (ac-010, col. 204).** «καὶ ἔτι θαυματωθήσεται»: the subject is the book (Latin *admirationi habebit*): «and which will yet be made a wonder» (fit to the sentence).
14. F3 (Euprepes, col. 196): logged and deliberate; no change.

## BUILD BUG 3 — the Latin source differs from the plate where the English is right (R4, plate p101)
15. `src/greek/maximus-confessor-acta/0016.md`: col. 195 lost *Lazicæ* («patricius Lazicæ» printed); col. 196 has *Plurimi* where Migne prints *Plutimi* (L2 verdict: printed as such).
    Find why (an unchecked OCR-table row applied as text? a restored edge line dropped?) and **audit every Latin-only chunk**: every row of `verify/LATIN-APPLIED.tsv` whose source is
    `table` (not an image-check verdict) that changes a LETTER of a word must match a plate verdict or be reverted to the printed form; a word an edge row restored must be in the text
    once. List what you changed.

## Then
16. Rebuild (the *Acta* chain as in BUILD.md), confirm: «…» count 0 in the built Greek; the p98 foot lines once; `[0190]` at «los atque doctores»; *Lazicæ*, *Plutimi* in the Latin;
    every accepted finding in the built English. `node scripts/polarity-record.mjs maximus-confessor-acta --chunks 20 --sites 1 --note "blind read 4 Opus readers 2026-12-07; 1 site (§XXVII solum…non = all but), fixed"`, then `node scripts/preflight.mjs` → 12/12.
    Report: each item done, the audit lists, preflight. Do NOT deploy, push or commit.
