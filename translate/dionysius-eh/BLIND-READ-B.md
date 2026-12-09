# Ecclesiastical Hierarchy: blind read B (eh-008 to eh-013)

Reader B, blind. This covers the rest of ch. 4 and chs. 5–7, about 7,800 Greek words. The method and classes follow `translate/dionysius-ch/BLIND-READ-B.md`.

**Sources:**
- Greek: `raw/kraken/dionysius-eh/checked/p-0NNN.txt` with `verify/GREEK-PATCHES.tsv` applied, read line by line against the scaffold.
- English: `eh-0NN.en.md`.
- Variants: `notes/result-1.jsonl`.
- Rules: `dionysius/CARD.md`, `dionysius/GLOSSARY.md` (§§ 1–15), and `translation-style.md` (Pattern 8, Pattern 17 and the negation rule).
- Scripture: Swete, `~/wpb/data/swete-corrected/`, with Swete's numbering.

**Not read:** `PLATE-FIXES.md`, `HARMONISE.md`, `IMAGE-CHECK-FINDINGS.md`, the stint reports, or any published English Dionysius. `IMAGE-CHECK.tsv` was opened only to confirm a plate reading at a named tag, as the CH precedent allows.

**Classes:**
- **err:** a mistranslation or a breach of a binding rule. It must be fixed.
- **weak:** defensible but wrong in kind, such as a glossary slip, a stilted phrase, a silent departure or a missing T note. It should be fixed.
- **note:** an observation, a suggestion, or a defect in the apparatus or tables.

## Summary

| chunk | cols | Greek span | negations | err | weak | note |
|---|---|---|---|---|---|---|
| eh-008 | 480–485 | p-0240:1 – p-0243:23 (end ch. 4) | 4 / 4 | 0 | 5 | 13 |
| eh-009 | 500–509 | p-0250:26 – p-0255:7 (ch. 5 I–III.7) | 9 / 9 | 0 | 4 | 13 |
| eh-010 | 509–516 | p-0255:8 – p-0258:28 (ch. 5 III.8 to end) | 10 / 10 | 1 | 4 | 2 |
| eh-011 | 529–537 | p-0265:37 – p-0269:36 (ch. 6 III) | 21 / 21 | 0 | 5 | 3 |
| eh-012 | 552–560 | p-0276:34 – p-0280:44 (ch. 7 I–III.6) | 23 / 23 | 0 | 3 | 8 |
| eh-013 | 561–569 | p-0281:1 – p-0285:5 (ch. 7 III.7 to end) | 27 / 27 | 0 | 6 | 9 |
| **total** | | | **94 / 94** | **1** | **27** | **48** |

**Negations.** There are 94 in the Greek and all 94 are in the English. Each stands in its place, none has its polarity flipped, and none has been added. Particles that only look negative are not counted: ἀλλὰ μήν, καὶ μήν, εἰ μήν, and privative compounds such as ἀμύητος, ἀνεπιστήμων and ἀτέλεστος. One variant carrying a negation is correctly left out of the English: c5.19 μὴ ἐλθοῦσαι at p0278.26.

**Pattern 17.**
- The closing address to Timothy (eh-013, p0283.32 to the end) holds to the rule. Every singular takes thou, thee or thy: "thou shalt be led up", "as thou sayest", "thy hierarchic understanding", "for thee too … as thou usest", "thou too to me", "thou mayest be able", "laid up in thee". Imperatives (Μέμνησο, Μετάδος, δεῖξον) correctly take no pronoun. The quoted plurals take "you": Jas 4:3, John 20:23 and Luke 10:16.
- Elsewhere the rule breaks four times. The plural is given as "ye" at eh-010 p0256.39–40, twice (the **err** below). A plural imperative is given as "Praise ye" at eh-008 p0243.17, and a singular imperative is given as "consider thou" at eh-011 p0268.19. In both of those the pronoun has no Greek word behind it (weak).

