# Blind read A: *Letters* (Ep.), ep-001 to ep-003

Reader A, 2026-12-09. Chunks ep-001 to ep-003: Letters I–VII and Letter VIII to col. 1092 (p-0533:3 to p-0546:42).

**Read against:**
- the checked Greek, `raw/kraken/dionysius-ep/checked/p-0NNN.txt`, with `verify/GREEK-PATCHES.tsv` and `verify/RESTORED-LINES.tsv` applied. The scaffolds were diffed line by line against checked/ (47 lines differ in these three chunks); where they differ, checked/ was read. The English follows checked/ at every differing line that bears on sense (στέρησιν, ὂν, μίμημα, εἰ, θεολογίαν, κατοικεῖν, δυνατόν, ἐπ᾿, ἐρωτικῶς, συγκαλεῖ, Νῦν, ἐξῄρηται, Θεοῦ;); the two plate misprints checked/ carries (p0539.31 ἕκαστυς, p0540.25 δφξαν) are handled by T notes under § 9 (c);
- Migne's variants in `notes/result-1.jsonl` (c1.10 to c1.92 fall in these chunks; every one was checked against the English);
- CARD.md, GLOSSARY.md §§ 1–26 whole, and translation-style.md (Pattern 7a, Pattern 17, the negation rule).

**Read blind:** I did not open PLATE-FIXES, HARMONISE, IMAGE-CHECK*, reports/, MATERIAL.md, or any published English, and translated from no memory of one. The image-check comments embedded in the chunks' own OCR tables were read as part of the chunk.

**Scripture:** checked against Swete at `~/wpb/data/swete-corrected/`, Swete's numbering. On disk: Gen, Ex, Lev, Judg, 1, 2, 4 Kgdms, Pss, Hos, Mic, Hab, Zech, Mal, Isa, Jer, Ezek, Dan. Numbers, Deuteronomy, Joshua, 2 Chronicles, Job, Amos, Sirach and the whole NT are "unverified on disk".

**Classes** (as the EH blind reads): **err** the English says something the Greek does not; **neg** negation sites and faults; **gloss** a ruled word not kept, by lemma; **note** a T/S/P note (or a marker, quotation mark, anchor) wrong about the Greek, the plate, a variant or Scripture; **weak** correct but misleading, stiff, or inconsistent.

## Summary

| Class | ep-001 | ep-002 | ep-003 | Total |
|---|---|---|---|---|
| err | 2 | 0 | 0 | **2** |
| neg (faults) | 0 | 0 | 0 | **0** |
| neg (weak, scope) | 2 | 0 | 0 | **2** |
| gloss | 1 | 0 | 1 | **2** |
| note | 1 + shared | shared | 8 + shared | **12** (notes 3, 4 and 9 span chunks; each counted once) |
| weak | 3 | 1 | 14 | **18** |

### Negation count

Every οὐ / μή / οὐδέ / οὔτε / μηδέ / οὐδείς / οὔπω printed in the Greek is carried in the English, in its place and polarity. No negation is added; none is dropped.

| Chunk | Sites | Result |
|---|---|---|
| ep-001 | 28 (Ep. I 4, Ep. II 0, Ep. III 2, Ep. IV 11, Ep. V 3, Ep. VI 8) | all carried; two scope blurs (neg weak 1–2) |
| ep-002 | 19 (Ep. VII) | all carried |
| ep-003 | 54 (Ep. VIII to col. 1092) | all carried |
| **Total** | **101** | **no fault** |

