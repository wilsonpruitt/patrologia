# Divine Names: blind read B (dn-012 to dn-022)

Reader B, blind. This covers the end of DN ch. 4 and chs. 5–13, every sentence Greek against English.

**Sources:**
- Greek: `raw/kraken/dionysius-dn/checked/p-0NNN.txt`, with `verify/GREEK-PATCHES.tsv` and the image-check rows of `verify/RESTORED-LINES.tsv` applied, read line by line against the scaffolds `dn-0NN.md`.
- English: `dn-0NN.en.md`, with its notes and OCR tables.
- Variants: `notes/result-1.jsonl`.
- Rules: `dionysius/CARD.md`, `dionysius/GLOSSARY.md` (§§ 1–21), and `translation-style.md` (Pattern 7a, Pattern 17 and the negation rule).
- Scripture: Swete, `~/wpb/data/swete-corrected/`, with Swete's numbering. The NT, Deuteronomy, Proverbs, Wisdom and 3 Kingdoms are not on disk; those references are marked "unverified on disk".

**Not read:** `PLATE-FIXES.md`, `HARMONISE.md`, `IMAGE-CHECK*.md/tsv`, `reports/`, `MATERIAL.md`, or any published English Dionysius (Parker, Rolt, Luibheid–Rorem), in print or from memory. The image-check verdicts were seen only where the scaffold's OCR table quotes them.