**The checks the brief named:**
- **Orders.**
  - The ch. 5 orders match the triad exactly: hierarch, perfective, perfects; priest, illuminative, illuminates; minister, purgative, purges.
  - The ch. 6 lay orders mirror them: the purged correspond to the ministers, the contemplative people to the priests, and the perfected monks to the hierarchs.
  - In the ch. 6 summary, τελεστική is rendered "perfecting", against ch. 5's τελειωτική "perfective". The Greek differs, so the difference in English is right.
- **Ritual acts.** In II (Μυστήριον) and III (Θεωρία), each act has the same English in both sections throughout chs. 4–7:
  - the bending of the knee, the laying-on of the hand, the oracles on the head, the seal, the proclamation and the kiss (ch. 5);
  - the renunciation, the cross-shaped seal and the shearing (ch. 6);
  - the prayer, the kiss given by the hierarch and then by all, the oil poured, and the body laid "in an honoured house" with bodies "of the same order" (ch. 7).
- **ἀδικοῦντες at p0277.31.** § 9 is correctly applied. The printed ἀδοκοῦντες is not a word and construes with nothing. Migne's variant c5.22 «lege ἀδικοῦντες, codicibus consentientibus» is followed, and note 6 gives its number. The only defect at this site is in the English around it (eh-012, weak 1).

---

## 1. Sense and construction

**ERR 1. eh-010, p0256.39–40** (Pattern 17)
- Greek: ἣν ἠκούσατέ μου … ὑμεῖς δὲ βαπτισθήσεσθε ἐν Πνεύματι ἁγίῳ
- English: "which ye have heard of me, that ye shall be baptised in the Holy Spirit"
- Fault: the verbs are second person plural. Pattern 17 rules that the plural is "you" in modern form. "Ye" is neither of the two ruled forms, and a reader of this translation is taught that thou/thee marks the singular. The archaic plural blurs that signal.
- Proposed: "which you have heard of me, that you shall be baptised in the Holy Spirit".
- Search the whole of EH for "ye" and treat it the same way (see eh-008 p0243.17 below).

**weak. eh-008, p0242.36–39**
- Greek: … καὶ τοῦ θείου θυσιαστηρίου τὴν ἱερὰν τελείωσιν … τελεῖ
- English: "celebrates the sacred perfection of the divine altar also with the all-revered pourings"
- Fault: the καί belongs to the altar (the altar too is perfected with the ointment, like the font). Placed after "altar", "also with" attaches it to the pourings instead.
- Proposed: "celebrates the sacred perfection of the divine altar too with the all-revered pourings".

**weak. eh-008, p0243.14**
- Greek: τελεῖν … τὰ τελούμενα
- English: "the perfecting and sanctifying, in the way of divine work, of all that is being perfected"
- Fault: here τὰ τελούμενα means the rites, a thing object. At p0243.01 and p0243.05, in the same paragraph, the same words are rendered "what is celebrated". § 12 rules thing object = "accomplish", and τελεῖσθαι of a rite = "celebrated". "Being perfected" is § 13's English for οἱ τελούμενοι, persons.
- Proposed: "of all that is celebrated".

**weak. eh-009, p0251.10**
- Greek: καὶ εἰς, ὡς ἐφικτόν, θεομίμητον ἕξιν
- English: the English marks the phrase [?], and note 6 says εἰς has "nothing to govern".
- Fault: the plate's commas set off ὡς ἐφικτόν as a parenthesis, so εἰς governs θεομίμητον ἕξιν. The phrase construes and the [?] is unnecessary.
- Proposed: "… even unto a God-imitating habit, as far as attainable". Drop the [?] and correct note 6.

**weak. eh-012, p0277.31–32**
- Greek: ἀδικοῦντες, οἶμαι, τὸ ἐπ᾿ αὐτοῖς τοὺς συμπονήσαντας
- English: "wronging, I think, in their case, those that laboured together with the divine souls"
- Fault: τὸ ἐπ᾿ αὐτοῖς is the idiom "as far as lies in them". It qualifies the wronging and does not point to the souls. "In their case" makes the souls the ones affected.
- Proposed: "wronging, as far as lies in them, I think, those that laboured together with the divine souls".