- The one variant that **adds** a negation, c1.85 at p0545.45 «legendum οὐχ ἀνέχεται», is correctly **not** followed: the print ἀνέχεται construes, the English "bears with the lawless" carries no "not", and T note 56 gives the variant (§ 22 (a)). Checked and passes.
- p0545.13 οὐκ ἐθέλοντα is carried as "unwilling": the negation is present as a privative. Passes.
- p0545.28 οὐδὲ … οὐδενί and p0539.06 οὐδὲ … οὐδ᾿ (doubled negatives, one sense) are each rendered by one English negative. Correct.
- α-privatives (ἀφανής, ἀγνωσία, ἀμίμητος, ἄσχετος, ἄρρητος, ἄγνωστος, ἄστατος, ἀδιάχυτος, ἀπρόσιτος, ἀόρατος, ἀνεξιχνίαστος, ἀνεξερεύνητος, ἀνεκδιήγητος, ἀνεξέλεγκτος, ἀκραιφνής, ἀνόμοιος, ἀήττητος, ἀκίνητος, ἀπειρία, ἀπιστέω, ἀπαξιόω, ἀναίτιος, ἀκακία, ἀνυπόπτως, ἄφατος, ἀχάριστος, ἄχραντος, ἀκοσμία, ἀταξία, ἄτοπος, ἀνομία, ἀφώτιστος, ἀγνοέω) are all rendered as privatives; none is given a free-standing English "not".

### Other checks

- **Pattern 17.** Gaius, Sosipater, Polycarp, Apollophanes (addressed at p0541.27–28) and Demophilus are "thou" throughout; the plural in Scripture («I know you not», p0545.48) is "you"; imperatives are bare. Compliant.
- **§ 24 heads and addresses.** All eight heads and addresses as ruled ("To the same Gaius." for Ep. III, which has no ΘΕΡΑΠΕΥΤῌ). Compliant.
- **Column anchors.** ep-001 and ep-002 complete. **ep-003 lacks [1092]** (note 10).
- **§ 9 / § 22 at every variant.** 83 variant calls in range. Followed with a T note: c1.13 (ep-001 n.7, § 9 (b)), c1.75 (ep-003 n.32, see note 11). Given in a T note and not followed: c1.42, c1.46, c1.54, c1.85. **Followed silently: c1.57** (note 2), and an omission at p0545.47 that coincides with c1.86 (weak 17). All others: the print is translated.

---

## 1. Sense and construction (err)

**err 1. ep-001 p0533.15–16.** The genitive is governed by the participle; the English turns it into a possessive with the wrong antecedent.
- Greek: καὶ τὸ ὑπερκείμενον αὐτοῦ σκότος καὶ καλύπτεται παντὶ φωτί …
- English: "and its darkness that lies above is both covered by every light …"
- What is wrong: αὐτοῦ stands inside the article–noun bracket, between τό and σκότος, after ὑπερκείμενον, and ὑπέρκειμαι takes the genitive ("lie above X"): "the darkness that lies above it/him". The English makes a possessive, and its only English antecedent is "the unknowing" (ἀγνωσία, feminine, which αὐτοῦ cannot be). Either Greek reading (above the light that is, or above God: § 8 "him") is lost; the English gives the unknowing a darkness of its own. Pattern 7a, reference mis-bound.
- Proposed: "and the darkness that lies above him is both covered by every light, and hidden from every knowledge" (or "above it", with a T note if the reader takes ὂν φῶς as the referent).

**err 2. ep-001 p0537.08–11.** The datives describe the light; the English hangs them on the man.
- Greek: Καὶ ἀοράτῳ γε ὄντι διὰ τὴν ὑπερέχουσαν φανότητα, καὶ ἀπροσίτῳ τῷ αὐτῷ διὰ τὴν ὑπερβολὴν τῆς ὑπερουσίου φωτοχυσίας, ἐν τούτῳ γίγνεται πᾶς ὁ Θεὸν γνῶναι καὶ ἰδεῖν ἀξιούμενος …
- English: "And in this, being invisible on account of the surpassing brightness, and the same unapproachable on account of the excess of the superessential outpouring of light, comes to be everyone who is deemed worthy to know and to see God, …"
- What is wrong: ἀοράτῳ … ὄντι and ἀπροσίτῳ τῷ αὐτῷ are datives agreeing with ἐν τούτῳ (the light/gloom). In the English the participle "being invisible" stands before the subject and binds to "everyone": the man who comes to see God is said to be invisible and unapproachable. γε is also dropped.
- Proposed: "And in this, which is invisible on account of the surpassing brightness, and the same unapproachable on account of the excess of the superessential outpouring of light, comes to be everyone who …".

