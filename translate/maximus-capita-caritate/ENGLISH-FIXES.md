# ENGLISH FIXES — Maximus *Capita de caritate*, after the image check and the apparatus (coordinator 2026-11-29; Opus fixer)

Edit ONLY `cc-0NN.en.md` in `~/patrologia/translate/maximus-capita-caritate/` (English + `## Notes`; never the `## OCR` tables). Targeted Edits; preserve every other word;
renumber a file's notes in order if you add or remove one (markers and definitions; every marker stays in its sentence). Read `CARD.md` first. For each row, read the Greek in the
scaffold `cc-0NN.md` (find the tag) and the verdict here; the plate verdicts are FINAL (read at 600 dpi). The apparatus is in `notes/result-{1..6}.jsonl` (the editor's notes, transcribed
from the plate, with working English in `en`). **No images, no web, no agents, no other files.**
Final message: each row, what you changed (old → new) or why nothing, and any row where the printed Greek does not construe.

**Bracket rule (the plate now read):** Migne's square brackets here are **the editor's apparatus set into the Greek**, with Latin sigla naming his witnesses: «[Fr. X]», «[edit. X]», «[ed. X]», «[Duo Regii X]», «[unus Reg. X]»,
«[alter Reg. X]», «[in uno Reg. X]», «[Reg. 1, X]», «[edit. et unus Reg. X]», «[al. X]», «[Calecas X]», «[Marg. Fr. …]». The English follows the PRINTED word (outside the bracket); the bracket goes in a T note that quotes it EXACTLY as printed
(siglum included: take it from the `bracket-inline` lines of the result files and the `plate=` comments of `IMAGE-CHECK.tsv`) and says what kind it is. The translators saw garbled sigla («r.», «v.», «Fv.», «Εv.», «εἰ»): **fix every quotation.**
Do not name the editor (say «the editor», «Migne prints»). Sigla are quoted, never expanded into names.

## A. The clipped pages — reconcile with the witness (the most important section)
1. **`WITNESS-CLIPPED.md`** gives the myriobiblos text of each clipped column: **p0502 (col. 977), p0514 (1001), p0516 (1005), p0530 (1033)** (p0528, p0542: not clipped after all, ignore their entries). On these pages the line openings
   are NOT on our scan; the translators supplied them, sometimes from the facing Latin alone. **Read each clipped page's Greek (scaffold) and English against the witness, line opening by line opening**, and correct the English where the witness
   gives a word the translator guessed differently. **Above all the NEGATIVES supplied from the Latin: II.49 «οὐ πάντως δέ», II.50 «Οὐχ ὁ μὴ ἀγαπῶν … οὐδὲ πάλιν …», II.62 «cannot …», II.63 «Let no one …», II.66 «It is not possible …»** — confirm each from the witness
   or report it unconfirmed. Settle the `[?]` at **II.66** and **II.69** from the witness if it has the words (then remove the `[?]`; T «supplied from the myriobiblos transcription: our scan clips this margin»).
2. **Terms the sweep left on the clipped pages** (apply them now): p0502 I.76 κακοπάθεια «affliction», I.80 τὸν θυμόν «anger»; p0514 II.56 φαντασίαι «images» ×2; p0516 II.66–67 πόνων «hardship(s)»; p0530 III.56 φιλαργυρία «love of money» ×2, ὀργῆς «wrath», III.57 φιλία «friendship».
3. Each clipped page keeps ONE T note: «Our scan clips the left margin of this column; the line openings are supplied from the myriobiblos transcription and the facing Latin, and are not checked against the plate.»

## B. Plate readings that bear on the English (verdicts final)
4. **II.3 p0505.31**: Migne prints παραφρονεῖν (M); the English «despise» (καταφρονεῖν, Latin *contemnamus*) stands; T «Migne prints παραφρονεῖν; the sense and the Latin need καταφρονεῖν.»
5. **p0529.14 (III.~40)**: Migne prints «τὸν τόπον ὑπομένωμεν» (M); the sense and the Latin (*laborem sustineamus*) need πόνον: English «hardship» (πόνος) + T «Migne prints τόπον».
6. **IV.35 p0541.22**: Migne prints «οὐ οὐράνιος» (M, plate clear): English «the heavenly» (ὁ) stands, T «Migne prints οὐ, a misprint for the article ὁ.» Same verse: Migne prints ἡμῶν (P): the English «your» (Matthew, Latin) keeps its T note.
7. Misprints with a sense correction (English follows the sense; T only where a note already discusses the word, then say «Migne prints …»): ἐπισκοποῦ (II.~25, «bishop»), Γριθεῖται (Τριθεῖται, II.~27), παράδαξος, κακῶν (κακόν, p0511.21), ματαγαγών, σὺν (σήν, p0534.25),
   «μῖσος τὸν πρὸς» (τὸ), μόγος (μόνος), εὐλογῇ (εὐλογεῖ), ἀπιστιδίας (ἀπιστίας), πολεονεξίας, κακίζεν, κατοκολουθῶν, καθίστασται, φίσσουσι, ἐκόπτων, ἐσφαλμένη, «τοῦ τοῖς αὐταῖς» (ταῖς), σσρκίῳ, ἀναφαίνωντα, ἄτρωπον.