**weak. eh-013, p0281.36**
- Greek: ἀποτεύξεται δι᾿ ἑαυτὸν τῆς ἀνεπιστήμονος αἰτήσεως
- English: "he will fail, through himself, of his request without science"
- Fault: διά with the accusative gives a cause ("because of"), not an agent or means. "Through himself" reads as the genitive.
- Proposed: "he will fail, because of himself, of his request without science".

**weak. eh-010, p0257.39–42**
- English: "and of the true and God-delivered science … will not only be irradiated …"
- Fault: the genitive is set first and the verb comes only after a long delay. The English does not construe on first reading.
- Proposed: "and will not only be irradiated with the true and God-delivered science of all the hierarchic sacred words and sacred works, but will also impart it …".

**weak (Pattern 8). eh-010, p0257.07**
- Greek: the plate prints δῶρον. ὑποδηλοῦν with a full stop.
- English: the English joins the two with a comma.
- Fault: Pattern 8 forbids removing or supplying a mark without a T note. eh-009 p0252.30 has the converse fault: a full stop supplied, also without a note.
- Proposed: keep the plate's stop, or give a T note at each of the two sites.

## 2. Negations

All 94 are present and in order, with the polarity kept and nothing added.

| chunk | count | tags |
|---|---|---|
| eh-008 | 4 | p0240.18 μὴ ὡσαύτως · p0241.06 οὐκ ἀριθμόν · p0242.01 οὐκ ἠγνόηκε · p0243.20 οὐκ ἀνάρμοστον |
| eh-009 | 9 | p0251.27 · p0252.33 Ἢ οὐχί · p0253.25 οὔ ποτε · p0253.26 οὐδέ · p0253.27 μή · p0253.29 οὐδέ, μή · p0254.33 οὐ … μόνον · p0254.37 μηδέ |
| eh-010 | 10 | p0255.37 · p0255.39 · p0256.19 · p0256.23 · p0256.29 · p0256.38 · p0257.04 οὐκ εὐαγῶς · p0257.09 οὐκ αὐτοκινήτως · p0257.41 · p0258.18 |
| eh-011 | 21 | p0266.12 οὔπω … p0269.31 τὸ μὴ ταὐτάς (full list in the working file) |
| eh-012 | 23 | p0276.40 … p0280.22–23 οὐκ εἶδεν, οὐκ ἤκουσεν, οὐκ ἀνέβη |
| eh-013 | 27 | p0281.03 μήτιγε ("not to speak of") · p0281.34–35 μὴ ἱεράς, εἰ μή · p0281.46 οὐδείς · p0282.06 Οὐ … ποτέ ("would never") · p0282.08 μή · p0282.09 οὐκ ἐπεύχεται · p0282.10 οὐ μόνον · p0282.12 μή · p0282.14 οὐκ ἀπεικότως · p0282.15 οὐ λαμβάνετε · p0282.22 οὐχ ὡς · p0282.39 οὐκ αὐτοκινήτως, οὐδέ · p0283.32–33 οὐ θεμιτόν, οὐδέ · p0283.41 οὔπω · p0283.45 μὴ δυναμένους · p0283.46 μὴ νοοῦσιν · p0284.03 μὴ χαλεπαίνειν · p0284.07 οὐκ … πάντα ("not all") · p0284.28 οὐχ · p0284.30 οὐδὲ γάρ · p0284.36 Οὐδέν · p0284.41 μηδέ · p0284.42 εἰ μή ("except") · p0284.48 οὐ ταῦτα μόνον |

Points checked at sites the brief singled out:
- At p0277.39, ἀλλ᾿ οὐκ ἀποπεσεῖται τίς ποτε is rendered with "none … ever", and the polarity is right.
- At p0279.02–03, the Isaiah quotation ἐὰν μὴ πιστεύσητε, οὐδὲ μὴ συνῆτε keeps both negatives.
- At p0279.31, οὐδέν, οὐ μικρόν, οὐ μέγα keeps all three.

