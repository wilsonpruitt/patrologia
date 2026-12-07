# ENGLISH FIXES — Maximus *Ambigua*, after the image check and the apparatus (coordinator 2026-12-07; three Opus fixers)

**Ranges (as the sweep): A = am-001 … am-016 · B = am-017 … am-032 · C = am-033 … am-047.** Edit ONLY the `am-NNN.en.md` files of YOUR range in
`~/patrologia/translate/maximus-ambigua/` (English + `## Notes`; never the `## OCR` tables). Targeted Edits; preserve every other word; renumber a file's notes in
order if you add or remove one (markers and definitions; every marker stays in its sentence). Python `str.replace` replaces ALL matches: pass count 1. Read `CARD.md`, `GLOSSARY.md` § XII and `SWEEP.md` first (the term rulings stand:
do not re-open them), then `RUN.md` from «Image check» on (every reader's line names the rulings for its pages). For each row read the Greek in the scaffold `am-NNN.md` (find the tag) and the verdict in `IMAGE-CHECK.tsv`
(columns: sheet slot chunk tag printed reading kind verdict comment; `plate=` in the comment is what Migne prints; `BIM`/`HARV`/`R2` = read on another copy of the same edition). **The plate verdicts are FINAL.**
The patched Greek: `verify/GREEK-PATCHES.tsv` (rows the build applies; `¶` = a restored line) over `~/patrologia/raw/kraken/maximus-ambigua/checked/p-NNNN.txt`. The apparatus: `notes/result-{1..20}.jsonl` (Migne's foot notes,
transcribed from the plate: `variae` = his VARIAE LECTIONES, `source` = Gregory/Dionysius locators, `numbered` = Scripture locators, `lettered` = notes on the Latin; `bim` = the other copy's form). **No images, no web, no agents, no other files.**
Final message, and ALSO appended to `FIXES-<A|B|C>.md` as you finish each file: each item, what you changed (old → new, Ambiguum and tag) or why nothing; any place where the
printed Greek does not construe; a short list for Wilson's reading.

**The facing Latin:** p564–584 (Letter to Thomas, Amb 1–5) = **Thomas Gale's version** («the Latin (Gale's version)»); p585 on = **Eriugena's** («the Latin (Eriugena)»). Fix any note that names the wrong one.
**Sigla are quoted as printed, never expanded** («cod. Gud.», «ed. Gal.», «apographum», «Caillau»). Never name the editor («Migne prints»). The «(104 b)» markers in the Greek are folios of the codex Gudianus: never carried; delete any mention as «Gale's page».

