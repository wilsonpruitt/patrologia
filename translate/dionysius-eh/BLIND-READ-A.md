# Blind read A: *Ecclesiastical Hierarchy*, eh-001 to eh-007

Reader A, 2026-12-08. Chunks eh-001 to eh-007: EH 1, 2 and 3, and ch. 4 to col. 477 (p-0185:10 to p-0239:48).

**Read against:**
- the checked Greek, `raw/kraken/dionysius-eh/checked/p-0NNN.txt`, with `verify/GREEK-PATCHES.tsv` and `verify/RESTORED-LINES.tsv` applied;
- Migne's variants in `notes/result-1.jsonl`;
- CARD.md, GLOSSARY.md §§ 1–15, and translation-style.md (Pattern 7a, Pattern 17, the negation rule).

**Read blind:** I did not open PLATE-FIXES, HARMONISE, IMAGE-CHECK-FINDINGS, the stint reports, or any published English.

**Scripture:** checked against Swete at `~/wpb/data/swete-corrected/`, using Swete's numbering. Swete on disk has no Numbers, Chronicles, Job or Deuteronomy, and no NT, so references there are marked "unverified on disk".

**Classes:**
- **err**: the English says something the Greek does not say, or a source record is wrong in a way the English depends on.
- **weak**: defensible, but against a ruling or misleading.
- **note**: for the record.

## Summary

| Section | err | weak | note |
|---|---|---|---|
| 1. Sense and construction | 2 | 6 | 4 |
| 2. Negations | 1 | 3 | 0 |
| 3. Glossary compliance | 0 | 29 | 11 |
| 4. Omissions and additions | 0 | 2 | 1 |
| 5. Notes, incl. Scripture | 0 | 6 | 5 |
| 6. OCR tables and checked/ | 1 | 4 | 5 |
| 7. Glossary and card | 0 | 8 | 0 |
| **Total** | **4** | **58** | **26** |

### Negation count

Every negation in the Greek is present in the English, in its order, and with its polarity. No negation has been added.

| Chunk | Negations | Result |
|---|---|---|
| eh-001 | 13 | all carried |
| eh-002 | 13 | all carried |
| eh-003 | 16 | all carried |
| eh-004 | 9 | all carried; scope blurred at p0214.23 (weak, § 2) |
| eh-005 | 20 | all carried; **scope error** at p0218.29 (err, § 2) |
| eh-006 | 15 | all carried |
| eh-007 | 15 | all carried |
| **Total** | **101** | **1 scope err, 1 scope weak** |

Two α-privatives are given an English "not": p0200.10 ἀνοικείων and p0222.21 ἀσύζωοι. The English then carries a "not" with no οὐ/μή behind it. This adds no negation in sense, but it misleads a negation count, so both are listed under § 2.

The lists of negations by chunk are kept in the reader's scratch notes. Each one is given in the sections below where it matters.

### Other checks

- **Pattern 17.** Timothy is "thou / thee / thy" throughout, and second-person singular imperatives are bare. Compliant.
- **Ritual acts.**
  - Ch. 2 II (Μυστήριον) and III (Θεωρία) use the same English for the same acts: standing toward the west, the breathing out and the renunciation, turning to the east, stripping, anointing, the threefold immersion. Ch. 3 II and III do the same.
  - Ch. 4 also agrees: the ointment is "covered round under twelve (sacred) wings" in both II and III.
  - One break. The chant formula of ch. 2 is worded differently in ch. 4 (§ 3, p0237.09).
- **"the Eucharist".** No use without a plate capital was found.
- **"Illumination".** Used as the rite's name throughout, with no stray "enlightenment".
- **§ 9, the three sites that follow a variant.** Two pass and one fails on the note's wording. Details are in § 5 (eh-001 n.11) and § 6 (eh-004 n.12, eh-006 n.13).

---

## 1. Sense and construction