## 3. Glossary compliance

**weak. eh-009, p0252.38**
- Greek: θεουργικάς
- English: "the divine-working rays"
- Fault: § 11 rules θεουργικός = "of the divine works", and p0251.15 uses that. "Divine-working" is the ruled English for θεουργός, at p0251.18.
- Proposed: "the rays of the divine works".

**weak. eh-010, p0258.11**
- Greek: σωστικήν
- English: "the salvific enrolment of the priests".
- Fault: § 15 gives "salvific" to σωτηριώδης. σωστικός has no row of its own, so two Greek words share one English.
- Proposed: give σωστικός its own row, for example "saving".

**weak. eh-010, p0257.18**
- Greek: ταῖς ὁμοταγέσι καὶ ἱερωτάταις τάξεσιν
- English: "it is yearned for by the orders of the same order and most sacred"
- Fault: the stilted order is left over from harmonising. The ruled word ὁμοταγής "of the same order" is kept, but the phrase does not read.
- Proposed: "by the most sacred orders, those of the same order with it".

**weak. eh-011, p0269.28**
- Greek: τελειουσῶν
- English: "and perfect them in the most …"
- Fault: § 11 rules τελειόω = "make perfect", and eh-010 keeps it. "Perfect" is § 12's English for τελέω.
- Proposed: "and make them perfect in the most …".

**weak. eh-011, p0268.47**
- Greek: εὐθετουμένη
- English: "set in good order sacredly"
- Fault: eh-008 p0241.22 renders the same participle "set aright", and "good order" is § 11's English for εὐταξία.
- Proposed: "set aright sacredly".

**weak. eh-012, p0277.38**
- Greek: ἀλλοιωτῷ
- English: "foods proper to a changeable life"
- Fault: this is the root of § 15's ἀναλλοίωτος "unalterable". Rendering the positive form as "changeable" splits the family.
- Proposed: "an alterable life".

**weak. eh-013, πάντως ×4 against ὁλικῶς**
- Sites:
  - p0281.21 ὠφεληθήσεται πάντως "will be benefited wholly"
  - p0282.05 πάντως ἔσται "will wholly be"
  - p0282.17 πάντως δωρηθησόμενα "will wholly be given"
  - p0284.50 πάντως ἐλλάμψει "will wholly irradiate"
- Against: p0284.35 ὁλικῶς ἀποτάξασθαι "to renounce wholly".
- Fault: two words share one English. ὁλικός is ruled "whole" (GLOSSARY l. 261), so "wholly" belongs to ὁλικῶς. In this chunk πάντως means "assuredly" (the hierarch is certain of the promises) and not "entirely", so "will wholly be given" misleads. Neither the GLOSSARY nor the CARD has a row for πάντως.
- Proposed: πάντως = "assuredly" in all four places, and add a row.

**weak (Pattern 17). eh-008, p0243.17**
- Greek: Αἰνεῖτε
- English: "Praise ye the Lord"
- Fault: "ye" has no Greek word behind it, and it is the form Pattern 17 excludes. This is the same class as ERR 1.
- Proposed: "Praise the Lord".

**weak (Pattern 17). eh-011, p0268.19**
- Greek: ἐννόησον
- English: "consider thou"
- Fault: "thou" has no Greek word behind it. eh-008 renders ἐννόησον without a pronoun at p0241.17 and p0242.36.
- Proposed: "consider".