## 2. Negations

No fault (see the count above). Two scope blurs:

**neg weak 1. ep-001 p0533.20–21.**
- Greek: αὐτῷ τῷ καθόλου μὴ γινώσκεσθαι, μηδὲ εἶναι
- English: "by the very not being known, universally, nor being"
- What is wrong: with the commas, "universally" can be read with the negation outside it ("not known by all"), the opposite of καθόλου μή "not known at all" (T note 6 says so, the sentence does not).
- Proposed: "by the very being universally not known, nor being" (keeping § 19 "universally").

**neg weak 2. ep-001 p0537.12–13.**
- Greek: αὐτῷ τῷ μὴ ὁρᾷν, μηδὲ γινώσκειν, ἀληθῶς ἐν τῷ ὑπὲρ ὅρασιν καὶ γνῶσιν γιγνόμενος
- English: "by the very not seeing nor knowing truly coming to be in what is above seeing and knowledge"
- What is wrong: with no comma "truly" binds back to "knowing", giving "not truly knowing", a weaker negation than the Greek's; the plate's comma sets ἀληθῶς with γιγνόμενος.
- Proposed: "by the very not seeing nor knowing, truly coming to be in what is above seeing and knowledge".

## 3. Glossary compliance (gloss)

**gloss 1. ep-001 p0533.20.** ὑπεριδρυμένος "established". § 11: ὑπεριδρύω **establish above**. Proposed: "established above, above mind and above essence" is clumsy; "set above mind and above essence" loses the root. Keep the ruling: "but he, established-above above mind and above essence" or rule a phrasing; at minimum the ὑπερ- may not vanish silently.

**gloss 2. ep-003 p0545.47.** δυνάμεις πολλὰς ἐποιήσαμεν "we have done many mighty works". § 10: δύναμις outside an order's name is **power**; the only Scripture exception ruled is βασιλεία (§ 20). Proposed: «In thy name we have done many powers», or a ruling that the plural of deeds takes "mighty works" with a T note.

Every other lemma in range was checked against §§ 1–26 and keeps its ruled English (heads § 24; ἐμφανής/ἐμφάνεια § 26; ἀφορίζω § 25 by sense, "mark off" of definition and gates, p0536.10, p0544.49; ἀσπάζομαι "kiss" § 25; προέχω "excel" § 25, p0543.04, p0546.41; ἀμοιβαί "alternations" § 25; τὰ ὅλα "the universe" § 25; ἄφατος "unsayable"; θεράπων "attendant"; ἐξελέγχω refute/convict by § 26; φιλάγαθος/ἀγαθοφιλής; φιλάνθρωπος substantive vs attributive; προστασία "presidency"; ὑπήκοος "obedient"; λοιδορέω "revile"; καιρός "season"; σέβομαι/σέβας; ἀναγράφω "record"; θεολογέω "theologise"; εἰκός "reasonable"; ἀνανεύω "look up"; ἀξία worth / "dignities"; παρά + acc. "contrary to"; ὑβρίζω "outrage", προπηλακίζω "insult"; θυμιάω "cense"; ἀποσῴζω "keep safe"; ἄδυτα "inner sanctuaries"; ἀποπίπτω "fall away"; ἀφίστημι "stand away").

## 4. Notes, quotation marks, anchors (note)

**note 1. ep-001 n.5 and OCR rows p0533.14, p0535.02.** Wrong about the Greek column. n.5 says "The Greek column keeps the machine reading's relative ὃν"; checked/ p0533.14 now reads **ὂν** (one of the later hand repairs). Likewise the OCR rows for p0533.14 and p0535.02 say "checked/ keeps the OCR form"; checked/ reads ὂν and εἰ. The English is right; the note and rows must be brought to checked/ (§ 22: "the plate prints" must match checked/).