**err 1. eh-003 p0201.12.** The tradition stands *him* naked; the English makes the tradition stand naked.
- Greek: … τὸν προσιόντα … ἀποδύσασα … γυμνὸν καὶ ἀνυπόδετον ἵστησι πρὸς δυσμὰς ἀφορῶντα.
- English: "the tradition …, having stripped him who approaches of …, stands naked and unshod, looking toward the west".
- What is wrong: ἵστησι is transitive here and its object is τὸν προσιόντα. With no object in the English, "stands" turns intransitive and the subject, the tradition, is the one standing naked. This is Pattern 7a, agency mis-bound.
- Proposed: "… stands him naked and unshod, looking toward the west, …".

**err 2. eh-007 p0237.41–43.** "without turning toward" inverts the relation.
- Greek: πρὸς τὴν ὑπερουσίως εὐώδη καὶ νοητὴν εὐπρέπειαν οἱ θεῖοι γραφεῖς τὸ νοερὸν ἑαυτῶν ἀμεταστρέπτως εἰδοποιοῦντες.
- English: "the divine painters, forming their own noetic part without turning toward the superessentially fragrant and intelligible comeliness".
- What is wrong: πρός goes with εἰδοποιοῦντες. The painters form their minds *toward* the comeliness, and ἀμεταστρέπτως means "without turning aside" from it. The English attaches "toward" to "turning", so it says the painters do *not* turn toward the comeliness. That is the opposite of the period's point, which the painter simile has just made: ἀκλινῶς εἰσορᾷ … πρὸς μηδὲν ἄλλο ἀνθελκόμενος.
- Proposed: "forming their own noetic part, without turning aside, toward the superessentially fragrant and intelligible comeliness".

**weak 1. eh-001 p0188.25.**
- Greek: Σεπτότατα δὲ λόγια ταῦτά φαμεν, ὅσα …
- English: "we say that these oracles are most venerable: as many as …"
- What is wrong: the sentence defines which writings are meant. The English turns it into an assertion of their dignity, and "as many as" is left hanging.
- Proposed: "And most venerable oracles we call these: as many as …".

**weak 2. eh-001 p0188.32–33.**
- Greek: εἰς τὸ τῆς ἱερουργίας κοινόν.
- English: "to the sacred work in common".
- What is wrong: τὸ κοινόν is a noun, the common body. "In common" reads as an adverb.
- Proposed: "to the commonalty of the sacred work".

**weak 3. eh-002 p0198.13–15.**
- Greek: … καὶ τὰς χεῖρας ἀπωθοῦντα πρὸς τὴν αὐτὴν ἀπεστραμμένας λῆξιν.
- English: "and thrusting away with his hands turned away".
- What is wrong: τὰς χεῖρας is the object of ἀπωθοῦντα, and ἀπεστραμμένας agrees with τὰς χεῖρας. The English makes the hands an instrument and leaves the thrusting without an object.
- Proposed: "and thrusting out his hands, turned away, toward the same region".

**weak 4. eh-003 p0202.02.**
- Greek: τοῖς μὲν ἀγῶσιν ὡς θείοις … ἐπιβήσεται χαίρων.
- English: "will step upon the contests rejoicing, as divine".
- What is wrong: ὡς θείοις is dative plural and agrees with ἀγῶσιν. Standing after "rejoicing", "as divine" reads as describing the man.
- Proposed: "will step rejoicing upon the contests, as divine ones".

**weak 5. eh-006 p0220.36–37.**
- Greek: ἀρχῆθεν ἀπὸ τῶν θείων ἀγαθῶν ἀνοήτως ἐξολισθήσασαν.
- English: "having from the beginning slid away from the divine goods void of intellection".
- What is wrong: "void of intellection" binds to "goods", so the divine goods become mindless. ἀνοήτως qualifies the sliding.
- Proposed: "having from the beginning slid away, void of intellection, from the divine goods".

**weak 6. eh-006 p0221.42.**
- Greek: ἃς … ἐτελείωσεν.
- English: "which he made perfect".
- What is wrong: here τελειόω takes works as its object. The parallel is § 12's rule for τελέω with a thing as object, but the glossary gives τελειόω no sense for a thing-object, and "made perfect" suggests the works were defective. See § 7.
- Proposed: "which he brought to completion". Leave it to a ruling.