**Notes on the glossary:**
- eh-008 διειδέστατον "most translucent" (p0240.15) and eh-009 διειδεστέρων "more translucent" (p0252.39) sit against § 11's διαύγεια "translucence". Consider "most transparent".
- eh-008 ἀμετάστατον "unchanging" (p0240.33) sits close to § 15's ἀπαράλλακτος "unchanged".
- eh-008 ἀπειροπρόσωπον "countless-facedness": CH renders ἄπειρος "infinite".
- eh-008 ἀναγωγικά "are leading-up" (p0241.08): better "such as lead up".
- eh-008 εὐπαθῶς "delightedly": CH has εὐπάθεια "well-being".
- eh-009 συμπεφορημένον "confused" (p0250.36) collides with ἀσύγχυτος "unconfused" (p0254.43, p0255.03). Consider "jumbled".
- eh-009 φανάς "bright" (p0254.17): a third English for φανός. It is kept in eh-013 (φανοτάτη "brightest", φανότερα "brighter").
- eh-009 τὸ σκοτεινόν "darkness" (p0254.13): σκότος is "darkness", so σκοτεινός should be "the dark".
- eh-011 διαπλαττομένης "fashioned" (p0266.05) against eh-008 διάπλασις "moulding" (p0241.11): one family, two English words.
- eh-011 ἀμέτοχος "has no share" (p0268.44): "share" is μετοχή's English. Better "without part in".
- eh-012 Οὐκ ἀπεικότως "not unfittingly" (p0279.42) borrows ἀνάρμοστος's English ("unfitting" p0277.26; "not unfitting" eh-008 p0243.20). eh-013 p0282.14 repeats it.
- eh-012 φθοροποιούς "corruption-making" (p0278.01) against eh-008 φθοροποιοῦ "corrupting" (p0242.25).
- eh-012 ἀπορραπίσαντες "struck away" (p0278.01) against eh-010 ἀπορραπιζούσης "beating off" (p0256.05).
- eh-013 ἐκφαντορικός ἐστι … τῶν θεαρχικῶν δικαιωμάτων "is manifesting … of the thearchic statutes" (p0281.39): the ruled word (GLOSSARY l. 235) is kept, but adjective + genitive will not stand as "manifesting of". Consider "is manifesting [the declarer] of".
- eh-013 confirmed rows:
  - ὄψις "vision" (§ 14), and note 3 is true.
  - θέαμα "sights" (§ 2), and note 21 is true.
  - ἀντιδίδοται "recompensed" and ἀντιδόσεις "recompenses" (§ 15).
  - ἐπιγνωμοσύνη "acknowledgement" (§ 15).
  - ὁμοταγῶν "of the same order" (§ 15).
  - ἀμοιβαίας "requiting" (§ 15 family).
  - ἐναγοῦς "accursed" (§ 15).
  - παναγεστάτου "most all-revered" (§ 14). It is correct, though heavy.
  - τελεσθείς: τελέσας αὐτήν "having accomplished it" (§ 12, thing object).
  - τελειωθέντα "been made perfect" (§ 11).
  - τελουμένῳ "the one being perfected" (§ 13).
  - τελουμένων "what is celebrated" (§ 12).
  - μύρον "ointment" (§ 13).
  - ἀποταγάς "renunciations" (§ 13).
  - ἀνάδοχος "sponsor" (§ 13).
  - τελεῖν ὑπ᾿ αὐτῷ "be ranked under" (§ 15).
  - ἀποτελεσθείς / ἀποτελούμενα "rendered" (§ 14).

## 4. Omissions and additions

**weak. eh-013, p0282.01–02**
- Greek: καὶ τὰς ἑτέρων δωρεὰς ὡς οἰκείας ἐξαιτῶν χάριτας
- English: "and begging the graces for others as his own"
- Fault: δωρεάς, the object, is dropped. The construction is also changed: ἑτέρων is the possessor of the gifts ("the gifts of others"), and οἰκείας … χάριτας is the predicate ("as his own graces").
- Proposed: "and begging the gifts of others as his own graces".

**weak. eh-009, p0251.32–33**
- English: "Moses the first initiator and leader"
- Fault: the card bars repeating a noun for clarity, and the Greek does not repeat Μωσῆς. The English has "by Moses into that holy tabernacle, Moses the first initiator".
- Proposed: "by Moses, the first initiator and leader …, into that holy tabernacle".