**note 2. ep-003 p0543.35.** **A variant followed silently** (§§ 16, 22).
- Greek (plate): … ἀνανεύσωμεν, οὐκ ἀνδρῶν ἱερῶν ἐπιεικείας, οὐ φιλανθρώπων ἀγγέλων ἀγαθότητας **ἐξαγγέλλοντας** …
- English: "let us look up toward the uphill: not announcing …"
- The printed accusative has no construction with the first-person subject of ἀνανεύσωμεν; the English renders c1.57 ἐξαγγέλλοντες, D. S. P., the nominative, with no T note. The English is right under § 9 (b); it needs the T note with c1.57.

**note 3. «» for non-Scripture in notes** (§ 22: «» is for Scripture only).
- ep-001 n.1 «ΕΠΙΣΤΟΛΗ Γ.»; ep-001 n.7 «γρ. ὑπερουσίως» (and «γρ.» in its OCR row); ep-003 n.55 «προποιοῦντας legendam itaque habent optimi codices»; ep-003 n.56 «legendum οὐχ ἀνέχεται». Use plain "…". (The variant numbers and texts in all four agree with result-1.jsonl: c1.13, c1.54, c1.85.)

**note 4. «» on Scripture that is not verbatim, or not checkable on disk** (§ 25: «» only for a quotation checked verbatim on disk; Luke 12:37 lost its «» for one added phrase).
- Verbatim and on disk: **Ps 138:6** (ep-001 p0537.15–17; Swete ἐθαυμαστώθη ἡ γνῶσίς σου ἐξ ἐμοῦ· ἐκραταιώθη, οὐ μὴ δύνωμαι πρὸς αὐτήν; n.19's description of Swete's point is right). Passes.
- On disk, **not verbatim**: Jer 23:21 (ep-003 n.44 itself lists three differences: αὐτούς, Οὐκ ἐλάλουν, προεφήτευον); Isa 66:3 (n.45: ὁ ἀσεβής, ὁ ἀποκτείνων). Both still carry «».
- NT, unverifiable on disk, and in several cases altered by the notes' own account: Rom 1:25 (ep-002 n.5); Acts 13:22 (ep-003 n.12: Εὕρηκα for Εὗρον); Luke 6:35; Matt 5:45 (n.22: verb moved); Matt 12:26 (n.28: γάρ for οὖν); Matt 7:22 + Luke 13:27 joined and altered (n.46); Rom 2:23 (καυχωμένοις, ἀτιμάζειν for καυχᾶσαι, ἀτιμάζεις).
- The coordinator to rule: either the NT is exempt from "on disk" (then say so in § 25) or these lose their «»; the two on-disk non-verbatim ones (Jer, Isa) fall under § 25 as written.

**note 5. ep-003 n.28.** "Dionysius omits οὖν." He does not omit it: he has **γάρ** in its place (πῶς γὰρ σταθήσεται, Matt 12:26 πῶς οὖν σταθήσεται). Proposed: "Dionysius has γάρ for οὖν".

**note 6. ep-003 n.5, n.13, n.14, n.39.** "Not checked against Swete" for Exodus, Genesis and Leviticus, which are on disk. Checked here and all pass: Ex 4:14 θυμωθεὶς ὀργῇ Κύριος ἐπὶ Μωυσῆν; Ex 23:4–5 τῷ ὑποζυγίῳ … τοῦ ἐχθροῦ σου; Gen 4:8; Gen 50:20; Lev 16:2, 16:34 ἅπαξ τοῦ ἐνιαυτοῦ. And n.5 / n.41 cite the formula ὠργίσθη θυμῷ Κύριος only from Num 32:13 (not on disk), when it stands verbatim on disk at Judg 2:14, 2:20, 3:8, 10:7, 4 Kgdms 13:3, Ps 105:40. The notes should say "checked against Swete" and may cite an on-disk instance of the formula.

**note 7. ep-003 n.41, p0545.38–39.** Not wrong for the print (Ὀζία, Uzziah, 2 Chr 26, unverified on disk), but it omits c1.82: «Ὀζᾶ, D.» This is **Uzzah**, struck for touching the ark, 2 Kgdms 6:7 (Swete: καὶ ἐθυμώθη Κύριος τῷ Ὀζά), which fits the sentence just before it ("the Levites shall not touch the holy things, lest they die"). Swete has no προπέτεια at 2 Kgdms 6:7. A T note giving c1.82 and the Uzzah reference is owed. The print construes and stays (§ 22 (a)).