**notes**
- **eh-001, κοινωνέω + genitive + dative.** At p0186.08 it is taken partitively ("only with the sacred among the sacred"). At p0189.18–19 it is taken as an object ("have communion in the things … only with the divine"). The same construction is construed two ways; choose one.
- **eh-002 p0198.49.** λοιπόν "at last" should be "henceforth", as at p0198.28 "for the rest".
- **eh-003 p0200.08.** τολμηρῶς ἐπιχειρήσοι is rendered "should dare to attempt", so the adverb has become a verb. Better: "should daringly attempt". At p0223.08 the same word is "rashly", which is another rendering.
- **eh-004 p0214.26.** τὴν πρὸς τὸ ὅμοιον αὐτῶν κοινωνίαν is rendered "communion with their like". αὐτῶν refers to the divine things, but "their" can be taken as those who approach. Better: "communion with what is like them".

## 2. Negations

**err 3. eh-005 p0218.29–30.** The polarity of the second member is flipped by scope.
- Greek: οἱ μὴ καθάπαξ ἑνοειδεῖς, καὶ, νομικῶς εἰπεῖν, ἄμωμοι καὶ ἀλώβητοι παντελῶς.
- English: "those who are not once for all one-formed, and, to speak in the manner of the law, blameless and inviolate all-completely".
- What is wrong: μή governs both members. The English shuts the negation inside the first comma, so the second member says positively that these people *are* blameless and inviolate. The passage is about people who are not.
- Proposed: "those who are not, once for all, one-formed and, to speak in the manner of the law, all-completely blameless and inviolate".

**weak 7. eh-004 p0214.23–24.** The same kind of fault, less severe.
- Greek: τὸν οὐχ ὁσίως αὐτῷ καὶ ὁμοτρόπως … συνδειπνήσαντα.
- English: "who had supped … with him not hallowedly and in like manner".
- What is wrong: "and in like manner" can be read as a positive second member. n.11 defends the order but not the scope.
- Proposed: "him who had supped on the sacred things with him in a way not hallowed and not like-mannered". Or keep the single "not" and drop the comma-free "and", as "not hallowedly or in like manner".

**weak 8. eh-003 p0200.10.**
- Greek: τῶν μὲν ἀνοικείων οὐχ ἂν ἐφίκοιτο.
- English: "would not attain the things not proper to it".
- What is wrong: there is one printed negation but two English "not"s. The α-privative is rendered as a negation.
- Proposed: "would not attain the things improper to it".

**weak 9. eh-006 p0222.21.**
- Greek: ἀσύζωοι.
- English: "and not living together with".
- What is wrong: an English "not" stands where no negation is printed.
- Proposed: "and without common life with the divine and most healthy members".

## 3. Glossary compliance

**weak 10. eh-002 p0198.48.**
- Greek: τῷ θεουργικωτάτῳ μύρῳ.
- English: "with the ointment most of the divine works".
- What is wrong: "most of" reads as "the majority of". The superlative is lost.
- Proposed: "with the ointment, the most divinely working".

**weak 11. eh-003 p0200.44.**
- Greek: ἀποτελοῦσα.
- English: "making him God-filled".
- What is wrong: § 14 rules ἀποτελέω "render".
- Proposed: "rendering him God-filled".

**weak 12. eh-003 p0200.48.** The same phrase recurs at eh-005 p0219.25.
- Greek: μνημοσύνοις ἱεροῖς ἀνατιθεῖσα.
- English: "referring … the sponsor too to sacred memorials".
- What is wrong: this follows the ruled "refer" (§ 11), but the result reads as "directing him to consult". The sense is to enter the names in the record.
- Proposed: a ruled exception, "entering … in the sacred memorials", with a T note. See § 7.

**weak 13. eh-004 p0214.23.**
- Greek: ἀποκληροῖ.
- English: "excludes".
- What is wrong: § 15 rules ἀποκληρόω "allot (apart)".
- Proposed: "most justly allots apart him who …".

**weak 14. eh-004 p0214.17.**
- Greek: κακίας.
- English: "vice".
- What is wrong: κακία is "evil" four times in eh-003 (p0199.17, p0200.01, p0201.14, p0201.28).
- Proposed: "evil".