**Notes on omissions and additions:**
- eh-009 μᾶλλον … συγγενέστερα (p0252.34): a double comparative, with μᾶλλον unrendered.
- eh-010 p0257.14 ἀλλὰ καὶ αὐτός "and the hierarch himself": καί is dropped. Better "and even the hierarch himself".
- eh-012 p0280.39–40 "beyond his worth and requiting the life here" is ambiguous, because ἀμοιβαίαν goes with the lot. Better "beyond the lot of his worth, the one requiting the life here".
- eh-012 p0278.23 κατὰ θεσμὸν ἱερῶν: ἱερῶν is a genitive noun. Better "according to the ordinance of sacred things".
- eh-013 p0283.33 τὸ μυστικὸν αὐτῶν "their mystical sense": "sense" has no Greek word behind it. Better "what is mystical in them".
- eh-013 p0284.21–23 "that the natural parents of the child brought to hand over the child" is a garden path: "brought" is read with "to hand over". Better "that the natural parents of the child who is brought hand the child over …".
- eh-013 p0284.37 κατὰ θείαν … ἀναγωγήν "in divine leading-up": κατά means "according to". Better "according to a divine leading-up".
- eh-013 p0283.46 τοῖς μὴ νοοῦσιν "to those who do not think": νοέω here means "understand".

## 5. Notes (T and S): claims checked

**weak. eh-009, p0251.50–51 (§ 9)**
- Greek: ἑκάστη τῶν τριῶν … διαιρέσεως
- English: "And each of the three divisions of the hierarchy on our level"
- Fault: the print construes ("each of the three [orders] of the division"). The English silently follows Migne's variant 52 «lege διαιρέσεων». § 9 says to translate the print where it construes and at most mention the variant in a T note.
- Proposed: "each of the three of the division …", with a T note giving variant 52. Alternatively, keep the English and add a T note that gives the number and argues that the print fails.

**weak. eh-013, p0284.06, note 18 (§ 9)**
- Greek: ποοτιθέντα (print), against variant c5.90 προστιθέντα (M. S. D. Sar.)
- English: "setting forth", which follows the unprinted προτιθέντα.
- Fault: the print fails here, and § 9 then says to follow a variant that works and give its number. προστιθέντα works: "adding this too", which fits καὶ τοῦτο well. The English instead adopts a conjecture. The note's claim that the apparatus "implies" προτιθέντα is an inference, not something the apparatus states.
- Proposed: follow variant 90, "adding this too according to sacred ordinance", with the number. Alternatively, keep "setting forth", but have the note say plainly that the reading is an editor's correction of a one-letter misprint and that variant 90 was set aside.

**weak. eh-013, p0282.48 (missing T note)**
- Greek: εἰς τὰς τῆς εἰρημένης εὐχῆς ἀκόλουθα
- English: "what follows the said prayer"
- Fault: τάς (feminine) does not agree with ἀκόλουθα (neuter). The English silently reads τά, with no T note and no OCR-table row. Variant c5.80 ἐν τῇ ἀκολουθίᾳ (M.) shows the place is unsettled.
- Proposed: a T note: "The plate prints τὰς … ἀκόλουθα; the English reads τὰ. Migne's variant c5.80: ἐν τῇ ἀκολουθίᾳ (M.)."

**weak. eh-013, note 10 (false citation)**
- Note 10 says ἀφοριστικός, ἀφορίζω and ἀφορισμός ("of setting apart", "set apart", "setting-apart") are ruled in "GLOSSARY § 13". Neither GLOSSARY.md nor CARD.md has any ἀφορισ- row.
- Proposed: add the row to § 13, or cut the citation from the note.

**weak. eh-008: print rows with no T note**
- p0242.01 τι → τόν.
- p0242.02 κατεληλυνότα.
- p0242.38 τελεῶν → τελετῶν. This last is Migne's variant 33 «τελετῶν θεσμοθεσία lege», a § 9 case of the second kind, so the T note must give the number.
- Proposed: one T note each, as the card requires.

**weak. eh-011, p0268.05**
- The print row φμοῦ → ὁμοῦ has no T note.

**weak. eh-012, p0276.38**
- The print row γκαῖον → ἀναγκαῖον ("necessary") has no T note.

