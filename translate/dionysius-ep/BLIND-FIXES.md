# Ep. blind-read fixes (2026-12-09)

Fixer's record for Pseudo-Dionysius, *Epistulae* I–X, ep-001 … ep-007, on `BLIND-READ-A.md` (ep-001–003) and `BLIND-READ-B.md` (ep-004–007), under the coordinator's rulings in RUN.md («Coordinator rulings on the blind reads», items 1–8), CARD, GLOSSARY §§ 1–26 (§ 22 above all). Every finding was checked against checked/ before editing. Only `ep-001.en.md` … `ep-007.en.md` were edited (bodies, notes, OCR-table cells), by targeted replacements; `checked/`, `ruled/`, `verify/`, `notes/`, scripts and data/ untouched; kt-apply not run. Originals kept at `/private/tmp/claude-501/s/958591025633/scratchpad/pdep-bfix/before/`; check scripts beside them (`neg.py`, `notes.py`, `quotes.py`, `anchors.py`, `renum.py`, `lk.py`).

## (i) Findings: done / declined

| class | A | B | done | declined |
|---|---|---|---|---|
| err | 2 | 2 | 4 | 0 |
| neg (scope) | 2 | 0 | 2 | 0 |
| gloss | 2 | 4 | 6 (A 2 and B 1, 4 kept by ruling 7 with a T note) | 0 |
| note | 12 | 8 | 19 | 1: A note 12 (the CARD line is not in this fixer's files; ruling 7 already supersedes it: for the coordinator) |
| weak | 18 | 17 | 32 | 3: A weak 2, A weak 3, B weak 11 |
| **total** | 36 | 31 | **63** | **4** |

Declined, with reasons:
- **A weak 2** (μίμημα "copy" / μίμησις "imitation"): ἀμίμητον μίμημα "inimitable imitation" is a pun on one root; "inimitable copy" loses it. A split is a GLOSSARY decision, not a site fix: for the coordinator.
- **A weak 3** («… I can by no means come to it»): οὐ μὴ δύνωμαι πρὸς αὐτήν is elliptical and English needs a verb; n.19 already names "come" as the rendering of πρὸς αὐτήν; the CARD has no bracket convention for supplied words.
- **B weak 11** (p0552.27–28): the plate's comma after χεομένην sets ὁρῶντες with ἐφ᾿ ἑαυτῆς ἑστῶσαν only, so σεφθείημεν governs πηγήν, as the English has it; "it" is the shared object, not a new referent. The reader's construal is possible but not closer to the print.
- **A note 12**: outside the files I may edit.

## (ii) Ruled-for changes beyond the readers' rows

- **«» (ruling 3), applied strictly: a quotation altered in any way loses its marks and takes "cf." in its S note**, the unit being the whole quotation. Dropped: Acts 13:22 (Εὕρηκα), Matt 5:45 (verb moved), Matt 12:26 (ὁ Θεός inserted, γάρ for οὖν), Jer 23:21 (three changes; καὶ αὐτοὶ ἔτρεχον alone would be verbatim), Isa 66:3, Matt 7:22–23 + Luke 13:27 joined (Οὐκ οἶδα ὑμᾶς alone is verbatim at Matt 25:12), Rom 2:23 (two pieces) in ep-003; **Heb 4:15** in ep-004 (Dionysius has οὐκ ἔχομεν without the source's γάρ: B had passed it) and **Heb 12:23** in ep-006 (case changed to the accusative: B had passed it as "case-adjusted"). Non-Scripture «» in notes/OCR to "…": ep-001 n.1, n.7 and OCR p0533.21; ep-003 n.55, n.56 (now n.15, n.48) and the "τωκε" in OCR p0546.21; ep-004 n.37 (now 28) and OCR p0549.04; ep-007 n.10 (now 9) and OCR p0560.03.
- **Swete/SBLGNT tags** added to the S notes that quote on-disk text (ruling 4): ep-002 n.5 (now 7); ep-003 n.5, 12, 13, 14, 21, 22, 28, 33, 39, 41, 44, 45, 46, 49 (old numbers); ep-004 n.17, 19, 21, 23, 29, 33 (old numbers). Off-disk books marked "not checked against Swete": ep-003 n.10 (Num 16:15, missed by A), n.14 (Job), n.41 (2 Chr); ep-004 n.22, n.23 (Numbers).
- **OCR kind `print`** for the § 9 (b) sites (ruling 5): ep-004 p0549.04, ep-006 p0555.19, p0556.11, ep-007 p0560.03 (B's four) and, for consistency, **ep-003 p0545.04** (the sixth (b) site; ep-001 p0533.21 was already `print`).
- **λίαν "exceedingly"** (A weak 16) carried to ep-007 p0559.12 ("O thou exceedingly loved", was "greatly"); σφόδρα keeps "very" (p0543.05 "very meek").
- ep-003 p0542.12 "before his meekness" → "before the meekness", same class as A weak 5.

## (iii) Per chunk (note numbers are the OLD ones; the renumbering is at the end of each chunk)

### ep-001
- **A err 1** p0533.15–16 τὸ ὑπερκείμενον αὐτοῦ σκότος: "and its darkness that lies above" → **"and the darkness that lies above him"**. DONE
- **A err 2** p0537.08–11 ἀοράτῳ γε ὄντι … ἀπροσίτῳ τῷ αὐτῷ agree with ἐν τούτῳ: "And in this, being invisible …" → **"And in this, which is indeed invisible on account of the surpassing brightness, and the same unapproachable …"** (γε as "indeed"). DONE
- **A neg weak 1** p0533.20–21 καθόλου μή: "by the very not being known, universally, nor being" → "by the very not being known at all, nor being" (ruling 1); n.6 says καθόλου μή is "not … at all". DONE
- **A neg weak 2** p0537.12–13: comma after "nor knowing" (the plate's comma before ἀληθῶς). DONE
- **A gloss 1** p0533.20 ὑπεριδρυμένος: "established above mind" → "established above, above mind and above essence" (§ 11, ruling 7); n.6 names it. DONE
- **A weak 1** p0533.13 ἀλλὰ μή: "and not" → "but not". DONE
- **A note 1** n.5 and OCR rows p0533.14, p0535.02 brought to checked/ (ὂν, εἰ: the coordinator's hand repairs). DONE
- **A note 3** n.1 «ΕΠΙΣΤΟΛΗ Γ.», n.7 «γρ. ὑπερουσίως», OCR p0533.21 «γρ.» → "…". DONE
- A weak 2, A weak 3: DECLINED (above).
- Notes: 23, already in order; none renumbered.

### ep-002
- **A weak 4** p0540.15 ἔγωγε: "And I do not mean" → "And I for my part do not mean". DONE
- **A note 4** Rom 1:25 «the creation beside him who created»: τῇ κτίσει παρὰ τὸν κτίσαντα verbatim in SBLGNT: marks kept, n.5 tagged SBLGNT. DONE
- **A note 9** renumbered: old 23, 24 (in text before 3) → 3, 4; old 3–22 → 5–24; OCR cross-references updated (ἕκαστυς → n.3, low point → n.4, δφξαν → n.9, δυνατόν → n.23). DONE

### ep-003
- **A note 2 / ruling 2** p0543.35 ἐξαγγέλλοντας: the printed accusative agrees with nothing (subject "we"); § 9 (b): the English "not announcing" stands on c1.57 ἐξαγγέλλοντες, D. S. P.; T note added to n.15. DONE
- **A weak 17 / ruling 2** p0545.47 καί restored: "… mighty works, **and**, I know you not, he answers …"; n.46 names c1.86 "καὶ non est in S. P. D.". DONE
- **A gloss 2 / ruling 7** δυνάμεις "mighty works" stands; T note added in n.46 (§ 10). DONE
- **A note 4 / ruling 3** «» dropped at Acts 13:22, Matt 5:45, Matt 12:26 (×2), Jer 23:21 (×3), Isa 66:3, Matt 7:22 + Luke 13:27 (×3), Rom 2:23 (×2); each S note now "Cf." and says why; Luke 6:35 «is kind toward the ungrateful» kept (verbatim), and the Luke 15:6 note quotation kept (verbatim). DONE
- **A note 5** n.28: "omits οὖν" → "has γάρ for οὖν, and sets ὁ Θεός inside the first clause". DONE
- **A note 6 / ruling 4** n.5 (Ex 4:14, Swete θυμωθεὶς ὀργῇ Κύριος; formula at Judg 2:14, 2:20, Ps 105:40, Swete; Num 32:13 not checked), n.13 (Ex 23:4–5, Swete), n.14 (Genesis Swete; Job not on disk), n.39 (Lev 16:34, Swete). DONE
- **A note 7 / ruling 4** n.41: c1.82 "Ὀζᾶ, D. Μαρία λελέπρωται, Ch." and cf. 2 Kgdms 6:6–7 (Swete ἐθυμώθη Κύριος τῷ Ὀζά), print kept (§ 9 (a)). DONE
- **A note 8 / ruling 5** OCR p0546.40: "call 93" → the call is 92 (c1.92). DONE
- **A note 9 / ruling 6** renumbered (map below). DONE
- **A note 10 / ruling 5** [1092] inserted at p0546.01 "[1092] But each must attend to himself". DONE
- **A note 11 / ruling 7** n.32: mentions the later "entrust" sense of ἐγχειρέω (not verifiable on disk); the (b) ruling stands. DONE
- **A note 3** n.55, n.56, OCR p0546.21 «» → "…". DONE
- **A weak 5** p0542.10 "his great meekness" → "the great meekness" (and p0542.12 "his meekness" → "the meekness"). DONE
- **A weak 6** p0543.01–02: "that the Lord was wroth with anger at him when he was exceedingly self-willed and resisting the divine counsels"; n.5 names the dative. DONE
- **A weak 7** p0543.14 "him who is good, for salvation". DONE
- **A weak 8** p0543.50 "begs not to be deemed unworthy of those he yearns for". DONE
- **A weak 9** περὶ τῶν προτέρων: p0544.05 "about what went before" → "about earlier things" (as p0543.12). DONE
- **A weak 10** p0544.24 μετανοοῦντα: "that the penitent was one to be pitied" → "that one who repents was to be pitied"; n.25 says it is not § 13's order-name. DONE
- **A weak 11** p0544.25–26: 'thou saidst to the priest, "Get out", and with those like thee didst leap into the inner sanctuaries' (μετὰ τῶν ὁμοίων with εἰσεπήδησας, as the plate's comma sets it; καί as "and" before it). DONE
- **A weak 12** p0545.03 δηλαδή: "to others, that is, to those more inward than they". DONE
- **A weak 13** p0545.17 καταστροφή "overturning" → "ruin" (off ἀνατρέπω "overturn"); T in n.33. DONE
- **A weak 14** p0545.18–19 αὐτῷ: "prescribed to it" → "prescribed to him"; new T note gives the sense-construction and c1.77 (ἐθναρχίαν D., ἐθναρχίας P.: τις "someone"); print kept (§ 9 (a)). DONE
- **A weak 15** p0545.37 οὐ μὴ ἅψονται: "shall not touch" → "shall by no means touch" (as Ps 138:6); n.40. DONE
- **A weak 16** λίαν "exceedingly": p0543.15 "very forbearingly" → "exceedingly forbearingly", p0544.09 "very justly" → "exceedingly justly" (p0543.01 already). DONE
- **A weak 18** p0546.34 ταῦτα: "to call these things to account". DONE
- Renumbered (old → new): 55→15, 15–33→16–34, new (ethnarchy)→35, 34–45→36–47, 56→48, 46–52→49–55, 57→56, 53→57, 54→58. Cross-references updated (OCR p0545.04 → n.33, p0546.21 → n.56, p0546.40 → n.58; n.43 "as at n. 5").

### ep-004
- **B err 1 / ruling 1** p0548.32–34: **"for, as Jesus heard these things, they did not please him, the disciples who were then unpartaking of the meek and good spirit."** n.24 rewritten: ταῦτα object of ἀκούοντα; οἱ … μαθηταί the postponed subject of ἤρεσκον. DONE
- **B err 2 / ruling 1** p0549.34–35 ἄχρις οὗ τὸ σήμερον: "until today" → **"as long as it is Today"**, new S note "Cf. Heb. 3:13 (SBLGNT), ἄχρις οὗ τὸ Σήμερον καλεῖται" with a T line that Dionysius leaves out the verb. ⚑ The ruling's wording was "as long as it is called Today": "called" (καλεῖται) is not in Dionysius's Greek, and the CARD forbids an English word with no Greek word, so the English stops at "it is Today" and the S note gives Hebrews' "is called". For the coordinator, if the ruling's wording is wanted, one word.
- **B note 3 / ruling 4** n.23: Luke 9:54's Elijah clause is a variant SBLGNT does not print; 4 Kgdms 1:10–12 tagged Swete. DONE
- **B note 4** n.22, n.23 Numbers "not checked against Swete". DONE
- **B note 5 / ruling 4** n.29: "a hierarch in Crete" removed ("a holy man of Crete who celebrated the rites of the mysteries; the letter gives him no order"); n.31 "perhaps the festal days of the newly baptised (the letter does not say)". DONE
- **B note 6** n.37 and OCR p0549.04 «lege …» → "…". DONE
- **B note 7 / ruling 6** renumbered (below). DONE
- **B note 8** (i) OCR p0549.04 kind `print`; (ii) OCR p0547.30 brought to checked/ (εἴ πού). DONE
- **B gloss 1, 2 / ruling 7** χῶρος "region" and ὥρα "it is time" stand; T notes added (n.34, n.7). DONE
- **B weak 1** p0547.41 "both another God" → "both a God and other priests" (ἑτέρους agrees with ἱερέας only); n.7. DONE
- **B weak 2** p0547.44 "rendered unto the in-every-way holy" → "rendered toward what is in every way holy" (ἀποτελέω "render", GLOSSARY). DONE
- **B weak 3** p0548.30 "thy impulses, that are no object of zeal". DONE
- **B weak 4** p0549.03 gnomic aorist: "do not altogether do to those what they wish". DONE
- **B weak 5, 6 / ruling 2** p0549.45–47: "not having enjoyed even his sleeps themselves, many as they were, and ever cut short, free of disturbance" (ἐγκοπτομένων "cut short", the ruling's word, not the reader's "interrupted"); new T note: c2.20 ἐκκοπτομένων, Ch. S. P., "cut off", print kept (§ 9 (a)); ἔξω ταραχῆς inside the negated participle. DONE
- **B weak 7** p0547.35, .43: "thy inhumanity" → "the inhumanity", "thy dear inhumanity" → "the dear inhumanity". DONE
- Heb 4:15 «» dropped (above); S tags (SBLGNT) on n.19, 21, 33.
- Renumbered (old → new): 36→17, 17–26→18–27, 37→28, 27–31→29–33, new (Heb 3:13)→34, 32→35, new (ἐγκοπτομένων)→36, 33–35→37–39. OCR p0549.04 → n.28.

### ep-005
- **B weak 8** p0552.16–17: "all the things of the oracles about God that seem to the many to be tales of portents". DONE
- **B weak 9** p0552.35: "the things on the outside of it". DONE
- **B weak 10** p0553.17–18 μεθύοντα: "having drunk, and being drunk". DONE
- **B note 8 (ii)** OCR p0553.35 (two rows; reading Θεοειδῆ as checked/), p0553.38, p0553.40 brought to checked/. DONE
- B weak 11: DECLINED (above). Notes: 24, in order; none renumbered.

### ep-006
- **B weak 12 / ruling 8** p0555.07–08 ἀποπληροῦσα: "fulfilling their imperfection and want" → **"making up their imperfection and want"**, new T note: § 14's "fulfil" (of a thing) would say the food completes the imperfection; "fill up" is ἀναπίμπλημι, which stands in this very letter (p0557.03, .05). ⚑ For a § 26 row: ἀποπληρόω of a lack "make up".
- **B gloss 3 / ruling 7** p0556.03–04 δυνατήν: "powerful" → "able" (§ 18 by sense); new T note. DONE
- **B gloss 4 / ruling 7** p0556.41 ἐν τῇ βασιλείᾳ τοῦ Θεοῦ is the phrase "kingdom of God": "kingdom" stands; T note in n.11 (cf. Luke 13:29; 14:15, SBLGNT; § 20). DONE
- **B weak 13** p0555.39–40 ἔχων with adverbs: "ever holding" → "ever being in the same respects and in the same way". DONE
- **B weak 14** p0556.37: "God is at once drunk with, and has stood out of, all things whatever are good". DONE
- **B weak 15** p0557.05–08: the cleft and the finite verbs removed, the genitive participles kept, ἐπιρρέω intransitive: "of this gladdening, indeed, Jesus making them recline, and serving, and giving as a gift the everlasting repose, and apportioning the fulfilment of the beautiful things and at once flowing in." (participles, not the reader's "this gladdening being Jesus's"); n.14 adjusted. DONE
- **B weak 17** p0557.11 "his waking" → "the waking". DONE
- **B note 8 (i)** OCR p0555.19, p0556.11 kind `print`. DONE
- Heb 12:23 «» dropped (above).
- Renumbered (old → new): new (ἀποπληροῦσα)→3, 3–7→4–8, new (δυνατήν)→9, 8–17→10–19. OCR cross-references updated (ἐφιεμένην → n.4, μένων → n.7, ἀγαθότητα → n.11, εὐφραίνειν → n.16, ὑμῶν → n.18).

### ep-007
- **B weak 16 / ruling 8** p0560.04–05 ἐκ Θεοῦ with προεγνωσμένα, before the plate's comma: "having both learned from God and saying the things foreknown for thee" → **"having both learned and saying the things foreknown for thee from God"**; T line in n.9. DONE
- **B weak 17** p0559.14 "according to their worth" → "according to worth". DONE
- **B note 6** n.10 and OCR p0560.03 «ὕστερον» → "…"; **B note 8** OCR p0560.03 kind `print`, p0559.34 brought to checked/ (ἀφεμένους). DONE
- **B note 7** renumbered: 10 ↔ 9 (OCR p0560.03 → n.9). DONE
- λίαν p0559.12 "greatly loved" → "exceedingly loved" (n.2).
- (B weak 17's ep-006 half is under ep-006.)

## (iv) The four checks (scripted; scripts in the scratchpad)

**1. Negation words in the prose** (not/no/nor/neither/never/none/nothing/nowhere/nobody/cannot/n't; bodies only), before → after:
ep-001 27 → 27 · ep-002 18 → 18 · ep-003 52 → 52 · ep-004 43 → 43 · ep-005 11 → 11 · ep-006 9 → 9 · ep-007 4 → 4.
The only change in kind: ep-003 one "not" → "no", p0545.37 οὐ μὴ ἅψονται "shall not touch" → "shall by no means touch" (one οὐ μή, one negation; A weak 15). Recast negation sites keep their Greek and count: ep-001 p0533.13 ἀλλὰ μή "but not"; p0533.20 καθόλου μή "not … at all"; p0537.12 comma only; ep-004 p0548.32 οὐκ ἤρεσκον "did not please" (subject changed, polarity not); p0549.03 οὐ πάντως "do not altogether"; p0549.45 οὐδὲ … παραπολαύσας "not having enjoyed even" (comma only). **No negation added or dropped against the Greek; none flipped.**

**2. Note markers** 1…n in text order, each defined once, defs in order, every cross-reference ("note N", "n. N") resolving and pointing at the right note (read): ep-001 23 · ep-002 24 · ep-003 58 · ep-004 39 · ep-005 24 · ep-006 19 · ep-007 10. **All OK.**

**3. «» remaining, each verbatim** (Greek found in checked/ AND a contiguous substring of the source after removing accents, case and punctuation; movable ν ignored):
- ep-001 «Thy knowledge was made wonderful from me, it was made strong, I can by no means come to it» = Ἐθαυμαστώθη … πρὸς αὐτήν, Ps 138:6 Swete ✓
- ep-002 «the creation beside him who created» = τῇ κτίσει παρὰ τὸν κτίσαντα, Rom 1:25 SBLGNT ✓
- ep-003 «is kind toward the ungrateful» = χρηστός ἐστιν ἐπὶ τοὺς ἀχαρίστους, Luke 6:35 SBLGNT ✓; note n.19 «calls together the friends» = συγκαλεῖ τοὺς φίλους, Luke 15:6 SBLGNT ✓
- ep-004 «Heaven was amazed at this» = Ἐξέστη ὁ οὐρανὸς ἐπὶ τούτῳ, Jer 2:12 Swete ✓ · «He will not strive nor cry out» = Οὐκ ἐρίσει οὐδὲ κραυγάσει, Matt 12:19 SBLGNT ✓ · «he himself is the propitiation for our sins» = αὐτὸς ἱλασμός ἐστι …, 1 John 2:2 SBLGNT ✓ · «the straight ways of the Lord» = τὰς ὁδοὺς Κυρίου τὰς εὐθείας, Acts 13:10 SBLGNT ✓
- ep-005, ep-006, ep-007: none. No «» left outside Scripture. **8 of 8 verbatim; every dropped quotation fails the same test** (14 pieces run).

**4. Column anchors** against the scaffold page headers: ep-001 1065 1068 1069 1072 1073 1076 1077 · ep-002 1077 1080 1081 · ep-003 1084 1085 1088 1089 **1092** (added) · ep-004 1093 1096 1097 1100 · ep-005 1104 1105 1108 · ep-006 1109 1112 1113 · ep-007 1117 1120. **All present, in order.**

## (v) For the coordinator
1. ep-004 p0549.35: "as long as it is Today", not the ruling's "is called Today" (no καλεῖται in the Greek); S note gives Hebrews' verb.
2. Heb 4:15 (ep-004) and Heb 12:23 (ep-006) lost their «», which both readers had passed (γάρ dropped; case changed): ruling 3 read strictly.
3. GLOSSARY rows to write (§ 26): ἀποπληρόω of a lack "make up"; ὑπεριδρυμένος at ep-001 "established above, above mind"; καταστροφή "ruin"; λίαν "exceedingly" (σφόδρα "very"); ὥρα + infinitive "it is time"; χῶρος "region" (ep-004); δυνατός of knowledge "able"; μίμημα / μίμησις still one English (A weak 2, declined).
4. CARD line 46 «οὐχ ἁπλῶς is "not idly"» still stands in the CARD (A note 12); ruling 7 supersedes it; the CARD is not in my files.
5. ep-003 p0545.04 now typed `print` with the other (b) sites, beyond B's four.
