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