**weak. eh-008, p0243.04**
- Greek: ἐπ᾿ αὐτῶν
- English: "upon them"
- Fault: "upon them" has no referent. Migne's variant 40, ἐπ᾿ αὐτῷ (P. S. Ch. D.) supplies one. The print construes grammatically, so it may be kept, but a T note with the number is wanted.

**weak. eh-011, note 1**
- The note says Migne prints no variant for ἀποπληρώσεις. That is true at p0265.40. But Migne's variant 69, ἀποκληρώσεις, at the end of ch. 5 (p0255.05) is the evidence that the two words alternate in the tradition, and the note should cite it. eh-009 is silent on the same variant.

**Notes on the notes:**
- eh-008 note 4: "Isaiah's six" pinions. Swete Isa 6:2 has πτέρυγες; πτερόν is Dionysius's word.
- eh-008 note 16: Αἰνεῖτε τὸν κύριον opens Pss 116, **146** and 148 in Swete. 146 is missing from the note.
- eh-008 note 13: it is true against the plate (IMAGE-CHECK row 314), but checked/p-0243 line 1 lacks the ")". The defect is in checked/ (§ 6).
- eh-008: the "call 99" after τι at p0242.01 is not in result-1, where cycle 4 runs 26–37 on that page. The glyph is not a call in sequence.
- eh-008: variants 22 (ἀεικίνητον), 26 (ἑαυτοῦ) and 36 (θεουργία) each deserve a line.
- eh-009 note 7, σοφοποιούντων: the print construes, but "the thearchy that is self-perfect and of the divine minds that make wise" is hard going. Variant 47 deserves a mention.
- eh-009 p0253.43, τελουμένους ὑπὸ τῇ … τάξει: the English is right, because μετ᾿ αὐτῆς ties ὑπό to the priestly order. Even so, a T note should say why § 15's "be ranked under" is not applied.
- eh-011 note 11: "eleven lines on" is wrong. p0268.24 to p0268.39 is fifteen lines, and the matter is an OCR fact that belongs in the table.
- eh-012 notes:
  - note 5 (variant 20) ✓
  - note 6 (variant 22) ✓ (the Hesychius claim cannot be checked on disk)
  - note 15 (variant 45) ✓
  - note 18: μακάρισται → μακαρισταί, c5.51 «mox lege» ✓, and the c5.24 claim ✓
  - note 19: αὐτῶν is kept and c5.52 «αἰτῶν lege» is noted ✓. The print construes, so § 9 is applied correctly.
- eh-013 notes:
  - note 4 (c5.63 θείοις, S. P.) ✓
  - note 16 (ἁγι-|στείαις, c5.87) ✓
  - note 5 ✓
  - note 20 ✓
  - note 21: col. 369 and the address «Τῷ συμπρεσβυτέρῳ Τιμοθέῳ» at p0185.11 ✓
  - note 6 could add variant c5.65 «Θεοῦ non est in M. et Sc.»: in those copies the text is word for word Malachi's.

**Scripture against Swete:**

| ref | chunk | result |
|---|---|---|
| Isa 6:2–4 | eh-008 | ✓. Quotation exact; ἐκέκραγον ✓. |
| Ps 116, 146, 148 (Αἰνεῖτε) | eh-008 | ✓. Note 16 omits 146. |
| Ex 25:40 | eh-009 | ✓ exact |
| Ps 109:4 | eh-010 | ✓. Note 8 true. |
| Ex 28:1 | eh-010 | ✓ |
| Lev 8:1–13 | eh-010 | ✓. "Cf." is apt: Moses brings Aaron and his sons, washes them and pours the oil of anointing (8:6, 8:12). |
| Isa 7:9 | eh-012 | ✓. Note 12 quotes it exactly. |
| Ps 114:9 ἐν χώρᾳ ζώντων | eh-012 | ✓ |
| Isa 35:10 | eh-012 | ✓. The same words are at 51:11. |
| Isa 64:4 | eh-012 | ✓ as "cf.": loose. |
| Gen 7:16 | eh-012 | ✓. ἔκλεισεν Κύριος ὁ θεὸς τὴν κιβωτὸν ἔξωθεν αὐτοῦ is exact. |
| 1 Kgdms 15:35–16:1 | eh-013 | ✓. Samuel mourns Saul, and the Lord has set Saul at nought. |
| Jer 7:16; 11:14 | eh-013 | ✓. μὴ προσεύχου περὶ τοῦ λαοῦ τούτου in both. |
| Mal 2:7 | eh-013 | ✓. ἄγγελος Κυρίου Παντοκράτορός ἐστιν. The plate adds Θεοῦ, as note 6 says. |