**weak 15. eh-004 p0214.12.**
- Greek: ψυχαγωγίαν.
- English: "leading of their souls".
- What is wrong: it is "soul-leading" at p0199.27.
- Proposed: "their harmonious soul-leading".

**weak 16. eh-004 p0215.32.**
- Greek: κληροδοσιῶν.
- English: "allotments".
- What is wrong: this collides with ἀποκλήρωσις "allotment" (§ 15; p0187.20, p0200.44).
- Proposed: "lot-givings". See § 7.

**weak 17. eh-004 p0213.15.**
- Greek: ἐδωρήσατο.
- English: "granted".
- What is wrong: it collides with χαρίζεται "grants" at p0214.27. δωρέομαι is "give as a gift" at p0186.20, p0188.16 and p0200.46.
- Proposed: "gave me as a gift".

**weak 18. eh-005 p0217.03 and p0217.17.**
- Greek: ἀτέλεστα (of infants) … ὡς ἀτελέστων.
- English: "unperfected" … "as uninitiated".
- What is wrong: one word is rendered two ways in one period whose analogy turns on that word.
- Proposed: render both the same ("unperfected … as unperfected"), or add a T note. See § 7.

**weak 19. eh-005 p0216.44 and p0217.13; eh-007 p0238.46.**
- Greek: μαιεύομαι.
- English: "midwifed", "brings to birth" (which collides with ἀπότεξις "bringing-to-birth", p0216.42), and "deliver as midwives". That is three renderings.
- Proposed: "midwife" throughout.

**weak 20. eh-005 p0216.38.**
- Greek: συμμετρία.
- English: "commensurateness".
- What is wrong: it is "measure" at p0187.12 and p0200.24, and at eh-007 p0239.41 "in due measure".
- Proposed: "measure".

**weak 21. eh-005 p0218.13.**
- Greek: ἀθέατος.
- English: "unseen".
- What is wrong: this collides with ἀφανής "unseen" (p0199.33). The same Greek is "unseen" again at eh-007 p0237.51 and p0238.19.
- Proposed: "unbeheld" (θεάομαι "behold", § 14).

**weak 22. eh-005 p0219.36.**
- Greek: ἀπογραφή.
- English: "register".
- What is wrong: § 13 rules "enrolment".
- Proposed: "the enrolment of the holy ones".

**weak 23. eh-003 p0201.41 and eh-004 p0214.23; eh-005 p0219.11.**
- Greek: δημιουργός; δημιουργέω.
- English: "craftsman" and "maker"; "are made".
- Proposed: "craftsman" and "craft" throughout. A row is owed (§ 7).

**weak 24. eh-006 p0222.41 and p0220.30.**
- Greek: κατὰ δύναμιν and ὅση δύναμις, both "as far as power allows".
- What is wrong: two Greek phrases share one English in the same chunk. Chapter 1 kept them apart: κατὰ δύναμιν "according to power" (p0186.15, .23), ὅση δύναμις "as far as there is power" (p0187.06, p0201.32).
- Proposed: restore those two renderings.

**weak 25. eh-006 p0222.08, with eh-001 p0187.19.**
- Greek: καταμερίσας.
- English: "apportioned".
- What is wrong:
  - "apportioned" collides with ἀπονέμησις "apportionments" (p0189.11).
  - διανέμω is "deal out" in eh-006 but "distribute" at p0187.19, and there it collides with διαδίδωμι "distribute" (p0222.03, § 11).
- Proposed: καταμερίζω "parcel out"; at p0187.19 "deal out".

**weak 26. eh-007 p0237.09–10, against eh-002 p0198.33–34.**
- Greek: τὸ ἱερὸν τῆς τῶν θεολήπτων προφητῶν ἐπιπνοίας μελῴδημα. The formula is identical in both places.
- English: ch. 4 has "the sacred chant of the inspiration of the God-possessed prophets"; ch. 2 has "the sacred song of the inspiration of the God-seized prophets".
- What is wrong: one formula, two renderings, and the second rendering is of a rite act.
- Proposed: one wording in both places, e.g. "the sacred chant of the inspiration of the God-seized prophets".