**Classes (the brief's):**
- **err:** a wrong construal or referent; a dropped or added clause; a wrong tense, mood or voice that changes the sense; or a breach of a binding rule (§ 9) in what is translated.
- **neg:** a fault at a negation or α-privative site, whether dropped, added, flipped or moved in scope.
- **gloss:** a ruled word not kept, by Greek lemma.
- **note:** a T, S or P note that is wrong about the Greek, the plate, a variant or Scripture, or that breaks CARD («» and Cordier).
- **weak:** English that is misleading, obscure or inconsistent.

## Summary

| chunk | Greek span | neg. particles | α-privatives | err | neg | gloss | note | weak |
|---|---|---|---|---|---|---|---|---|
| dn-012 | p-0366:1 – p-0368:29 (end DN 4) | 43 | 38 | 0 | 0 | 0 | 1 | 1 |
| dn-013 | p-0408:3 – p-0410:47 (DN 5.1–5) | 17 | 8 | 0 | 1 | 0 | 0 | 2 |
| dn-014 | p-0411:1 – p-0413:31 (DN 5.6–10) | 18 | 10 | 0 | 0 | 0 | 1 | 1 |
| dn-015 | p-0428:1 – p-0429:26 (DN 6) | 7 | 16 | 0 | 0 | 0 | 1 | 1 |
| dn-016 | p-0433:6 – p-0437:10 (DN 7) | 36 | 36 | 1 | 0 | 1 | 1 | 2 |
| dn-017 | p-0445:16 – p-0449:36 (DN 8) | 36 | 62 | 1 | 0 | 1 | 0 | 1 |
| dn-018 | p-0455:9 – p-0459:13 (DN 9) | 29 | 68 | 1 | 0 | 1 | 1 | 3 |
| dn-019 | p-0468:34 – p-0470:14 (DN 10) | 3 | 13 | 1 | 1 | 0 | 2 | 0 |
| dn-020 | p-0474:35 – p-0478:25 (DN 11) | 31 | 44 | 1 | 0 | 0 | 1 | 2 |
| dn-021 | p-0485:2 – p-0486:23 (DN 12) | 2 | 8 | 0 | 0 | 0 | 1 | 1 |
| dn-022 | p-0489:11 – p-0492:12 (DN 13) | 35 | 19 | 1 | 0 | 0 | 1 | 4 |
| **total** | | **257** | **322** | **6** | **2** | **3** | **10** | **18** |

## Negations

**Count.** There are 579 negation sites: 257 particles and 322 α-privatives. The inventory is listed site by site below, chunk by chunk.

**Counting convention:**
- Not counted: οὐκοῦν; Μήποτε meaning "perhaps"; the relative οὗ; μή after a verb of fearing ("lest"); and ἄνευ.
- Excluded as lexicalised: ἀσθεν-, ἀργός, ἄκων, ἀΐδιος, ἀπόρρητος and ἀῤῥωστέω.
- A double negative that makes one English negation (οὐχ ἂν οὐδέ, οὐ μή) is counted per token and carried as one.
- A candidate list was made by script. Every site was then read by hand. The script missed forms the OCR fused or garbled, such as Οὐδεμέα, οὐκο, ".Μηδέ" and hyphen-split μηδε-μίαν, and those were added.

**Result.** Every site is carried with its polarity. No negation is dropped or added in English, and none is flipped. Two sites carry their polarity but have the negation's scope moved (class neg):
- **dn-013 p0408.33.** Οὐκ ἄλλο … εἶναι … φησι is rendered "it does not say that …" instead of "it says that … is not". The οὐκ is moved off the infinitive onto the verb of saying.
- **dn-019 p0469.33–36.** οὐ … πανταχοῦ φησιν αἰώνια … καὶ τὰ ἄφθαρτα δέ. The English lets "does not … call" run on over the incorruptible, which the Greek affirms.

Two sites carry the negation but blur its sense: dn-021 p0486.11 (τῶν οὐκ ὄντων) and dn-022 p0491.24–30 (the οὐ μόνον … οὐδέ … ἀλλὰ καί climax). Both are filed as weak.

**Pattern 17.** It holds throughout:
- The addresses to Timothy take thou, thee and thy. Examples: dn-020 "thou didst … ask", "saidst", "thou sayest"; dn-022 "thy love of mankind", "thou seest".
- Generic singulars take "thou": dn-022 "if thou take away", "thou wouldst not find".
- The plural ὑμῖν (dn-022 p0492.04) takes "you".
- No pronoun is added without a Greek word.

### Inventory by chunk

#### dn-012 (p-0366:1 – p-0368:29; end of DN 4)
NEG particles 43 (Οὐκοῦν p0366.35 excluded: inferential): 66.04 οὐ, οὐδέ; .05 οὐδέ; .13 οὐδέ; .14 μή, μή; .18 οὐ (μήν); .21 Οὔτε; .26 οὐδείς; .27 οὔτε; .29 οὐχ; .31 οὐκ; .33 οὐκ, μή; .44 μηδαμῶς, μηδαμῇ; .45 μηδέν; 67.01 οὔτε, οὔτε; .05 Οὐ; .09 Οὐκ; .10 οὔτε, οὔτε, οὐδέν; .11 οὐδέ; .12 μηδέν; .14 οὐδέν; .15 οὐδέν; .20 οὐκ; .22 οὐκ; .29 Οὐκ, οὐδέ; .30 Οὐδαμοῦ; .31 οὐ; .37 οὐκ; .38 μή; .39 οὐκ; 68.01 μή; .09 Οὐ; .11 οὐκ; .13 οὐκ; .23 οὐκ; .26 οὐκ. All carried. p0367.09–10 Οὐκ ἔστι … οὔτε … οὔτε is negative concord, carried once as "is neither … nor" (correct).
PRIV 38: 66.03 ἀναίτιον, ἀόριστον; .05 ἀτεχνίας; .14 ἀμετάβλητον; .19 ἀδυναμία; .20 ἀνομοίων, ἀσύμμετρος; .21 ἀκίνητα; .22 ἄπειρα, ἀόριστα; .23 ἀπείροις; .39–44 ἀσυμμετρία, ἄσκοπον, ἀκαλλές, ἄζωον, ἄνουν, ἄλογον, ἀτελές, ἀνίδρυτον, ἀναίτιον, ἀόριστον, ἄγονον, ἀδρανές, ἄτακτον, ἀνόμοιον, ἄπειρον, ἀνούσιον; .46 ἄμοιρον; 67.11 ἀπρονόητον; .12 ἀμιγές; .13 ἀμέτοχον; .16 ἀπρονόητον; .42 ἄληστον; 68.03 ἀβούλητον; .07 ἀδυναμία; .08 ἀλήστου; .19 ἀδικίαν; .24 ἀναίτιον. All carried, each as its own word.
Scripture: Ps 35:4 (n5) and Ps 74:6 (n8) match Swete verbatim. Jas 1:5 (n6): NT, unverified on disk.
Variants checked: c5.31 (n9), c5.43* (n10), c5.47 (n7) quoted correctly.
#### dn-013 (p-0408:3 – p-0410:47; DN 5.1–5.5)
NEG particles 17 (p0410.16 οὗ relative, not counted): 08.08 οὐ; .15 οὐκ; .16 οὐκ; .23 οὐ; .33 Οὐκ (scope: see neg finding); .35 οὐδέ; 09.39 οὐ; .43–44 οὔτε ×6; .45 οὐ; 10.05 οὐδενός; .16 οὐδέν, μή. All present, none added; one has its scope moved (p0408.33).
PRIV 8: 08.09 ἄῤῥητον; .10 ἄγνωστον, ἀνέκφαντον; 09.12 ἀνούσια, ἄζωα; .24 ἀπειροδώρου; .39 ἀπεριορίστως; 10.43 ἀσχέτως. All carried.
Scripture: Ex 3:14 (n7), Ps 54:20 (n11) match Swete; n5's claim about ἐν ἀποκρύφοις in Swete's Psalter is confirmed (9:29, 16:12, 63:5), and Ps 17:12 is as quoted. 1 Tim 1:17, Rev 1:4, 8 and Col 1:17 are NT, unverified on disk.
Variants: c5.51 (n4), c5.55 (n6), c5.58 (n19), c5.64 (n12) all quoted correctly with their sigla.
#### dn-014 (p-0411:1 – p-0413:31; DN 5.6–5.10)
NEG particles 18 (p0413.16 οὗ relative, not counted): 11.16 οὐδέν; .48 οὐδέποτε; 12.02–04 οὐκ ×3; .14 οὐ; .15 οὐκ, οὐδέ, οὐκ; .20 οὐδέν; .47 οὐ; 13.01 οὐ (Hos.); .23 οὔτε ×3; .24 οὔτε; .25 οὐδέ, οὔτε. All carried (scope of 12.14 weak, above).
PRIV 10: 11.14 ἀσύγχυτον; .16 ἄτοπον; .22 ἀθανασία; 12.21 ἄμορφος, ἀκαλλής; .22 ἀσχέτως; .24 ἀχράντως; 13.12 ἀπειρίαν; .17 ἀπειρία, ἀπειρίας. All carried. (ἀμυδρός 11.16 is not a privative.)
Scripture: Hos 13:4 (n9) matches Swete verbatim from οὐ; σοι singular rendered "thee" (Pattern 17). 2 Cor 4:18, Rev 1:4, 8, Rom 8:29–30 and Eph 1:5, 11 are NT, unverified on disk.
Variants: c5.81 (n12), c5.84 (n13; followed, with a T note and an OCR `print` row, per § 9) correct. n10's cross-reference to DN 7 ὑπερήπλωται confirmed at p0434.32.
#### dn-015 (p-0428:1 – p-0429:25 + restored line 26; DN 6)
NEG particles 7: 28.12 οὐκ, μή; .33 οὐδέ; 29.01 οὐ; .03 οὐδεμία; .08 μή; .11 οὐδέν. All carried.
PRIV 16: 28.08 ἀθανάτων; .09 ἀθανασία, ἀνώλεθρον; .11 ἀθάνατοι; .12 ἀθάνατοι; .13 ἀθάνατοι; .21 ἀνώλεθρον; .30 ἄϋλον, ἀναλλοίωτον; .31 ἀθανασίαν, ἀῤῥεπῆ, ἀπαρέγκλιτον; .40 ἀθανασίαν; 29.10 ἀφανοῦς; .22 ἀνενδεής; .25 ἄφθεγκτον. All carried. The paradox ἀθάνατοι … καὶ οὐκ ἀθάνατοι (28.11–12) is kept.
Scripture: Ps 103:29 (n3) matches Swete (ἀντανελεῖς … ἐκλείψουσιν), correctly marked "cf.".
Variants: c5.87 (n10), c5.98 (n6), c5.100 (n9; ξωοῖ followed as ζωοῖ with T note and `print` row, § 9) correct. n8 is right that no variant stands on ἀνυμνή-|σαι; the restored line 26 is translated.
#### dn-016 (p-0433:6 – p-0437:10; DN 7)
NEG particles 36 (p0434.35 οὗ relative and p0435.43 Μήποτε "perhaps" not counted): 33.12 Οὐ; .13 οὐκ; .18 οὐ; .39 οὐ; 34.02 μή; .15 οὐκ; .17 οὐδέ; .32 οὐκ; .35 μή, μήτε; .43 οὐκ; .45 οὐδέν; 35.02 οὐ; .14 Οὐ; .17 οὐ; .21 οὐκ; .29 οὐκ; .31 Οὐκ; .36 οὐ; .38 οὐ; .42 οὐδέ ×3; .44 οὐκ; 36.07 οὔτε; .08 οὔτε, οὔτε, οὐκ; .09 οὐδέ; .10 οὐδενί, οὐδέν; .11 οὐδενός, οὐδενί; .27 οὐ; .43 οὐδέν; .49 οὐχ. All carried, none added.
PRIV 36: 33.23 ἀόρατον; .24 ἄῤῥητον, ἀνώνυμον; .26 ἀκατάληπτον, ἀνεξιχνίαστον; .29 ἄτοπον, ἄῤῥητον; 34.03 ἄλογον; .04 ἄνουν; .19 ἀΰλως; .21 ἀμιγεῖ, ἀχράντῳ; .22 ἀμερείᾳ; .23 ἀϋλίᾳ; 35.01 ἄνουν, ἀναίσθητον; .03 ἄλογον; .04 ἀτέλειαν; .05 ἀναφῆ, ἀόρατον; .06 ἀπροσίτῳ; .23 ἀΰλως, ἀμερίστως; .35 ἀγνοήσει; .44 ἄγνωστον; 36.05 ἀγνωσίας; .15 ἀγνωσίας; .18 ἀνεξερευνήτῳ; .22 ἀλύτου (gloss row); .35 ἀπλανῆ; .38 ἀμεταπείστῳ; .41 ἄγνοια, ἀγνοοῦντι; .44 ἀκινήτου; .45 ἀμεταβόλου; .50 ἀστάτου. All carried with their polarity. (ἀπόῤῥητος 33.34 is not a privative.)
Scripture: Ps 146:5 (n3), Sus 42 Theodotion (n15; Swete 1.42), 2 Kgdms 14:20 (n17), Ps 43:23 (n25) all match Swete. Wis 7:21, 7:24, 8:1 (n20, n22) are correctly marked "not checked against Swete". 1 Cor 1:25, Col 2:3, 1 Tim 6:16, Rom 11:33, Heb 4:12–13, 1 Cor 15:28, 15:31, Col 1:23, 2 Cor 5:13 and Acts 26:24–25 are NT, unverified on disk. That includes n5's claim that Dionysius omits ἐστί and n8's claim that he adds τῆς.
Variants: c6.9 (n28), c6.12 (n29), c6.23 (n30), c6.33 (n31) quoted correctly. n16 is right that no variant stands at p0435.27.
#### dn-017 (p-0445:16 – p-0449:36; DN 8)
NEG particles 36 (p0447.17 μή after ὀῤῥωδῶ is "lest", not counted; p0447.10–11 μηδεμίαν counted): 45.25 οὐκ; .37 οὐ; .41 μή; 46.10 μή; .11 οὐδέ; .12 μή, οὐδέ; .14 οὐδέν; .43 οὐδενός; 47.08 οὐδέν; .10 μηδεμίαν; .11 οὔτε ×3; .14 μή; .16 μή; .26 οὐ, μή, οὐκ; .27 μή, οὐ; .28 μή, οὐκ; .29 οὐκ; .35 οὔτε; .39 οὐδέν; 48.21 Οὐκ; .25 οὐκ; .27 οὐκ; .30 οὐχί; .36 μή; .37 μηδέ; 49.11 οὐκ; .17 οὐκ, μή; .33 μή. All carried, including the seven in the Elymas reply (p0447.26–29).
PRIV 62: 45.17 ἀνισότητος; .26 ἀγνοεῖν; .35 ἄκλιτον, ἀπεριόριστον; .37 ἀπειροδύναμος; .39 ἀπειράκις, ἀπείρους; .41 ἀπείρους; 46.01 ἄπειρον; .03 ἀφθέγκτῳ, ἀγνώστῳ, ἀνεπινοήτῳ; .11 ἀνήκοον; .13 ἀπειροδύναμος; .21 ἀμεταπτώτως; .22 ἀθανάτους; .23 ἀῤῥεπές, ἀνελάττωτον; .24 ἀπειραγάθου; .28 ἀνεκλείπτου; .33 ἀσύγχυτα, ἀσύμφυρτα; .35 ἀθανάτους; .36 ἀλωβήτους; .37 ἀναλλοιώτους; .41 ἀσβέστους; .42 ἀνεκλείπτους; .44 ἀδιαφθόρους; .45 ἀσύγχυτον; 47.02 ἀδιαίρετον; .05 ἀδιάλυτον; .17 ἀνοίας; .20 ἀνεφίκτου; .29 ἀπειρονίκας; .43 ἀφθόνῳ; 48.04 ἀμιγῆ, ἀσύμφυρτα; .09 ἀδικίαν; .10 ἀθανασίαν, ἀτελέσι; .14 ἀμετάβολα; .22 ἀβοηθήτους; .26 ἀδικοῦντες; .27 ἀζηλώτοις, ἀνεράστοις; .38 ἀβοηθήτους; .39 ἀμειλίκτῳ; 49.04 ἀμετάβλητα; .05 ἀστασίαστα, ἀῤῥεπῆ; .06 ἄμαχα, ἀπολέμητα; .08 ἀνισότητα; .09–10 ἀμεταπτώτους, ἀμεταχωρήτους; .19 ἄτακτον; .21 ἀδρανείας; .22 ἀτονίαν; .25 ἀταξίαν; .26 ἀκοσμίαν; .29 ἀνισότης; .31 ἀνισότητα. All carried. ἀπειρονίκας correctly "untried in victory" (§ 20), not "infinite".
Scripture: Ps 65:7 (n13) matches Swete. 2 Tim 2:13 and 1 Tim 6:15 are NT, unverified on disk.
Variants: c6.40 (n6), c6.42 (n18), c6.52 (n20), c6.58 (n21), c6.59 (n22) quoted correctly.
#### dn-018 (p-0455:9 – p-0459:13; DN 9)
NEG particles 29: 55.24 οὐκ; .38 οὐκ; 56.04 οὐδαμῇ; .11 οὐ; .22 οὐχ, μήπω; .23 μή, οὐδ᾿; .24 μηδαμῇ, μηδαμῶς; 57.19 μή (ὅπως μή); .23 μή; .30 οὐκ; .32 οὐδενί; .38 οὐδέ; .39 μηδέ; .44 οὐκ, Οὐ; 58.06 μηδέ; .07 οὐκ; .26 οὐ; .28–31 οὐ ×7 (one before the five-member κατὰ list, then one each for the six named motions); 59.03 οὐ. All carried. The seven at p0458.28–31 are seven "not"s in English. n19's variant c6.86, which would drop one, is correctly not followed.
PRIV 68: 55.11 ἀνομοίου; .15 ἀνόμοιον; .23 ἀνόμοιος; .25 ἀκίνητος; .33 ἀπειρίαν; .36 ἀπειρόδωρον; .37 ἀμείωτοι; .40 ἄπειρον, ἄποσον, ἀνάριθμον; .42 ἀπεριλήπτου; 56.03 ἀκωλύτως; .05 ἀμέθεκτον; .07 ἀνεμποδίστως; .11 ἀφανής; .12 ἄποσον, ἀπήλικον, ἀκρατές; .13 ἄπειρον, ἀόριστον; .14 ἀπερίληπτον; .15 ἄτρεπτον; .18 ἀχράντως; .20 ἀμετάβλητον, ἀμετάπτωτον, ἀῤῥεπές, ἀναλλοίωτον; .21 ἀμιγές, ἄϋλον, ἀπροσδεές, ἀναυξές; .22 ἀμείωτον, ἀγένητον; .23 ἀτελείωτον; .24 παναγένητον; .25 ἀγένητον; .36 ἀνεκφοιτήτως; .37 ἄπαυστον, ἀκλίτῳ; 57.03 ἀμερεῖ; .05 ἀμερείᾳ; .07 ἀλογίας; .14 ἀναφεῖ, ἀσχηματίστῳ; .18 ἀπερίληπτον, ἀγνωσίαν; .20 ἀσωμάτους; .24 ὑπερατρέπτου; .29 ἀμερίστως; .30 ἀτιμαστέον (with οὐκ: "not to be dishonoured", polarity right); 58.04 ἀνόμοιον; .05 ἀσύντακτον; .08 ἀνόμοια; .09 ἀμιμήτου; .11 ἀπείροις, ἀσυγκρίτοις; .15 ἀκινήτῳ; .18 ἀμετάστατον; .19 ἀμετακίνητον; .20 ἀκίνητον; .23 ἀσάλευτα; .26 ἀκίνητον; .34 ἀσχέτῳ; .36 ἀκινήτου; .38 ἀκλινές, ἀπαρέγκλιτον; 59.03 ἀμερῆ, ἀπαρέγκλιτον. All carried.
Scripture: Ps 101:28 (n3), Ps 28:10 (n4), Gen 1:26 (n11), Ps 85:8 (n12) match Swete. 3 Kgdms 19:12 (n2) is correctly "not checked". Heb 4:12–13 (n5), 1 Cor 9:22, 15:28, Eph 3:18 and Col 1:17 are NT, unverified on disk; that includes n5's claims about Dionysius's neuter participles and added τε.
Variants: c6.62 (n1), c6.64 (n17), c6.68 (n5), c6.73 (n18; see note row), c6.75 (n16), c6.86 (n19) quoted correctly.
#### dn-019 (p-0468:34 – p-0470:14; DN 10)
NEG particles 3: 69.04 οὐκ; .33 οὐ (scope wrong, neg row); 70.02 οὐχ ("not idly", CARD). None dropped or added.
PRIV 13: 68.43 ἀῤῥαγές; 69.08 ἀμιγῶς; .11 ἀλύτου; .18 ἀμετάβλητον, ἀκίνητον; .23 ἀγήρω; .34 ἀγένητα; .35 ἄφθαστα (emended to ἄφθαρτα, err row), ἀθάνατα; .36 ἀναλλοίωτα; .41 ἀναλλοίωτον; .46 ἀφθάρτου; 70.04 ἀπαρατρέπτως. All carried with their polarity.
Scripture: Dan 7:9 both versions (n1, n3: ὡσεὶ ἔριον in both), Dan 2:21 both versions (n9), Ps 23:7, 9 (n8), Ps 54:20 (n10), Ps 144:13 (n11; σου → αὐτοῦ correctly noted) all match Swete.
Variants: c6.91 (n2), c6.94 (n12) quoted correctly. The § 18 T note on the αἰών family is present (n6).
#### dn-020 (p-0474:35 – p-0478:25; DN 11)
NEG particles 31: 75.10 οὐκ; .19 οὔτε; .23 οὔτε ×2; .24 οὔτε ×2 (the four at .23–24: "neither lawful nor attainable … either to say or to conceive", carried); .35 οὐκ; .36 οὐδέ; 76.12 οὐκ; .19 οὐκ (ἄν ποτε "never"); .22 οὐδέ (ἕν, "none"); .23 οὐχ ἂν οὐδέ ("neither shall we", two tokens, one English negation, correct); .34 μή; .43 μή; .44 οὐδέν; 77.01 οὔτε; .02 οὔτε; .11 οὐ μή (two tokens, "shall not"); .12 οὔτε ×3; .28 οὐκ; .37 οὐκ; .38 Οὐ; .41 οὐδέ; .43 οὔτε; .47 οὔτε; .48 οὐχ ("as they are not"); .48 οὔτε. All carried.
PRIV 44: 75.07 ἀμερῶς; .11 ἄπειρον, ἀόριστον, ἄτακτα; .12 ἀνίδρυτα; .16 ἀφθεγξίαν; .17 ἀκινησίαν; .25 ἄφθεγκτον, ἄγνωστον; .33 ἀσύγχυτον, ἀδιαιρέτως; .34 ἀδιαστάτως, ἀκραιφνῆ; .40 ἀσυγχύτῳ; .41 ἀμιγῆ; .44 ἄγνωστον; .48 ἀΰλου, ἀμεροῦς; .49 ἀδιάλυτος; .52 ἀσυγχύτως; 76.01 ἀδιαιρέτως; .03 ἀμιγῆ; .10 ἀδιαιρέτως; .27 ἀκίνητα, ἅπτωτα; .28 ἀμιγοῦς; .30 ἀστασίαστα, ἀσύμφυρτα; .32 ἀκλίτῳ, ἀκινησίαν; .37 ἀδιάπτωτα; .39 ἀκίνητον, ἄπτωτον; .45 ἄστατον; 77.01 ἄπειρον, ἀνίδρυτον, ἀόριστον; .04 ἀκαταστασίαις; .07 ἀνεπιστημόνως; .09 ἀτευξίᾳ; .15 ἄῤῥητον; 78.03 ἀμεθέκτου; .21 ἀμεθέκτου; .22 ἀφθόνῳ. All carried.
Scripture: Isa 2:4 (n7) matches Swete (οὐ μὴ μάθωσιν ἔτι πολεμεῖν). NT notes (n8, n9, n12) are unverified on disk; Deut 32:17 (n14) is correctly "not checked".
Variants: c7.5 (n21), c7.13 (n22, without sigla, correct), c7.14 (n23, followed under § 9 (b); defensible because no plural antecedent exists), c7.18 (n24) quoted correctly. c7.28 followed silently (err row).
#### dn-021 (p-0485:2 – p-0486:23; DN 12)
NEG particles 2: 85.19 οὐχ ("not only"); 86.11 οὐκ (ὄντων: carried, sense blurred, see weak row). Both carried.
PRIV 8: 85.08 ἀπειρώνυμον; .17 ἄχραντος; .21 ἀμετάπτωτος; .33 ἀμιγής; .35 ἀναρμοστίαν, ἀνισότητα, ἀσυμμετρίαν; 86.16 ἀμέθεκτος. All carried ("infinite names", "unstained", "unfalling", "unmixed", "disharmony", "inequality", "want of due measure", "unpartakable").
Scripture: Ex 15:18 (n4), Ps 135:2–3, 49:1, 83:8 (n5) match Swete. Dan 9:24 (n2): ἅγιον ἁγίων is in both versions, as stated; but the gloss "of the anointing" is Theodotion's only (χρίσαι). The OG has εὐφρᾶναι ἅγιον ἁγίων. This is a small imprecision, not filed as a finding. 1 Tim 6:15 and Rev are NT, unverified on disk; Deut 10:17 is correctly "not checked".
Variants: c7.32 (n8) is quoted correctly.
#### dn-022 (p-0489:11 – p-0492:12; DN 13)
NEG particles 35 (the script found 31; 4 were added by hand where the OCR fused or garbled the word: 91.04 Οὐδεμία, 91.42 οὐχ, 91.45 Μηδέ, 92.02 οὐδένα): 89.18 οὐ; .22 μηδενός; .34 οὐδέν; .39 οὐκ; .41 οὐδέ; 90.06 οὐδέν, μή; .09 οὐκ; .17 οὔτε ×3; .18 οὐδέν; .29 οὐκ (ἄν); .30 μή; .47 οὐκ, οὐδέ ×2 ("is neither monad nor triad"); 91.04 Οὐδεμία, οὐδέ; .05 οὔτε, οὐδέ; .09 οὐδέ ×2; .10 οὐδέ; .24 οὐ (μόνον); .26 οὐδέ; .28 οὔτε (μήν); .29 οὐδέ; .37 οὐκ; .41 μή; .42 οὐχ; .45 Μηδέ; 92.02 οὐδένα; .06 οὐδέν; .07 μή (εἰ μὴ ἄρα "unless"). All carried. ἄνευ ×2 at 90.09–10 is carried as "without" and is not counted.
PRIV 19: 89.21 ἀπειρίαν; .24 ἀνεκλείπτοις; .25 ἀτελευτήτοις; .26 ἀναυξές; .27 ἀμείωτον; .28 ἄπαυστον; .29 ἀνελάττωτον; .33 ἀνεκφοιτήτως; .34 ἀμέτοχον; 90.01 ἀμέτοχον; .24 ἀμέρειαν; .37 ἀοριστίας, ἀπειρίας; 91.10 ἀβάτοις; .12 ἀῤῥήτου; .38 ἀτελῶς; .40 ἀκουσίως, ἀγνοοῦντα; 92.03 ἀνοθεύτους. All carried. ἀῤῥωστεῖν (91.42) is excluded as lexicalised, like ἀσθεν-.
Scripture: 1 Cor 8:6 (n6), 1 Cor 12:11 (n7), Phil 2:9 and Eph 1:21 (n11) are all NT, unverified on disk.
Variants: c7.38 (n2), c7.45 (n5), c7.53 (n15) are quoted correctly. n5's πρός → πρό is accepted under § 9 (c): πρὸς παντὸς ἑνός gives no sense in the antithesis with ἓν τῶν πολλῶν, and πρό is printed in the same phrase at p0490.35.

## Findings

The chunk inventories above include the Scripture and variant checks. Findings are numbered in chunk order.

| # | class | chunk | tag | Greek | English now | should say | why |
|---|---|---|---|---|---|---|---|
| 1 | note | dn-012 | p0368.16 (n7) | Περὶ δικαίου καὶ θείου δικαιωτηρίου | "Not yet in GLOSSARY § 6" | delete the clause | § 19 added the title to § 6; the note is stale |
| 2 | weak | dn-012 | p0367.39 | τῆς ὄντως ἐφέσεως ἁμαρτία | "sin of the longing that really is" | "sin of real longing" (or "a missing of real longing") | ὄντως is the adverb "really" (§ 12) qualifying ἔφεσις as genuine; "that really is" reads as a claim about existence in a passage about non-being |
| 3 | neg | dn-013 | p0408.33 | Οὐκ ἄλλο δὲ εἶναι τἀγαθόν φησι, καὶ ἄλλο τὸ ὂν … οὐδὲ πολλὰ τὰ αἴτια … ἀλλ᾿ ἑνὸς Θεοῦ | "And it does not say that the Good is one thing, and Being another … nor that the causes are many … but that the whole good processions … are of one God" | "And it says that the Good is not one thing, and Being another, and Life or Wisdom another, nor that the causes are many … but that …" | The οὐκ stands on ἄλλο … εἶναι (inside the reported statement), not on φησι. Moved onto the verb it turns a denial into silence: the account does not merely refrain from saying the names are distinct, it says they are not. The polarity holds, but its scope is moved, and the ἀλλά-clause ("but that … of one God") needs an affirmed "says" to hang on |
| 4 | weak | dn-013 | p0409.05–06 | Ἀνθ᾿ ὅτου, τοῦ ὄντος τὴν ζωὴν καὶ τῆς ζωῆς τὴν σοφίαν ὑπερεκτεινομένην | "Why, with life stretched out over by being, and wisdom by life" | "Why, since being stretches out over life, and life over wisdom, do …" (same construal as T6, put in the active) | § 21 addenda left this harmoniser rendering for the blind readers to test. As it stands it does not read: "stretched out over by" is obscure to the point of misreading. T6's own construal (the genitive does the stretching) is kept; putting it in the active changes no sense |
| 5 | weak | dn-013 | p0409.31 | ὑποστάτις αἰτία | "a cause, giver of subsistence" | "the cause that gives subsistence" / "the subsistence-giving cause" | ὑποστάτις agrees with αἰτία as one attributive phrase. The comma turns it into two predicates, and "a cause" adds an article the Greek lacks. T8 itself calls ὑποστάτις a feminine of agency |
| 6 | weak | dn-014 | p0412.14 | Καὶ γὰρ οὐ τόδε μὲν ἔστι, τόδε δὲ οὐκ ἔστιν | "For he is not this but not that" | "For it is not that he is this, but is not that" (to match the next clause, "nor is he in one way, but in another is not") | The οὐ governs the whole μέν/δέ pair. The English can be parsed "he is not this, but [is] not that", which is "he is neither". That contradicts the very next clause, ἀλλὰ πάντα ἐστίν. Both negations are present, but the first one's scope can be misread |
| 7 | note | dn-014 | notes 10–13 | — | markers in text order [^12], [^10], [^13], [^11] | renumber in text order | the notes are numbered out of reading order (a by-product of the harmoniser's inserts); a cosmetic fault in the apparatus |
| 8 | weak | dn-015 | p0428.10 | ἐξ αὐτῆς καὶ δι᾿ αὐτὴν καὶ ἔστι καὶ ὑφέστηκε | "both is and subsists from it and through it" | "from it and on account of it" | διά takes the accusative here: "because of it", not the instrumental διά + genitive ("through"). The DN family keeps διά + gen. as "through" (5.10 δι᾿ αὐτοῦ, καὶ ἀπ᾿ αὐτοῦ). Here the case makes the Life the end of the angels' life, not its channel |
| 9 | note | dn-015 | n2 | — | «there is no being of which Being-itself is not essence and aeon» | plain quotation marks, or none | « » is the Scripture mark (CARD); here it encloses our own English of ch. 5 |
| 10 | err | dn-016 | p0435.27 (n16) | κατὰ τὴν αὐτὴν ἑνικὴν αἰτίαν οἴσεται πάντα ὡς ἐξ ἑαυτοῦ ὄντα | "he will know all things" (εἴσεται, emended) | translate the print: "he will bear all things as being from himself and pre-subsisting in himself"; T note: εἴσεται "will know" is likely meant (γνώσεται before, γνῶσιν after) | GLOSSARY § 9 and CARD: where the printed reading construes, it is translated and the alternative goes in a T note. οἴσεται does construe: φέρω τὰ πάντα is God's own scriptural verb for upholding all things (Heb. 1:3, φέρων τὰ πάντα), and "bear all things as being from himself" makes sense. Migne gives no variant here, so § 9 (b) does not apply. § 16 (ii) covers a word that does not construe. The emendation rests on sense and on Cordier's Latin (see the note row below). If the coordinator rules that οἴσεται does not construe, n16 must still say that the print yields "will bear", and why that is rejected |
| 11 | note | dn-016 | n16 | — | quotes Cordier «secundum eamdem unicam causam sciet omnia» | confirm it was read at the plate, and say so | CARD forbids quoting Cordier's Latin unless it was read at the plate. The note does not say who read it, and a blind reader cannot check it |
| 12 | gloss | dn-016 | p0436.22 | τῆς ἀλύτου τῶν πάντων ἐφαρμογῆς | "the indissoluble fitting-together" | "the unloosable fitting-together" | § 20: ἄλυτος "unloosable", ἀδιάλυτος "indissoluble" |
| 13 | weak | dn-016 | p0434.23–24 | τῷ θεοειδῶς ἑνὶ πρὸς τὸν θεῖον ὑπέρσοφον καὶ νοῦν, καὶ λόγον … ἀποτυπουμένη | "stamped … toward the divine super-wise one, both mind and Word" | "stamped, as far as is attainable, toward the divine and super-wise, both Mind and Word" | "one" has no Greek word behind it (CARD). νοῦς and λόγος stand under the one article as names of God (the chapter's title: Wisdom, Mind, Word), so § 20's capitals give "Mind" as well as "Word". This is the harmoniser's stiff p0434.22 rendering that § 21 left to the blind readers. Also: the datives ἀμερείᾳ, ἀϋλίᾳ, τῷ … ἑνί may go with ἀποτυπουμένη ("stamped by partlessness …") rather than with συνοπτική; the English decides for συνοπτική without a T note |
| 14 | weak | dn-016 | p0436.48 | διὰ τῆς ὄντως πίστεως | "through the really-being faith" | "through the real faith" / "the faith that really is faith" | ὄντως "really" (§ 12) used attributively; "really-being" coins a participle the Greek lacks. Same class as dn-012 p0367.39 |
| 15 | err | dn-017 | p0446.20 (n4) | Ἐξ αὐτῆς εἶσιν αἱ θεοειδεῖς τῶν ἀγγελικῶν διακόσμων δυνάμεις | "From it go the deiform powers of the angelic arrays" | "From it are the deiform powers of the angelic arrays" | εἶσι(ν) "goes" is the 3rd singular of εἶμι, whose plural is ἴασι. It cannot take the feminine plural subject αἱ … δυνάμεις, so "go" does not construe. The plural εἰσιν "are" does. n4 is wrong to say both construe. The image check left the accent unresolved, so this is an accent-level reading, not an emendation: read εἰσιν, and log it in the OCR table |
| 16 | gloss | dn-017 | p0446.17–18 | καὶ αὐτὸ δέ … τὸ εἶναι δύναμιν, εἰς τὸ εἶναι ἔχει | "and being itself … has power for being" | "and to be itself … has power for to be" | § 20: αὐτὸ τὸ εἶναι (αὐτό outside the article) = "to be itself". It names S6's lower-case "being itself" as the form to sweep |
| 17 | weak | dn-017 | p0449.21 | τῆς ἀδρανείας | "the inertness" | "the want of force" (or bring dn-012 into line) | dn-012 p0366.43 gives ἀδρανές as "without force". One root, two Englishes, within DN's run on evil and privation |
| 18 | err | dn-018 | p0456.40–0457.01 | ἕτερά τινα τοῖς φαινομένοις παρ᾿ ὃ φαίνονται, σημαίνειν οἰητέον | "must be supposed to signify, to those to whom they are shown, certain other things beside what they appear" | "must be supposed to signify, by the things that appear, certain other things beside what they appear" (or "… certain things other than the appearances, beside what they appear") | τὰ φαινόμενα are the things that appear: the figures themselves. The Greek has no persons here, and "those to whom they are shown" would need οἷς φαίνονται. The English adds an audience and moves the dative off the figures. That is a wrong referent in a sentence about how the figures signify |
| 19 | gloss | dn-018 | p0457.23–24 | μὴ ἀλλοίωσίν τινα τῆς ὑπερατρέπτου ταὐτότητος | "some alteration of the superunturning sameness" | "some change of the superunturning sameness" | § 17 (and this chunk's own n14): ἀλλοίωσις "change", ἑτεροίωσις "alteration" (§ 18). At p0458.28, a page later, the two stand side by side as "change … alteration". Here ἀλλοίωσις takes ἑτεροίωσις's word |
| 20 | weak | dn-018 | p0455.16–17 | φέρε καὶ τούτων τῶν θεωνυμιῶν ἀγαλμάτων, ὅσα ἡμῖν ἐμφανῆ, θεωρήσωμεν | "let us contemplate also, of these statues, the divine namings, as many as are manifest to us" | "let us contemplate also, of these divine namings, the statues, as many as are manifest to us" | n1 takes the two genitives as appositive ("these divine namings, statues"), with ὅσα partitive on them. The English inverts the pair, making "the divine namings" the object and "statues" the partitive. So it neither renders the Greek nor matches its own note |
| 21 | note | dn-018 | n18 (p0456.35) | Τὸ δὲ ἕτερον, ἐπειδὴ … μένον ἐφ᾿ ἑαυτοῦ | n18: neuter μένον "has nothing to agree with" | n18 should name τὸ ἕτερον and say why that agreement is rejected | The neuter subject Τὸ δὲ ἕτερον opens the sentence, and the parallel τὸ ταὐτόν paragraph just above runs all its participles in the neuter (μένον, ἔχον). The print can be construed. Following c6.73 μένων is defensible, because ἑστηκώς and ἐπιδιδούς beside it are masculine, but § 9 (b) applies only where the print does not construe. The note must make that case, not assert that there is no antecedent |
| 22 | weak | dn-018 | p0456.29 (and dn-015 p0428.32, dn-013 p0409.21) | περιουσία / περισσεία | "abundance" (περιουσία here and in dn-017), "surplus" (περιουσία, dn-015), "abundance" (περισσεία, dn-013) | one English per lemma: περιουσία "surplus" (or "abundance") throughout, and a different word for περισσεία ("superabundance" or "excess") | The two lemmas share "abundance", and περιουσία has two Englishes (CARD: one English word per Greek word) |
| 23 | weak | dn-018 | p0456.21 vs dn-015 p0429.22 | ἀπροσδεής / ἀνενδεής | "without need" for both | keep them apart (e.g. ἀπροσδεής "needing nothing besides", ἀνενδεής "without need") | two privatives, one English |
| 24 | neg | dn-019 | p0469.33–36 | καὶ γὰρ οὐ τὰ πάντα καὶ ἀπολύτως ἀγένητα καὶ ὄντως ἀΐδια πανταχοῦ φησιν αἰώνια, καὶ τὰ ἄφθαρτα δὲ, καὶ ἀθάνατα, καὶ ἀναλλοίωτα … ὡς ὅταν λέγῃ· Ἐπάρθητε, πύλαι αἰώνιοι | "for it does not everywhere call everlasting the things that are in all respects and absolutely ungenerated and really perpetual; and also the incorruptible, and immortal, and unalterable, and those that are in the same way; as when it says: «Be lifted up, everlasting gates»" | "for it is not everywhere the things in all respects and absolutely ungenerated and really perpetual that it calls everlasting, but the incorruptible too, and immortal, and unalterable, and those that are in the same way; as when it says …" (or keep "and … too" without "but", but end the negated clause before the incorruptible) | The οὐ denies that the word αἰώνιος is kept to the ungenerated. καὶ … δέ then adds, affirmatively, that it is used of the incorruptible too, and the gates are the example. The English puts the incorruptible after a semicolon as a further object of "does not … call". A reader takes the English to deny that Scripture calls the incorruptible "everlasting", which the gates example then contradicts. The count is unchanged but the negation's reach is wrong, at the hinge of the 10.3 argument |
| 25 | err | dn-019 | p0469.35 (n7) | ἄφθαστα | "the incorruptible" (ἄφθαρτα, emended) | as dn-016 p0435.27: translate the print ("the unovertaken"), with a T note giving ἄφθαρτα; or the coordinator rules this real-word misprint class into § 9 | Same rule question as οἴσεται. ἄφθαστος is a Greek word ("not to be overtaken"), and n7 itself says the print gives "the unovertaken": it construes. § 9 (a) then requires translating it, and Migne gives no variant (n7). The case for ἄφθαρτα is strong (τοῦ ἀφθάρτου … αἰῶνος ten lines below, ἀθάνατα beside it), but it rests on sense and on Cordier's Latin (unverified here). The OCR row says the image check filed it as a Migne misprint; if that filing is the ruling, § 9 should say that a misprint which yields a real word may be corrected. As written, § 9 does not allow it |
| 26 | note | dn-019 | n7 | — | quotes Cordier «et incorrupta, immortaliaque et immutabilia» | say the Latin was read at the plate | CARD: Cordier's Latin may be quoted only from the plate |
| 27 | note | dn-019 | p0470.13 (n11) | καὶ ἡ βασιλεία αὐτοῦ βασιλεία πάντων τῶν αἰώνων | "and his kingdom is «a kingdom of all the aeons»" | "and «his kingdom» is «a kingdom of all the aeons»", or open the « before "his kingdom" | n11 counts ἡ βασιλεία αὐτοῦ as part of the quotation of Ps 144:13 (αὐτοῦ for σου), but the guillemets leave it outside. Swete: ἡ βασιλεία σου βασιλεία πάντων τῶν αἰώνων |
| 28 | note | dn-020 | p0476.43 (n6) | ἰσχυρίζεται μὴ πᾶσιν εἶναι ἐραστὴν τὴν εἰρήνην | "he insists that not all are lovers of peace"; n6: ἐραστήν is ἐραστής "lover", with the construction turned | "he insists that peace is not yearned for by all" | ἐραστήν agrees with τὴν εἰρήνην: it is the feminine accusative of the adjective ἐραστός (ἐραστή, accented ἐραστήν), with πᾶσιν as the dative of the person. ἐραστής is masculine and has no place here. GLOSSARY § 14: ἐραστός "yearned for". The note misidentifies the lemma, the English then has to recast the clause, and the rule word is lost. The sense survives roughly; the construal and the gloss do not |
| 29 | err | dn-020 | p0478.09–10 | εἶτα τῶν ὅλων αὐτῶν μετεχόντων, εἶτα τῶν μερικῶς αὐτῶν μετεχόντων | "then of those that partake of them wholly, then of those that partake of them partially" | "then of the wholes that partake of them, then of those that partake of them partially" | The print has the adjective ὅλων agreeing with μετεχόντων ("the whole things partaking"). It construes. "partake … wholly" is Migne's c7.28 τῶν ὁλικῶς αὐτῶν μετεχ., followed with no T note. § 9 requires the print, or a T note naming cycle 7.28 if the variant is preferred |
| 30 | weak | dn-020 | p0477.28–30 | αὐτοδύναμιν ἢ αὐτοζωὴν … καὶ τῆς αὐτοζωῆς, ἢ εἰρήνης, ἢ δυνάμεως ὑποστάτην | "giver of subsistence of Life-itself, or of peace, or of power" | "of Life-itself, or of Peace-itself, or of Power-itself" | The αὐτο- of αὐτοζωῆς serves the whole series, as the chapter's own n16 rules for αὐτοαγαθότητος καὶ θεότητος ("Goodness- and Deity-itself"). Lower-case "peace … power" breaks the argument of § 6, which is about the αὐτο- names, and treats the same construction two ways within one chapter |
| 31 | weak | dn-020 | p0478.08 | ὁ ἀγαθός | "he who is good" | "the Good" (or "the good One") | ὁ ἀγαθός is the divine name of DN 4. "he who is good" reads as a description, not a name |
| 32 | weak | dn-021 | p0486.11–13 | Καθ᾿ ὅσον ὑπερέχουσι τῶν οὐκ ὄντων τὰ ὄντα, ἅγια, ἢ θεῖα, ἢ κύρια, ἢ βασιλικά, καὶ αὐτῶν μετεχόντων αἱ αὐτομετοχαί | "By as much as beings surpass non-beings, holy, or divine, or lordly, or kingly, and the Shares-themselves surpass those that partake of them" | "By as much as the things that are holy, or divine, or lordly, or kingly surpass those that are not, and the Shares-themselves surpass those that partake of them" | The four adjectives are predicates of τὰ ὄντα, so the comparison is between things that ARE holy etc. and things that are NOT. The English sets them dangling after "non-beings", where they read as an unattached list. The negation is counted as carried, but its sense ("those that are not [holy …]") is blurred into "non-beings" in the ontological sense |
| 33 | note | dn-021 | n8 | κύρος / κῦρος | n8: "The plate is read as κύρος (accent) … the plate's κῦρος is translated" | "The accent is unresolved at the plate (OCR row); κῦρος is the word and is translated" | The note contradicts itself (plate κύρος, then "the plate's κῦρος") and contradicts its own OCR row, which says the accent was not resolved at the plate |
| 34 | err | dn-022 | p0489.28 (n4) | κατὰ μίαν τὴν ἄπαυστον καὶ ταύτην καὶ ὑπερπλήρη καὶ ἀνελάττωτον χορηγίαν | "according to the one unceasing and same and superfull and unlessened bestowal" (ταὐτήν, emended) | translate the print: "according to the one unceasing bestowal, and that both superfull and unlessened", with a T note giving ταὐτήν and Cordier | n4 itself says the print construes ("read as the idiom καὶ ταύτην, would give …"), and καὶ ταύτην καὶ … καὶ … is the regular idiom "and that, both … and …". Migne gives no variant. § 9 (a) then requires the print. This is the third real-word emendation in B's range (with οἴσεται dn-016 and ἄφθαστα dn-019), and the coordinator should rule the class once |
| 35 | note | dn-022 | n2, n4, n5 | — | n2 sets Migne's Latin variant in «»; n4 and n5 quote Cordier («una et eadem …», «sed quod ante …») in «» without saying they were read at the plate | variant and Cordier quoted in plain quotation marks, with "read at the plate" for Cordier | CARD: «» is for Scripture only, and Cordier may be quoted only from the plate. The same class as dn-015 n2, dn-016 n16 and dn-019 n7 |
| 36 | weak | dn-022 | p0489.14–15 | εἰ δοκεῖ τῷ λόγῳ, τὸ καρτερώτατον χωρῶμεν | "if it seems good, let us advance in our word to the mightiest itself" | "if it seems good to the discourse, let us advance to the mightiest itself" | τῷ λόγῳ is the dative after δοκεῖ ("if the account sees fit"). The English moves it onto the verb of motion |
| 37 | weak | dn-022 | p0489.36–37 | καὶ μία δυὰς, καὶ δεκὰς λέγεται, καὶ ἥμισυ ἕν, καὶ τρίτον καὶ δέκατον ἕν | "and one dyad, and decad, is spoken of, and one half, and one third and tenth" | "and a dyad and a decad is called one, and a half is one, and a third and a tenth is one" | The point is that each is called ONE: μία and ἕν are predicates. The English turns them into the article "one", and the argument (everything partakes of the one) disappears from the clause that illustrates it |
| 38 | weak | dn-022 | p0491.20–21 | ἐπ᾿ ἐσχάτων δὲ τῶν ὅλων αὐτῷ συνάπτουσαν, καθ᾿ ὅσον καὶ ἡμῖν ἐκείνῳ συνάπτεσθαι δυνατόν | "conjoining it to him, as far as it is possible for us too to be conjoined to him" | "conjoining it to that which …, as far as it is possible for us too to be conjoined to it" | αὐτῷ and ἐκείνῳ take up the neuter τὸ ὑπὲρ πᾶν ὄνομα … ("what is above every name"), and the English has just said "what is above every name". "him" changes the gender the sentence has set up |
| 39 | weak | dn-022 | p0491.24–30 (§ 21 test) | οὐ μόνον αὐτῶν τῆς ἀκριβείας ἀπολειπόμενοι … οὐδὲ τῆς κατὰ ἀγγέλους αὐτῶν ὑμνῳδίας … οὔτε μὴν αὐτῶν τῶν θεολόγων, οὐδὲ … ἀλλὰ καὶ τῶν ἡμῖν ὁμοταγῶν, ἐσχάτως καὶ ὑφειμένως | "falling behind not only their exactness (…), nor the hymn-singing of them as angels sing it; … nor indeed the theologians themselves, nor their ascetics, or companions, but even those of the same order as us, uttermostly and subordinately" | "falling behind not only their exactness (…), and not only the hymn-singing of them as angels sing it (…), nor only the theologians themselves, or their disciples and companions, but even those of our own order, last and lowest as we are" | Greek οὐ μόνον … οὐδέ … οὔτε μήν … ἀλλὰ καί is one climax ("not only … nor only … but even"). English "not only X, nor Y … but even Z" does not parse, and the "only" that carries the οὐδέ members is missing. The negation count is unaffected (each particle has a "not" or "nor"). "uttermostly and subordinately" is obscure for an adverbial pair describing the writer's rank. The § 21 recast is not wrong in sense, but it is the weakest English in the chapter |

## For the coordinator: classes that recur across chunks

**1. Real-word emendations against § 9.** The print can be construed in three places, and the English translates a conjecture instead. Migne gives no variant at any of them:

| site | print | English follows | note |
|---|---|---|---|
| dn-016 p0435.27 | οἴσεται "will bear" | εἴσεται | n16 |
| dn-019 p0469.35 | ἄφθαστα "unovertaken" | ἄφθαρτα | n7 |
| dn-022 p0489.28 | καὶ ταύτην "and that" | ταὐτήν | n4 |

Each conjecture is attractive and rests on sense and on Cordier's Latin. As § 9 is written (translate the print where it construes; T notes for our own corrections), each is an err.

Either revert the three, giving the conjecture in the T note, or add a ruling to § 9 that a misprint which happens to yield a real Greek word may be corrected on stated evidence. That second option is a coordinator's or Wilson's call, not a reader's.

The non-word and non-agreeing corrections in this range meet § 9 (c) and are accepted:
- ἐσγάταις (dn-020 n19), ἄλλη (dn-020 n20) and ἔστα. (dn-022 n14);
- πρός → πρό (dn-022 n5): the print gives no sense in the antithesis, and the phrase is printed with πρό a page later.

**2. Cordier's Latin quoted without a plate read.** This occurs at dn-016 n16, dn-019 n7, dn-022 n4 and n5. Three of the four are the evidence for item 1. CARD allows Cordier only from the plate, so each note should say it was read there, or drop the quotation.

**3. «» outside Scripture.** This occurs at dn-015 n2 (our own English), dn-020 p0477.14 (no fault; the guillemet there is OCR), and dn-022 n2, n4 and n5 (a Latin variant and Cordier).

**4. Two variants followed silently or misjudged.**
- dn-020 p0478.10: the English follows c7.28 ὁλικῶς with no T note, where the print's ὅλων construes (err).
- dn-017 p0446.20: n4 says that εἶσιν "go" construes with the plural αἱ δυνάμεις. It does not, because εἶσι is singular (err).

**5. The § 21 tests.** Each has a weak row above:
- p0409.06 (dn-013): passive "stretched out over by" against the active Greek.
- p0434.22–24 (dn-016): "the divine super-wise one, both mind and Word".
- p0491.25–30 (dn-022): the "not only … nor … but even" climax.

None is wrong in sense. All three should be recast.

**6. Lemma drift.** These are listed so a sweep can be one pass:
- περιουσία is "abundance" or "surplus", and shares "abundance" with περισσεία.
- ἀπροσδεής and ἀνενδεής are both "without need".
- ὄντως + noun is rendered "that really is" or "really-being" (dn-012, dn-016) where "real" is meant.
- ἀλλοίωσις is "alteration" once (dn-018), against § 17.
- ἀλύτου is "indissoluble" once (dn-016).
- The ἀδρανής family is "inertness" against "without force" (dn-017).