Unverified on disk:
- Job (not in the Swete set): Job 14:4 in eh-013 note 7; LXX Job 12:14 as a closer parallel to eh-012 note 20.
- All NT references:
  - Heb 2:11, 5:4–6, 8:5, 5:13
  - John 17:19, 20:22–23
  - Rom 5:2, 6:3–4
  - Phil 2:8
  - Eph 2:18
  - Gal 4:1–3
  - Matt 5:17, 16:16–19, 19:28
  - Col 1:12
  - Acts 1:4–5, 1:15–26, 11:16
  - 1 Cor 2:9, 6:15
  - 2 Cor 5:10
  - Luke 10:16, 16:22–23, 20:35–36
  - Jas 4:3

## 6. OCR tables against checked/

- **eh-008:** the checked/p-0243 line 1 text lacks the ")" after ἁγιάζεται, which the plate prints (IMAGE-CHECK row 314). The table is right, and checked/ needs the mark.
- **eh-009:** row p0251.03 "Ἱερὰ → ἱερὰ, ocr". checked/ still prints the capital, so either the row was never applied to checked/ or the row is wrong.
- **eh-011:** note 11's line distance is wrong (§ 5).
- **eh-013:**
  - Rows p0284.46 and p0284.52 "ᾧ → ὦ, ocr": checked/p-0284 keeps ᾧ at both places. If the plate prints ᾧ, the kind is "print" and a T note is owed. If it prints ὦ, then checked/ is defective.
  - Row p0282.01 ἐ̔τέρων → ἑτέρων: checked/ still carries the garbled breathing.
  - Row p0283.02: the reading column gives "ἄπασι" with a smooth breathing. The form is ἅπασι, which is also what checked/ has.
  - All other eh-013 rows agree with checked/ as patched.
- **eh-008 to eh-012:** the other rows were spot-checked line by line and no further disagreements were found.

## 7. Glossary and card defects

1. **§§ 14–15 bind renderings "as listed" in the stint reports**, and a blind reader is forbidden to read those. The rows should carry their English in GLOSSARY.md itself. Otherwise a blind read cannot test them.
2. **No row for:**
   - πάντως: eh-013 renders it "wholly", which collides with ὁλικῶς. Proposed "assuredly".
   - The ἀφορισ- family: eh-013 note 10 cites a § 13 row that does not exist.
   - σωστικός: it collides with σωτηριώδης "salvific".
   - διειδής: it collides with διαύγεια "translucence".
   - ἀλλοιωτός: it should follow ἀναλλοίωτος.
   - ἀμετάστατος: it sits close to ἀπαράλλακτος.
   - εὐθετέω: it is "set aright" in eh-008 and "set in good order" in eh-011.
   - ἀμέτοχος.
   - συμφορέω / συμπεφορημένος: against ἀσύγχυτος.
   - φανός: it now has three English words across the corpus.
3. **Pattern 17 should say outright** that "ye" is never used, and that imperatives take no pronoun in either number. eh-008 "Praise ye", eh-010 "ye … ye" and eh-011 "consider thou" all come from that gap.
4. **CARD's "print row requires a T note"** is not being enforced across these chunks. There are six print rows without notes (eh-008 ×3, eh-011, eh-012, and the τὰς … ἀκόλουθα site in eh-013). A mechanical check, comparing every table row of kind "print" against the T notes, would catch them.