**weak 27. eh-007 p0237.11.**
- Greek: τὴν ἐπ᾿ αὐτῷ τελουμένην εὐχήν.
- English: "the prayer celebrated over it".
- What is wrong: § 12 gives τελέω with a thing as object "accomplish", and eh-004 has εὐχὴν τελέσας "having accomplished a prayer" (p0213.23, p0213.41).
- Proposed: "the prayer accomplished over it".

**weak 28. eh-007 p0238.26.**
- Greek: οὐκέτι ὁμοίως.
- English: "no longer proceeds in like manner".
- What is wrong: "in like manner" is ὁμοτρόπως (eh-004 p0214.23). ὁμοίως is "likewise".
- Proposed: "no longer proceeds likewise".

**weak 29. eh-007 p0238.15.**
- Greek: ἀποστίλβουσαν ἐμφανῶς.
- English: "glittering manifestly".
- What is wrong: the same phrase is "glistens forth manifestly" at p0214.33.
- Proposed: "glistening forth manifestly".

**weak 30. eh-004 p0214.44.**
- Greek: εὐοσμία.
- English: "fragrance".
- What is wrong: this collides with εὐωδία "fragrance" (eh-007 p0238.07, .17, .40). εὔοσμος is "sweet-smelling" (p0237.04).
- Proposed: εὐοσμία "sweet smell".

**weak 31. eh-005 p0218.02; eh-007 p0239.39, p0239.47.**
- Greek: εὐπάθεια; εὐπαθέω.
- English: "well-being" at p0218.02; "delight" at p0239.39 and p0239.47.
- Proposed: one English for the family.

**weak 32. eh-007 p0239.03, p0239.09.**
- Greek: πτοία.
- English: "terror(s)".
- What is wrong: this collides with δεῖμα "terrors" (p0217.38, p0218.23).
- Proposed: "dismay".

**weak 33. eh-007 p0239.09.**
- Greek: δραστήριον.
- English: "effectual".
- What is wrong: the same pair, ἀκίνητον … δραστήριον, is "unmoved … effective" at p0218.26.
- Proposed: "effective".

**weak 34. eh-007 p0238.22.**
- Greek: τῆς πληθύος.
- English: "the throng".
- What is wrong: πληθύς is "multitude" at p0199.27, p0217.21 and p0218.17, but πλῆθος is also "multitude" (p0221.19, p0238.04). The pair is not kept apart anywhere.
- Proposed: a row; e.g. πληθύς "throng" and πλῆθος "multitude" throughout.

**weak 35. eh-007 p0237.04 and n.3.**
- Greek: ἐπὶ πᾶν τὸ ἱερόν.
- English: "over the whole sacred place".
- What is wrong: eh-004 n.8 rules τὸ ἱερόν "the sanctuary" and keeps "the sacred place" for ὁ ἱερὸς χῶρος.
- Proposed: "over the whole sanctuary".

**weak 36. eh-007 p0237.02 and n.3.**
- Greek: ἀτελείωτος.
- English: "unperfected".
- What is wrong: n.3 says ἀτελείωτος "unperfected" is "kept apart from ἀτέλεστος 'uninitiated'". That is untrue of EH, where ἀτέλεστος is also "unperfected" (eh-004 p0213.04; eh-005 p0217.03, p0218.21). See § 7.

**weak 37. eh-005 p0216.44; eh-007 p0237.29.**
- Greek: διαπλάττω.
- English: "fashioned" at p0216.44; "moulds" at p0237.29.
- Proposed: one English.

**weak 38. τὸ ἕν, capitalisation.**
- "the One" at eh-001 p0188.09, eh-003 p0201.05, .25, p0202.31, and eh-007 p0236.38.
- "the one" at eh-004 p0212.32, p0213.03, eh-005 p0219.06, and eh-006 p0220.06.
- eh-007 n.2 draws the distinction within one sentence, but elsewhere it is not applied by any visible rule.
- Proposed: a convention, written into the glossary.