**note 8. ep-003 OCR row p0546.40.** The embedded image-check comment says "raised call 93". result-1.jsonl puts call **92** at p-0546 line 40 (anchor ἀφορίζεσθαι). Call 93 does not fall in this range. Correct the row. T note 54 does not give a number and is right.

**note 9. Note numbering out of sequence.** ep-002: [^23] and [^24] stand in the text before [^3]. ep-003: [^55] stands between [^14] and [^15], [^56] after [^45], [^57] after [^52]. Renumber in text order.

**note 10. ep-003: missing column anchor [1092].** The scaffold sets p-0546 as Greek col. 1092, and p0546.01 begins "Προσέχειν δὲ ἕκαστον ἑαυτῷ χρή". The English has no [1092] ("But each must attend to himself …"), although n.32 itself cites "p. 1092". Hard rule 1. Insert "[1092] But each must attend to himself".

**note 11. ep-003 n.32, p0545.04 ἐγχειρήσασα.** For the coordinator, not a fault. n.32 follows c1.75 ἐγχειρίσασα under § 9 (b), on the ground that the print has no construction. Under § 22's sharpened (a), a print that is a Greek word and construes is translated. Later Greek uses ἐγχειρέω τινί τι for "entrust", which is exactly ἐγχειρίζω's sense (Lampe; not verifiable on disk). If so, the English "committing … to others" stands, the branch becomes (a), and the T note should say that the print is translated, with c1.75 as the alternative.

**note 12. CARD vs GLOSSARY.** The CARD's voice section says "οὐχ ἁπλῶς is 'not idly'"; § 26 rules ἁπλῶς "simply" and records S2's "not idly" for οὐχ ἁπλῶς as corrected (εἰκῆ is "idly"). ep-003 p0544.45 follows § 26 ("not simply"), and that is right. The CARD line should be struck so that a later stint does not revive it.

Other notes checked and passing: ep-001 n.2, n.10 (Mal 3:1, Swete ἐξέφνης), n.13, n.15 (Isa 7:14 on disk), n.17, n.21, n.22, n.23; ep-002 n.7 (δφξαν, § 9 (c)), n.13 (4 Kgdms 20:8–11, Isa 38:7–8, on disk), n.14 (4 Kgdms 20:12–13), n.17 (c1.42 ἀπορίαν, S.), n.20 (Job not on disk), n.21 (δυνατόν = checked/), n.23 (ἕκαστυς), n.24; ep-003 n.2 (c1.46), n.12's Swete readings (Ps 88:21, 1 Kgdms 13:14), n.30 (Mal 2:7), n.35 (1 Kgdms 13:8–14), n.44 and n.45 (Swete as quoted), n.54, n.55 (c1.54), n.56 (c1.85), n.57.

## 5. Weak

**weak 1. ep-001 p0533.13.** ἀλλὰ μή → "and not". Proposed: "but not according to privation".

**weak 2. ep-001 p0534.08 / p0535.07.** μίμημα "imitation" and μίμησις "imitations": two lemmas, one English, in adjacent sentences (ἀμίμητον μίμημα, then ὑπερέχει τῶν μιμήσεων). For a ruling. The coordinator might give μίμημα "copy" and keep "imitation" for μίμησις.

**weak 3. ep-001 p0537.17.** «… I can by no means come to it»: "come" has no Greek word (n.19 admits it). The Greek is elliptical (οὐ μὴ δύνωμαι πρὸς αὐτήν). Proposed: "I can by no means [attain] to it", or keep "come" and bracket it as supplied.

**weak 4. ep-002 p0540.15.** Καὶ οὐ … ἔγωγέ φημι: the emphatic ἔγωγε is dropped, although p0539.21 Ἐγὼ μέν is "I, for my part". Proposed: "And I for my part do not mean …".

**weak 5. ep-003 p0542.10.** διὰ τὴν πολλὴν πραότητα → "on account of his great meekness": "his" is supplied (CARD: no supplied possessives). Proposed: "on account of the great meekness".