8. **Printed as the OCR read them (P) — make the English follow the plate where the translator departed:** p0496.42 «ὀνειδισμόν τε καὶ φέρει ὕβριν» (I.28: no transposition; English may keep its natural order but the T note must not claim a different Greek order);
   p0526.36 ὑπάρχεται; p0526.20 ἀλλήλαις (III.28: «on one another» if it construes; else keep «on others» with T «Migne prints ἀλλήλαις; the Latin *reliquis*»); p0531.? αὐτὸν (III.60: as above); p0518.22 εὑρίσκεις (present, not εὑρήσεις);
   p0518.34 «εἰ μήτι δ᾿ ἂν» (printed); p0506.28 no ὁ; p0549.47 «διὰ τὰ κόσμου» (no τοῦ); p0547.31 ἕξῃς (a real form). Report each.
9. **I.35 p0497**: the bracket is «[Duo Regii tantum πάθος]» («two Royal MSS have only πάθος»): rewrite the T note. **III.~13 p0523.38** siglum «Fr.» (not «v.»); **p0518.38 «[Fr. Ὅρα τί ἔστι κακία]»** (siglum Fr.: the gloss stays out of the English, T quotes it).
10. **IV.3 p0537.37 ὅτι/ὅτε**: under the ink smear on our scan; keep «when» (ὅτε, witness + Latin) with the T note saying the last letter is not legible on our scan.
11. **Scholion 49's name (p0553.46)**: the first letter is under a solid ink blot on our scan; «…ηδόνιος» is clear. Keep the Latin form «Cedonius» WITHOUT `[?]`, T «the first letter is under an ink blot in our scan; the facing Latin reads *Cedonius*.» Scholion 34: «ἐκέρδησα[ν]» confirmed (R).

## C. Blotted columns
12. Ink smears along the right edge of the Greek on many odd pages (p0495, 0507, 0511, 0513, 0515, 0521, 0527, 0529, 0531, 0533 severe, 0537, 0539, 0541, 0543, 0547, 0549, 0551; p0553 over-inked): where a translator's T note discusses a word at a smeared line end, add «(under an ink smear in our scan)». No per-page notes in the English (the build lists the columns on the cruces page).

## D. The editor's notes and the numbered calls
13. Read EVERY lettered and asterisk note in `notes/result-1..6.jsonl`. Where one bears on a word the translators flagged or a T note discusses, make the English and the note agree with what the editor says (his Latin translated). Do NOT add a note per editorial note (placed at the build).
    The asterisk notes «* Marg. Fr. …» / «* Fr. …» quote Greek MARGINAL glosses of the Fr. edition («Σημείωσον πῶς χρὴ περιγενέσθαι παθῶν. Ἀνάγνωθι τὸ εἰκοστόν», «Φοβεῖ με ταῦτα, καὶ γράφειν ἀποτρέπει»): where a translator rendered one of these as text, take it out (they are apparatus) and say so.
14. **The parenthesised numerals (1)…(50) in the Greek text never have a foot note on their page.** Test the hypothesis that they key the fifty ANONYMOUS SCHOLIA (cc-015): read scholia 1, 2, 10, 25, 40, 50 and the chapters where (1), (2), (10), (25), (40), (50) stand (the `orphanCall` lines in the result files give page and anchor word).
    If each scholion glosses the chapter that carries its number, add ONE T note at the `ANONYMOUS SCHOLIA` heading: «The numbers (1)–(50) printed in the Greek text of the chapters key these scholia (e.g. (1) at I.x, (50) at IV.y).» Report the evidence either way.
15. Report every lettered/asterisk note you read and whether it changed anything.