**notes**
- **eh-004 p0213.43.** ἐπιτελεῖται is "is completed", which collides with συμπληρόω "complete" (p0198.11). Better: "is accomplished".
- **eh-004 p0214.37.** ἀναδείχθητι is "be declared", which collides with ἀνηγόρευται "has been declared" (p0212.29). Better: "be shown".
- **eh-004 ἱεροτελεστικός.** "sacred-perfecting" at p0212.30, "most sacredly perfecting" at p0198.50.
- **eh-005 ἀφίσταμαι.** "depart" at p0199.43 and p0200.04, "stand away" at p0217.45 and p0218.27.
- **eh-005 δωρέομαι.** "bestow" at p0216.39 and p0218.51, against "give as a gift".
- **eh-006 p0220.18.** διαυγέστερον is "more lucidly", but διαύγεια is "translucence" (§ 11), while διειδέστεραι at p0223.11 is "more translucent". Better: διαυγής "translucent", διειδής "transparent".
- **eh-006 p0220.12.** ὑπαινίσσεται is "hints at", the same English as αἰνίσσομαι (p0199.25, p0201.09).
- **eh-006 p0222.15.** διαπραγματεύομαι is "wrought", against "work out" at p0199.16 and p0201.34.
- **eh-006 p0223.08.** τολμηρῶς "rashly"; see § 1, p0200.08.
- **eh-007 p0238.39.** ὡσαύτως is "likewise", against "in the same way" at p0199.40 and p0215.08. It also collides with ὁμοίως, if weak 28 is adopted.
- **eh-007 p0239.05, p0239.41.**
  - ὑποδείκνυμι is "showing", against "point out" at p0213.51 and p0216.21.
  - κατάλληλος is "fitting" (p0198.47), "corresponds" (p0221.01) and "suited" (p0239.41).

## 4. Omissions and additions

Every member of the long lists is present: the rites of ch. 2 and ch. 3, the orders of the unperfected, the series of beneficiaries in eh-007.

**weak 39. eh-002 p0197.15.**
- Greek: Ὁ τούτων ἀγαπήσας.
- English: "He, then, who has loved".
- What is wrong: "then" has no Greek. The print has no δέ or οὖν; only variant c2.4 gives ὁ δέ, and that is not followed.
- Proposed: "He who has loved".

**weak 40. eh-002 p0198.38–39.**
- Greek: πρὸς τὴν τοῦ ἱεράρχου χεῖρα πρὸς αὐτὸν χειραγωγούμενος.
- English: "led by the hand to the hierarch's hand".
- What is wrong: πρὸς αὐτόν is not rendered.
- Proposed: "led by the hand to him, to the hierarch's hand". Variant c2.14 is relevant here.

**note.** eh-004 p0214.09: ὦ παῖ καλέ is rendered "Come then, fair child", dropping ὦ. It is kept at p0214.35 ("O most divine"). Better: "O fair child".

## 5. Notes, including Scripture

**weak 41. eh-001 n.11, p0186.25.** This is a site that follows a variant: αὐτήν is replaced by variant 73 αὐγήν.
- The note justifies the change by saying the print has "no noun in the sentence" for αὐτήν.
- That is untrue. ἱερατείας and ἐνέργειαν stand in the same sentence (p0186.21), and τὴν μακαρίαν Ἰησοῦ καὶ θεαρχικὴν αὐτήν [ἐνέργειαν] construes by ellipsis.
- So § 9 is not met as the note states it: the print arguably construes.
- Proposed: either return to the print, or rewrite the note to argue the strain of the ellipsis and give the variant's number.

**weak 42. eh-002 p0196.25.**
- Greek: Ἢ οὐχί.
- English: "Or must not".
- What is wrong: the OCR row's kind is `print`, and the English depends on that reading, but there is no T note. The card requires one.
- Proposed: add a T note.

**weak 43. eh-003 n.4.**
- The note says ἄσχετος "follows twice".
- In fact ἄσχετον stands at p0201.07, *before* σχέσεων (p0201.11), and again at p0201.17, after it.
- Proposed: "which stands just before and just after".