## A. Plate verdicts (read EVERY M, P and `?` row of your range in IMAGE-CHECK.tsv; work totals: M 96 · P 99 · ? 121)
1. **M rows** (Migne's misprint; the Greek stays as printed and goes on the cruces page; the English follows the sense): where a note already discusses the word, its T note begins
   «Migne prints …»; where the English silently follows the sense at a sense-bearing word (a negative, a name, a numeral, a verb that changes the meaning), ADD a T note
   «Migne prints X, a misprint for Y» (with the Latin if it settles it). A merely orthographic misprint gets no note. Sense-bearing ones logged: p0584.08 τρόπον (VL «τροπὴν ed. Gal.»: cite it),
   p0623.02/.46 νοῦ (νῦν), p0629.10, p0632.38 «ἤπερ τούτοις» (VL83), p0634.18 συνεκφανίζεσθαι (cautious), p0656.35 «τὸ δεινῶς, οἶμαι», p0682.49 (VL31 «Rescribe ἀπερικαλύπτως»),
   p0688.44 ἀποκειμένου, p0691.10, p0693.18 βάδιζε, p0694.44, p0699.22 «ὁ μόνον ὕψιστος», p0712.28 θείου, **p0716.30 ἀτιμιώτατα (the print flips the sense)**, p0729.46, **p0732.10 «ἀλλ᾿ καθ᾿» (ἀνθ᾿)**, **p0732.29 καθ᾿ ἡμᾶς (ὑμᾶς)**,
   p0734.57, p0736.10, p0743.46 προτεθήσεται (Mk 4:24), p0744.03, p0769.47 ἔγκῳ.
2. **P rows: the English follows the plate** (the translator's conjecture is withdrawn). Read every P row; make the English follow the printed word or say in a T note why it cannot. Logged ones that change the English:
   p0577.07 no [unconfused]; p0583.30; p0601.26 «ἄνω τε οὖσαν»; p0595.01; p0586.25 λόγου; p0591.23 ἀπόσῳ; **p0611.31 «πρὸς τὸ γνωστόν» (no privative)**; p0604.04 μέλος («member»); p0608.05 διηρμένην;
   p0626.26 «Ὁ θεῖος» (no ὡς); **p0634.31 Θεῷ**; **p0639.48 Εἴδει**; **p0659.01 no εἰ**; **p0662.32 no οὕτως**; p0661.28 δι᾿ αὐτῶν (VL21: T); p0676.44 no καί; **p0683.31 no gap**; p0690.32 no ἤ;
   **p0697.24 Ὅλος** (agree with προσθέμενος); **p0697.39 no «καὶ τὰ»**; p0708.10 «ἐπιτροπὴν ἢ ἀποτροπὴν» (T: the Latin suggests ἐπιστροφὴν/ἀποστροφήν); p0710.38 ἐπίσκηψον; p0718.47 ἄπρατον («unsold»);
   **p0750.18 ὡς ἐσμεν** («as we are»); p0747.03 ἀπαγγελιῶν; **p0762.36 ἐξουσίας** («authority», not «from substance»); p0763.11 «μετὰ τοῖς ἄκροις»; p0765.25 λαλεῖτε.
3. **Words the translator supplied that the plate does NOT print (no line lost) — the English follows the print; a T note says what the Latin or the sense would add:** **p0665.40** («a word seems wanting; Migne prints none»);
   **p0679.32–33** (the supplied «ἡ γῆ, τοῦτο ἐν τῷ κατὰ διάνοιαν κόσμῳ»: Migne's own omission, saut du même au même: give the Latin's clause in the T note); **p0721.44/45** (the clause «καὶ ἄλλον ὁμοίως σώματος» is the Latin's only);
   **p0758.08 no εὖ** («the sense, cf. l. 6 τοῦ εὖ εἶναι, seems to want εὖ»); **p0618.52** (nothing lost; a word may be wanting: say so); **p0640.07** (runs on: render the printed words, T on the hard construction); **p0658.55–56** (the «lost line» was a foot note: drop the «[…]»).
4. **Restored text (GREEK-PATCHES):** make the English carry each whole, once, and DELETE every T note that says it is lost or supplied from the Latin: **p0599 foot «Οὐκ οἶμαι …»** (printed: the reconstruction stands, the note now says it is printed);
   **p0672.51 «καὶ οὐδὲν» (a negative where the English has […])**; **p0673** ll. 2 («οὗ»), 6–7 («αὐτοὺς ἢ ἀκολουθία τοῦ λόγου λέγειν βιάζεται καὶ μηδαμοῦ εἶναι»: the verb is not ἡγεῖσθαι), 17 («ὂν εἰσάγει. Θεὸν γὰρ ἡμεῖς εἶναί φαμεν, καὶ μηδαμοῦ τυγχάνειν»), 24–25, 40–41;
   p0672 line ends (all confirmed: drop any «supplied from the Latin» note there); **p0742.17** («ἀρετῆς ἕξιν τε καὶ ποιότητα σταυροῦταί τε καὶ»: render the «…»); **p0742.21/.26 σταύρωσιν / σταυρούμενος (no «co-»)**; **p0742.50–51 «ἀφαιρετικὴν ἀοριστίαν»**; p0743.04 «ὅλος καὶ ὅλῳ»; «τοῦ Μονογενοῦς» (p0690); p0726.22 «οὐ φέροντας».
5. **Negatives settled:** **p0737.56 «Οὕτω γάρ» — NOT a negative: the English reads «For thus …»**; p0740.12 «οὐ χρῄζων» and p0742.27 «οὐκ ἐῶν» are negatives; p0652.44 ἄδηλον printed (the English and its T note stand).
6. **`?` rows**: unreadable on every copy. Where the English rests on the reading, it stands; where a T note asserts what Migne prints there, soften it to «our scans are unreadable here».
7. **Press variants** (two copies differ, both clean): p0619.35, p0660.29, p0667.07, p0667.29, p0690.16, p0699.03, p0699.13, p0715.14 (punctuation: follow the sense), p0752.04: no note unless the English depends on it.

## B. Structure
8. **Amb 26 (p689.29): RULED its own Ambiguum.** At Amb 26 the «provisional» T note becomes: «Migne prints no heading here, only a new lemma with its own source note; it is numbered as its own Ambiguum.» Delete the «provisional on Amb 26» clause everywhere else.
9. **Headings as printed:** p0616.34 «Θεωρία Τύρου …» over a section on Hazor (English as printed + T); p0659.44 «Ἐκ τοῦ μβ´ λόγου» (the number printed: «forty-second» + T); p0693.44 and p0771.26 quotation marks not printed (the English quotes the lemma anyway; no note needed); p765.49 Amb 70 lemma complete (the Latin is longer: T).
10. **Open coordinator rulings from the sweep:** «thou» for every quoted singular address of Gregory; seam duplicates 021/022 and 025/026; am-024 p0670.48 restore «in conception and in act»; split words at 042/043 and 045/046 rendered once; every translator supplement in [ ] carries a T note.

## C. The editor's notes — `notes/result-*.jsonl`
11. Read EVERY `variae`, `lettered`, `asterisk` and `bracket-inline` note of your pages. Where one bears on a word the English renders or a T note discusses, make the English and the note agree with it (its Latin translated). Do NOT add a note per editorial note (they are placed at the build), EXCEPT where Migne corrects or conjectures at a word the English depends on: then the T note quotes him («Migne's note reads "Fortasse φυσικῶς"»). Known: VL27 p673 (φανταστόν, «Quod magis placet»), VL «Fortasse φυσικῶς» p665, «Fortasse του» p669, VL19 p658 «An διεδείχθησαν?», VL33 p693 «quae supplevi et emendavi», VL49 p746 «Correxi ὁ Παλαιᾶς Γραφῆς λόγος», VL58 p770 «Rescripsi ἀνουσιώτερον», VL50 p761, VL13 p653 and VL47 p714 (Migne suspects a fault or a lost word: T note at the sentence), p626 «[οὐσίας]» = VL79 «supplevi de meo» (T: Migne's own supplement), p589 «[leg. θεῖον]» (Migne's emendation; the English may follow it, T).
12. **Scripture locators: where our copy and BIM differ, or the printed locator does not fit the verse** (p600, p602, p603, p619, p626 Heb 7:3, p630 Job 38:11, p632, p633, p658, p660, p674, p715 Bar 3:38, p741, p743, p746, p769 Luke 16:26, p770 Jas 4:14), the S note gives the reference that fits the passage quoted (check the verse); say nothing about the misprint unless an existing note cites the wrong one.

## D. Leave for Wilson (change nothing; list in your report)
13. Any place where the sense is open between the Son and Scripture; any negative that rests on the Latin alone; any M whose «misprint» might be a rare word (p0634.18 συνεκφανίζεσθαι).