**weak 6. ep-003 p0543.01–02.** ἀπαυθαδιαζομένῳ καὶ ἀντιτείνοντι … ὠργίσθη θυμῷ Κύριος. The dative, the one at whom the Lord was angry, is turned into a "when" clause, and "with him" is lost. Proposed: "that the Lord was wroth with anger at him when he was exceedingly self-willed and resisting the divine counsels".

**weak 7. ep-003 p0543.14.** "called upon him who is good for salvation" reads as "good-for-salvation". Proposed: "called upon him who is good, for salvation".

**weak 8. ep-003 p0543.50–51.** δεῖται μὴ ἀπαξιωθῆναι τῶν ἐρωμένων → "begs not to be disdained by those he yearns for". The bare genitive with passive ἀπαξιόω is the thing of which one is deemed unworthy, not an agent. Proposed: "begs not to be deemed unworthy of those he yearns for".

**weak 9. ep-003 p0544.05 vs p0543.12.** περὶ τῶν προτέρων is "about earlier things" at p0543.12 and "about what went before" at p0544.05. Make one English.

**weak 10. ep-003 p0544.24.** μετανοοῦντα "the penitent". This collides with § 13's order-name "the penitents" (οἱ ἐν μετανοίᾳ), which is not what is printed here. Proposed: "that one repenting was to be pitied".

**weak 11. ep-003 p0544.25–26.**
- Greek: «Ἔξιθι,» ἔφης τῷ ἱερεῖ, μετὰ τῶν ὁμοίων καὶ εἰσεπήδησας
- The plate's comma sets μετὰ τῶν ὁμοίων with εἰσεπήδησας. The English 'thou saidst to the priest, "Get out", with those like thee, and didst leap' leaves the phrase floating between the command and the leap.
- Proposed: 'thou saidst to the priest, "Get out"; and with those like thee thou didst even leap into …'.

**weak 12. ep-003 p0545.03.** ἑτέροις δηλαδὴ τοῖς ἐνδοτέροις: δηλαδή is dropped, although it is "that is" at p0544.07. Proposed: "committing the imparting to others, that is, to those more inward than they".

**weak 13. ep-003 p0545.17 vs p0544.36.** καταστροφή "overturning" and ἀνατρέπω "overturned": two lemmas, one English, one page apart. Proposed: καταστροφή "ruin" (or rule).

**weak 14. ep-003 p0545.18–19.** εἰ μὲν ἐθναρχία τις ἐνεχείρησεν οὐ προστεταγμένον αὐτῷ → "if some ethnarchy put its hand to what was not prescribed to it". αὐτῷ is masculine or neuter and cannot refer back to ἐθναρχία, so the "it" is wrong. c1.77 (ἐθναρχίαν D., ἐθναρχίας P.) makes τις "someone". Translate the print, with "to him", and give c1.77 in a T note.

**weak 15. ep-003 p0545.37 vs ep-001 p0537.16.** οὐ μή is "by no means" in Ps 138:6 (Ep. V) and "shall not" at p0545.37 (οὐ μὴ ἅψονται). Make one English: "shall by no means touch".

**weak 16. ep-003 λίαν.** "exceedingly" at p0543.01, "very" at p0543.15 and p0544.09. Make one English.

**weak 17. ep-003 p0545.47.**
- Greek: … δυνάμεις πολλὰς ἐποιήσαμεν, **καί**, Οὐκ οἶδα ὑμᾶς, ἀποκρίνεται
- The English drops καί between the two quotations. That is exactly c1.86 («καὶ non est in S. P. D.»), so in effect it is a variant followed silently.
- Proposed: "… «In thy name we have done many mighty works», and «I know you not», he answers …".

**weak 18. ep-003 p0546.34.** ταῦτα θεμιτὸν εὐθύνειν → "to call these to account". ταῦτα is neuter, and "these" reads as persons, against p0544.32 and p0546.05, where εὐθύνεσθαι has persons. Proposed: "to set these things right" or "to call these things to account".