**weak 44. eh-005 n.7, the Ἐπειδή period.**
- The note argues that the period runs on.
- It does not cite Migne's variant 16 (τότε οἱ πανίεροι, M. D. Ch. Sc. Sar.; οἱ δὲ πανίεροι, B. corr.). That variant is the apparatus's own evidence for the argument.
- Proposed: cite it.

**weak 45. eh-007 n.9.**
- n.9 glosses ταὐτουργός as "same-working", but the text has "same work".
- Proposed: the text should read "of the same order and same-working with".

**weak 46. eh-007 n.1 against the OCR row p0236.34.**
- n.1 says the title is printed with "the numeral Ι with no point after it".
- The row reads "Ι." with a point, marked low.
- One of them is wrong; settle it at the plate.

**notes**
- **Process notes reach the reader:** eh-001 n.1 ("machine reading lost three of its lines") and eh-006 n.11. They should state the plate's reading, not the machine's history.
- **eh-002 n.2, John 14:23.** The note says "the rest verbatim", but the Greek has ποιήσομεν, whereas NA has ποιησόμεθα (Byzantine ποιήσομεν). Unverified on disk.
- **eh-006 n.1, John 13:10.** The quotation is given as οὐ χρείαν ἔχει εἰ μή. That matches neither NA (οὐκ ἔχει χρείαν εἰ μή) nor the Byzantine text (οὐ χρείαν ἔχει ἤ). Unverified on disk.
- **eh-007 n.4, Isa 6:2.** The note says "two Seraphim, six wings to each". Swete reads καὶ σεραφεὶμ εἱστήκεισαν κύκλῳ αὐτοῦ, ἓξ πτέρυγες τῷ ἑνί, καὶ ἓξ πτέρυγες τῷ ἑνί and gives no number of Seraphim. Better: "six wings to the one and six wings to the one".

**Scripture.**
- **Verified in Swete:**
  - Ps 115:6, exact.
  - Lev 10:1 (Ἀβιούδ).
  - Ex 30:18 (λουτήρ).
  - Jer 4:2 (ἐν κρίσει καὶ ἐν δικαιοσύνῃ; eh-006 n.5 is accurate).
  - Ps 33:9 (γεύσασθε καὶ ἴδετε).
  - Isa 6:2, as a cf. (but see the note above).
- **Unverified on disk, all plausible:**
  - Job 21:14; Num 16:5; Num 16; 2 Par 26.
  - 2 Tim 2:19; John 5:24, 13:10, 14:23; 1 John 3:14.
  - Luke 22:19; 1 Cor 11:24, 12; Eph 1:5, 1:9, 4:16.
  - Matt 6:1–6, 23:5.

## 6. OCR tables and checked/

**err 4. eh-002 p0198.23.** checked/ and the English disagree.
- checked/ reads οὕτῳ. APPLIED.tsv records συτῷ → οὕτῳ "already plate=". οὕτῳ is not a word.
- The OCR row and the English read αὐτῷ, "to him".
- What is wrong:
  - If the plate has οὕτω ("thus"), the English is wrong.
  - If the plate has αὐτῷ, checked/ is wrong, and the "already" entry hid the fault.
- Settle at the plate.

**weak 47. eh-001 p0188.01.**
- checked/ still reads Θεωσίς.
- The capital and the accent need correcting to θέωσίς, and there is no row.

**weak 48. eh-003 p0202.03 and n.7.**
- The row is σοφο-|νομοθεσίαις, kind `ocr`.
- But this reading is our own conjecture, with no Migne variant: the plate prints σοφο-.
- The kind should be `print`, and n.7 should say plainly that the reading is ours.
- The conjecture itself stands: τοῦ governs nothing in the print.

**weak 49. eh-003 p0200.10.**
- checked/ reads οὐχ ἂν; APPLIED records οὐκ ἂν → οὐχ as "already". That is impossible before smooth ἄν.
- There is no row.
- If the plate prints οὐχ, this needs a `print` row; otherwise checked/ is wrong.

**weak 50. eh-004 p0215.01 and n.12.** The εὐοσμίας site.
- The row εὐο-|σμίς has kind `ocr`, but n.12 says the plate prints the misprint σμίς. The kind should be `print`.
- On § 9: Migne's own variant 81, εὐκοσμίας, construes, yet the English follows our correction to εὐοσμίας.
- That is defensible, since the variant implies a base εὐοσμίας, but § 9 does not provide for it. See § 7.

**notes**
- **eh-001.**
  - The rows at p0185.17, p0186.09 and p0186.46 change points that checked/ keeps.
  - The rows at p0187.03 (ἐ̔τέροις) and p0188.17 (αὑλοτερόν) are right, but checked/ is unfixed.
  - Plate capitals are unlogged at p0188.14, .20, .22 and .27.
- **eh-003.**
  - The row at p0199.30 has Ἡμεῖς, but checked/ keeps ἡμεῖς.
  - τὸ Θεῖον capitals are unlogged at p0200.13 and p0200.25.
- **eh-004.**
  - p0212.15: the row has "Γ.", the patch "Γʹ.".
  - p0212.17: the row adds a full stop where checked/ has a comma.
  - p0213.24: checked/ χωροῦ has no row (variant 67's anchor is χώρου).
  - p0215.02: the capital in Θεαρχικὴ is unlogged.
- **eh-006.**
  - n.13, ἔκφυτοι → variant 61 ἔκφυλοι: the print is not a word, the variant construes, and it is followed with its number. § 9 PASS.
  - n.12, τὸν Θεῖον: the print is kept and variant 56 is only cited. PASS.
  - p0221.27 κάλλεσι τὸ: the row reads a point, marked low.
  - p0223.14: the row reads a raised stop. Settle both at the plate.
- **eh-007.**
  - checked/ p0239.18 still reads «α»; the row and n.11 read ἑνοποιοῦ-σαι.
  - Capitals are unlogged at p0237.40 (Θεοειδέστατον Ἴνδαλμα) and p0238.39 (Θειοτέρου).

## 7. Glossary and card

**weak 51. § 14 refers to a report the reader cannot see.**
- § 14 points to reports/S3.md for its grounds.
- A blind reader may not open that file, so the ruling cannot be checked from the glossary.
- Proposed: put the rule's ground in the glossary line itself.

**weak 52. ἀνεπίστροφος against ἄτρεπτος.**
- ἀνεπίστροφος (eh-001 p0188.06) is "without turning back" here, but "unturning" in CH.
- § 15 gives "unturning" to ἄτρεπτος.
- A row is owed that keeps the two apart.

**weak 53. ἐφίεμαι has no row.**
- It is "aspire to" (eh-001 p0187.17; eh-006 n.11), but CH uses "long for / desire".
- A row is owed.

**weak 54. ἀτέλεστος and ἀτελείωτος.**
- § 13 rules ἀτέλεστος for persons only ("uninitiated", or "unperfected" beside ἀμύητος).
- In EH it is used of a rite (eh-004 n.4) and of infants (eh-005). ἀτελείωτος is also "unperfected" (eh-007 n.3).
- Proposed: rule both words and every case, and correct eh-007 n.3.

**weak 55. § 9 against the card's `print` kind.**
- § 9 allows only two options: translate the print, or follow a Migne variant.
- It does not provide for our own correction of a printed misprint (eh-004 εὐοσμίας) or our own conjecture where Migne gives no variant (eh-003 σοφονομοθεσίαις).
- Proposed: add a third case, "our correction: `print` row plus a T note saying it is ours".

**weak 56. ἀνατίθημι "refer" with μνημοσύνοις.**
- The ruled "refer" misleads in this construction (eh-003 p0200.48; eh-005 p0219.25).
- Proposed: an exception for this construction, "enter … in".

**weak 57. τελειόω with a thing as object.**
- § 12 gives τελέω with a thing as object "accomplish", but has nothing for τελειόω used of works (eh-006 p0221.42).

**weak 58. Rows owed for unruled pairs.** All are listed in § 3:
- δημιουργός;
- κακία (as against "vice");
- κληροδοσία and ἀποκλήρωσις;
- πληθύς and πλῆθος;
- πτοία and δεῖμα;
- μαιεύομαι;
- κατὰ δύναμιν and ὅση δύναμις;
- τὸ ἕν, capital or not.
