# Blind read A: *Divine Names*, dn-001 to dn-011

Reader A, 2026-12-09. Chunks dn-001 to dn-011: DN 1, 2 and 3, and ch. 4 to col. 729 (p-0293 to p-0365:44).

**Read against:**
- the checked Greek, `raw/kraken/dionysius-dn/checked/p-0NNN.txt`, with `verify/GREEK-PATCHES.tsv` and `verify/RESTORED-LINES.tsv` applied, in the scaffolds' page order (DN 2 leaves 318, 319, 320, 322, 321 | 324, 323, 325, 326);
- Migne's variants in `notes/result-1.jsonl`, every one in these pages set beside its line;
- `translate/dionysius/CARD.md`, `GLOSSARY.md` §§ 1–21 (DN's own §§ 18–21; § 9 and § 16 for variants), and `translation-style.md` (Pattern 7a, Pattern 17, the negation rule).

**Read blind:** I did not open PLATE-FIXES, HARMONISE, IMAGE-CHECK*, reports/, MATERIAL.md, or any published English, and did not work from memory of one.

**Scripture:** checked against Swete at `~/wpb/data/swete-corrected/`, using Swete's numbering. Swete on disk has no NT, no 3 Kingdoms, no Proverbs, no Wisdom and no Deuteronomy, so references there are marked "unverified on disk".

**Classes** (the brief's five):
- **err**: the English says something the Greek does not (wrong construal, wrong referent, dropped or added clause, a tense, mood or voice that changes the sense).
- **neg**: a negation or α-privative not carried exactly: flipped, dropped, supplied, or with its scope moved.
- **gloss**: a ruled glossary word not kept (by Greek lemma).
- **note**: a T/S/P note that is wrong about the Greek, the plate, Migne's variant, or Scripture.
- **weak**: correct but misleading, stiff to the point of obscurity, or inconsistent with the same Greek elsewhere.

## Summary

| Section | err | neg | gloss | note | weak |
|---|---|---|---|---|---|
| 1. Sense and construction | 3 | 0 | 0 | 0 | 17 |
| 2. Negations | 0 | 4 | 0 | 0 | 0 |
| 3. Glossary compliance | 0 | 0 | 14 | 0 | 4 |
| 4. Omissions and additions | 0 | 0 | 0 | 0 | 4 |
| 5. Notes, incl. Scripture | 0 | 0 | 0 | 7 | 2 |
| 6. OCR tables and checked/ | 0 | 0 | 0 | 0 | 0 |
| 7. Glossary and card | 0 | 0 | 0 | 0 | 2 |
| **Total** | **3** | **4** | **14** | **7** | **29** |

### Negation count

The particles are οὐ/οὐκ/οὐχ/οὐχί, μή and every compound (οὐδέ, οὔτε, οὐδείς, οὐδαμῇ, οὐδαμῶς, οὔπω, μηδέ, μηδαμῶς, μηδόλως, μήποτε and the rest). The relative οὗ and the inferential Οὐκοῦν (0363.14, rightly "Therefore") are not counted. Every site was checked in the English, in its order and polarity.

| Chunk | Particles | Result |
|---|---|---|
| dn-001 | 17 | all carried; scope obscure at p0294.42 (neg, § 2) |
| dn-002 | 20 | all carried (0297.35 first οὔτε absorbed into "none", polarity kept) |
| dn-003 | 34 | all carried (εἰ μὴ … φαίη/φασι: the οὔ φημι idiom, "not" moved to the infinitive, accepted) |
| dn-004 | 23 | all carried |
| dn-005 | 24 | all carried (incl. μηδόλως 0342.23) |
| dn-006 | 13 | all carried |
| dn-007 | 16 | all carried (the run 0351.43–0352.01, eleven in a row, in order) |
| dn-008 | 18 | all carried; a supplied "I" moves the scope at p0356.09 (neg, § 2) |
| dn-009 | 54 | all carried |
| dn-010 | 79 | all carried; scope at p0361.33 (neg, § 2) |
| dn-011 | 54 | all carried (οὐ μήποτε 0363.36 = one emphatic "not ever", sense right); object of the denial shifts at p0365.32 (neg, § 2) |
| **Total** | **352** | **no negation flipped, dropped or supplied; 4 scope faults** |

**α-privatives.** Every one was checked where it stands and all are carried with their polarity, including the double forms (0361.41 οὐκ ἀπήμων "not unharmed", 0363.17 οὐ πάντη ἄμοιροι "not in every way without share", 0359.20 τὸ μὴ ἀτελές "its not being imperfect"). I tallied them by chunk only for dn-001 (about 60), dn-009 (11), dn-010 (about 25) and dn-011 (about 22). For dn-002 to dn-008 they were checked site by site but not tallied, so I give no total. No privative was turned into an English "not" with a particle sense, and none was dropped.

**The one negation crux, dn-007 p0351.29 διαιρετέον.** The print has no negation and the English adds none ("are to be divided"). That is right under § 9 (a). The note defending it is weak, though (§ 5, note 4).

### Other checks

- **Pattern 17.** Timothy is "thou / thee / thy": dn-008 "thou wilt find", dn-010 and dn-011 "if thou take away". Imperatives are bare (dn-011 εἰπέ μοι "tell me"). Compliant.
- **§ 9 sites.** Each variant cited in a note was matched against result-1.jsonl by cycle and number: dn-007 n.3 c4.9, n.6 c4.30, n.8 c4.5, n.9 c4.29; dn-008 n.5 c4.44, n.13 c4.57, n.14 c4.47, n.15 c4.55; dn-010 n.10 c4.100, n.11 c5.1; dn-011 n.8 c5.27, n.9 c5.14. All match, including the sigla and "no siglum" where none is printed. Each site follows the print where it construes, as § 9 (a) requires. dn-008 n.5 ἱερωτικάς is a misprint followed under § 9 (c) and is sound.
- **Hierotheus headings** (p0357.6, 16, 33). These are present in checked/ (two of them by GREEK-PATCHES) and are translated as headings (dn-009 n.2). The stray "ς x" at 0357.15 in checked/ has no English, which is right.
- **§ 19 sites.** p0362.05 ἔνθεος "in God", with a T note, follows the ruling; § 1 has a weak on its effect. p0365.03 κόσμος "adornment", and "world" twelve lines below, follow the ruling.
- **Capitals (§ 20).** Divine names are capitalised throughout dn-007 to dn-011 (Beautiful and Good, Eros where it is a name, Being-itself, Peace-itself, Evil-itself). The one lapse is dn-002 (§ 3, weak 21).
- **καθ᾿ ἡμᾶς.** There are four sites. One is right: dn-003 p0320.03 "our philosophy". Three are wrong (§ 3, glosses 1, 5 and 13), and in both directions: "on our level" given to a thing, and "our" given to persons.

---

## 1. Sense and construction

**err 1. dn-003 p0321.30.** The Incarnation is set apart *from* God's work toward us; the Greek makes it the distinct part *of* that work.
- Greek: Διακέκριται δὲ τῆς ἀγαθοπρεποῦς εἰς ἡμᾶς θεουργίας, τὸ … οὐσιωθῆναι τὸν ὑπερούσιον λόγον …
- English: "Distinguished, too, from the divine work toward us befitting the good, is this: that the superessential Word was given essence …"
- What is wrong: the genitive is partitive. It names what, within the divine work toward us, is distinguished, namely what belongs to the Son alone. The next sentence says the Father and the Spirit have no communion in it. Read as separative ("from"), the English takes the Incarnation out of God's beneficent work.
- Proposed: "And of the divine work toward us befitting the good, this is distinguished: that the superessential Word …".

**err 2. dn-008 p0355.35–37.** "absurd" is moved from the object of the thought to the thinking.
- Greek: ἐφ᾿ ἡμῶν δὲ αὖθις, ἔνθα καὶ ἄτοπόν τι πολλάκις ἦν οἰηθῆναι τοὺς χαμαιζήλους, κατὰ τὸ δοκοῦν εὐφημότερον·
- English: "but with us, again, where it was often absurd for the earthbound to suppose something, according to what seems more decorous:"
- What is wrong: ἄτοπόν τι is the object of οἰηθῆναι, and ἦν with the infinitive is "it was possible". The point is that with human beings, where the earthbound could easily think something absurd, the oracles use the more decorous word (ἀγάπησις, 2 Kgdms 1:26). The English makes the supposing itself absurd, and so loses why the softer name is used.
- Proposed: "but with us, again, where it was often possible for the earthbound to suppose something absurd, according to what seems more decorous:".

**err 3. dn-009 p0358.42–43.** Being and non-being become the object of "established".
- Greek: Τὸ μὲν οὖν ἀγαθὸν ἔσται καὶ τοῦ ἁπλῶς ὄντος καὶ τοῦ μὴ ὄντος πολλῷ πρότερον ὑπεριδρυμένον.
- English: "The Good, then, will be established above, far earlier, both what simply is and what is not."
- What is wrong: the genitives depend on πρότερον (comparison). ὑπεριδρυμένον is passive or intransitive, "established above" (GLOSSARY ὑπεριδρύω). With no "than" or "to", the English reads as if the Good establishes being and non-being, which is a different claim.
- Proposed: "The Good, then, will be established above, far prior both to what simply is and to what is not."

**weak 1. dn-001 p0294.06.**
- Greek: αὐτῆς ὑπερουσιότητος
- English: "the superessentiality itself"
- What is wrong: αὐτῆς is the possessive (the Godhead's), not intensive.
- Proposed: "its superessentiality".

**weak 2. dn-001 p0294.26.**
- Greek: νοῦς ἀνόητος (beside λόγος ἄρρητος)
- English: "mind void of intellection"
- What is wrong: it is paired with the passive ἄρρητος, so the sense is "unthinkable". The English also anticipates and doubles ἀνοησία, which follows at once.
- Proposed: "mind unthinkable".

**weak 3. dn-001 p0294.48.**
- Greek: τοὺς ὡς θεμιτὸν αὐτῷ … ἐπιβάλλοντας
- English: "as is lawful for it … approach it"
- What is wrong: αὐτῷ stands once, as the object of ἐπιβάλλοντας. The English renders it twice, and the first instance makes the lawfulness the Good's.
- Proposed: "those who approach it as is lawful".

**weak 4. dn-002 p0297.17.**
- Greek: τὸ ἕν … αὐτοτάγαθον, ὅπερ ἐστί, … οὔτε εἰπεῖν οὔτε ἐννοῆσαι δυνατόν
- English: "the One … the Good-itself, which it is (…), it is possible neither to say nor to conceive"
- What is wrong: ὅπερ ἐστί is "what it is", the object of saying and conceiving. As it stands the English does not parse.
- Proposed: "… what it is, … it is possible neither to say nor to conceive".

**weak 5. dn-002 p0297.43.**
- Greek: τὴν ἀγαθαρχικὴν τῆς θεαρχίας πρόνοιαν
- English: "the providence of the thearchy that is source of good"
- What is wrong: the adjective agrees with the providence, but the English hangs it on the thearchy.
- Proposed: "the providence of the thearchy, that is source of good".

**weak 6. dn-002 p0298.33.**
- Greek: τῇ πάντων αἰτίᾳ καὶ ὑπὲρ πάντα οὔσῃ
- English: "to the cause of all, and to what is above all"
- What is wrong: there is one article and one referent; the English makes two.
- Proposed: "to the cause of all, that is also above all".

**weak 7. dn-003 p0321.23–26.**
- Greek: εἰ μὲν ἁπαλὰ … ᾖ … ἕξει
- English: "if they are soft … it will hold the type"
- What is wrong: the neuter plural subject is kept through the clause in the Greek; the English switches from "they" to "it".
- Proposed: "they will hold".

**weak 8. dn-003 p0322.32.**
- Greek: Ὅπου γε
- English: "Whence indeed we say"
- What is wrong: ὅπου γε is a fortiori ("seeing that", "where indeed"), not an inference. "Whence" makes the superessential union follow from the lamp example.
- Proposed: "Where indeed".

**weak 9. dn-004 p0326.04.**
- Greek: καὶ οὐδὲν ἧττόν ἐστιν ἡνωμένα
- English: "and they are none the less united"
- What is wrong: "they" follows "the unions … the distinctions" and reads as the unions, which is exactly the reading n.20 rejects (the neuter is the divine things).
- Proposed: "and the divine things are none the less united".

**weak 10. dn-006 p0347.17.**
- Greek: τὸ ἐξῃρημένως ἀρχέτυπον
- English: "the archetype set apart"
- What is wrong: this is the adverb, rendered "in set-apart wise" by n.1 of the same chunk. The English turns it into a participle.
- Proposed: "the archetype in set-apart wise".

**weak 11. dn-007 p0353.45–46.**
- Greek: … καὶ αὐτοῦ ἕνεκα· καὶ δι᾿ αὐτό, καὶ ἐν αὐτῷ πᾶσα ἀρχή
- English: "and for its sake, and through it, and in it is every source"
- What is wrong: the point puts αὐτοῦ ἕνεκα with the clause before it (all things are moved … and for its sake). The English carries it across the point into the next clause. For δι᾿ αὐτό, see weak 17.
- Proposed: "… and for its sake. And because of it, and in it, is every source".

**weak 12. dn-007 p0353.22.**
- Greek: Τούτων οὖν, καὶ τῶν αἰσθητῶν ἐν τῷδε τῷ παντὶ τριῶν κινήσεων
- English: "Of these three motions, then, and of those of sensible things"
- What is wrong: the article binds τριῶν κινήσεων to the sensibles, but the English moves "three" onto "these".
- Proposed: "Of these, then, and of the three motions of sensible things in this all".

**weak 13. dn-008 p0356.37.**
- Greek: ἀναγωγὸν δύναμιν ὄντα ἐφ᾿ ἑαυτόν
- English: "leading up to itself"
- What is wrong: ἑαυτόν is masculine (the cause named Eros), and § 8 gives "himself". n.13 of this chunk says the pronoun turns with its noun, but here it does not.
- Proposed: "leading up to himself".

**weak 14. dn-009 p0358.48–49.**
- Greek: ἀρετὴ καὶ κακία ταὐτόν, καὶ ἡ πᾶσα τῇ ὅλῃ, καὶ ἡ ἐν μέρει τῇ ἀναλόγῳ
- English: "virtue and wickedness are the same, both the entire to the whole, and that in part to the proportionate"
- What is wrong: ταὐτόν takes the dative, "the same as". "to" does not carry that, and the reader cannot tell what is equated with what.
- Proposed: "both the entire the same as the whole, and that in part the same as the corresponding".

**weak 15. dn-009 p0358.31–32.**
- Greek: καὶ πάντα ὅσα ποιεῖ διὰ τὸ δοκοῦν ἀγαθὸν ποιεῖ
- English: "and all things, as many as they do, they do on account of the seeming good"
- What is wrong: this does not parse.
- Proposed: "and do all that they do on account of the seeming good".

**weak 16. dn-011 p0364.27–29.**
- Greek: τῇ καθ᾿ ἕκαστον δέ … Ἄλλῃ γὰρ ἄλλο παρὰ φύσιν· καὶ τὸ τῇδε κατὰ φύσιν, τῇ δὲ παρὰ φύσιν.
- English: "For in another way another thing is contrary to nature; and what is here according to nature is there contrary to nature."
- What is wrong: after τῇ καθ᾿ ἕκαστον (sc. φύσει), the datives are natures. What is contrary to nature for one particular nature is not so for another. "in another way … here … there" hides the relativity to the particular nature that the argument turns on.
- Proposed: "For to one, one thing is contrary to nature, to another another; and what is according to nature for this one is contrary to nature for that."

**weak 17. διά with the accusative rendered "through" (a series).** dn-007 p0353.46 δι᾿ αὐτό; dn-008 p0354.07 δι᾿ αὐτό, p0355.44 διὰ τὸ καλὸν καὶ ἀγαθόν (twice); dn-009 p0359.20 δι᾿ ἑαυτό, p0359.30–32 δι᾿ ἑαυτό … διὰ τὸ ἀγαθόν … διὰ τὸ ἀγαθόν; dn-011 p0364.04 δι᾿ οἰκείαν ἀσθένειαν.
- English: "through it", "through the Beautiful and Good", "through itself", "through the Good", "through their own weakness".
- What is wrong: διά with the accusative is "because of / on account of". "through" is διά with the genitive, as in δι᾿ αὐτοῦ p0354.04 "through it", two lines before δι᾿ αὐτό p0354.07. The English then reads p0355.44 as "from the Beautiful and Good through the Beautiful and Good", which blurs the causal pattern (from / on account of). p0359.29 renders the same διὰ τὸ ἀγαθόν correctly, "on account of the Good", and the sentence after it reverts to "through". Correct sites: dn-009 p0359.29, dn-010 p0360.47 "on account of the Good".
- Proposed: "on account of" (or "because of") at every διά + accusative.

## 2. Negations

**neg 1. dn-001 p0294.42.** The scope is obscure.
- Greek: Οὐ μὴν ἀκοινώνητόν ἐστι καθόλου … οὐδενί
- English: "universally not without communion with any one"
- What is wrong: the polarity is right, but "universally" set before "not" leaves the reader unsure whether the denial is universal or partial.
- Proposed: "Yet it is not, universally, without communion with any one".

**neg 2. dn-008 p0356.08–09.** A supplied "I" carries the negation.
- Greek: Ζῶ ἐγώ, φησίν, οὐκ ἔτι, ζῇ δὲ ἐν ἐμοὶ Χριστός
- English: «I live, no longer I, but Christ lives in me»
- What is wrong: there is one ἐγώ in the Greek and two "I"s in the English. οὐκ ἔτι negates ζῶ ("I live no longer"). The English opens with an unqualified "I live" and puts the negation on a second "I" that has no Greek behind it. (n.10 also says the quotation is "given in Dionysius's order of words": § 5, note 5.)
- Proposed: «I live», he says, «no longer; but Christ lives in me».

**neg 3. dn-010 p0361.33.** The universal denial reads as partial.
- Greek: Πᾶσα γὰρ δυὰς οὐκ ἀρχή
- English: "For every dyad is not a source"
- What is wrong: in English "every … not" reads as "not every". The Greek denies that any dyad is a source, as the next clause (the monad is source of every dyad) requires.
- Proposed: "For no dyad is a source". This only fixes the scope; it adds and drops no negation.

**neg 4. dn-011 p0365.32.** The denial moves from the saying to its owner.
- Greek: Ἀλλ᾿ οὐδὲ τοῦτο, ὅ φαμεν, ἡ στέρησις κατὰ δύναμιν οἰκείαν μάχεται τῷ ἀγαθῷ·
- English: "But neither is this what we say, that privation fights against the Good according to its own power;"
- What is wrong: in the run of Ἀλλ᾿ οὐδέ denials (not in demons, not in animals, not in matter …), the Greek denies the saying itself. The English reads as Dionysius disowning it ("this is not what we say"). n.7 is silent on the point.
- Proposed: "But neither does this hold, which we say: that privation fights against the Good according to its own power;". If "hold" is thought an addition, use "But neither is this so, …" with a T note.

## 3. Glossary compliance

**gloss 1. dn-001 p0293.18 / p0294.01.** καθ᾿ ἡμᾶς "the one in us". § 12 and § 19 give "on our level" for orders and persons and "our" for things; never "in us".

**gloss 2. dn-001 p0296.06.** διασώζοντα "keeping": § 18 διασῴζω **preserve**.

**gloss 3. dn-003 p0319.16.** κυρείαν "lordship": § 20 κυρεία **dominion**.

**gloss 4. dn-003 p0322.22.** τοῦ … περιέχοντος ἀέρος "the air that contains": § 18 περιέχω **encompass**.

**gloss 5. dn-003 p0320.41.** τῆς καθ᾿ ἡμᾶς θεολογικῆς παραδόσεως "the theological tradition on our level". A tradition is a thing, so § 19 gives "our". The same chunk has p0320.03 τῆς καθ᾿ ἡμᾶς φιλοσοφίας "our philosophy", correctly.

**gloss 6. dn-004 p0323.02.** θεοπλαστία "God-fashioning". The § 21 addenda give πλάττω and its compounds "mould / moulding", and keep "fashion" for δημιουργ- alone; θεοπλαστία is in § 21's own list. Should be **God-moulding**.

**gloss 7. dn-004 p0323.29.** διασώζουσα "keeps": should be **preserves** (as gloss 2).

**gloss 8. dn-005 p0341.06.** διαπραγματεύσασθαι πάσας τὰς θεολογικὰς πραγματείας "all the theological treatises". § 15 gives "treatise" only for a written work and "undertaking" otherwise. These are the subjects Hierotheus might have treated (he wrote one book, the *Elements*), so **undertakings**; "treatises" makes him write many books.

**gloss 9. dn-006 p0348.30.** αὐτὸ τὸ εἶναι "being itself". § 20 and the ch. 5 decisions rule αὐτὸ τὸ εἶναι (outside the article) **to be itself**, and strike S6's "being itself" by name. The comma also makes it read as apposition to "life", when it is a third member.

**gloss 10. dn-006 p0350.41.** ἐμπιμπλάναι "fills": the § 21 addenda give ἐμπίπλημι **fill up**. dn-007 p0351.24 has it right ("filling them up").

**gloss 11. dn-007 p0351.13.** τὴν κυρείαν "the mastery": should be **dominion**. This is the second wrong English for this ruled word (gloss 3 has "lordship").

**gloss 12. dn-007 p0351.11.** τῷ ὑπερτετάσθαι "by being stretched above": § 21 gives ὑπερτείνω **overstretch**, kept off ὑπερεκτείνω "stretch out over".

**gloss 13. dn-008 p0355.12.** τῶν καθ᾿ ἡμᾶς ἱερολόγων "our speakers of sacred words". These are persons, so § 12 and § 19 give **on our level**. It is the opposite fault to gloss 5.

**gloss 14. dn-008 p0356.02.** οὐκ ἐῶν ἑαυτῶν εἶναι τοὺς ἐραστάς, ἀλλὰ τῶν ἐρωμένων "but the beloveds'". ἐράω is **yearn for** (§§ 14–15, GLOSSARY 384/612), and "beloved" is ἀγαπητός. The chapter keeps ἐραστός "yearned for" and ἀγαπητός "beloved" apart everywhere else, and this site blurs the very pair the passage turns on. Should be "but of those yearned for".

**weak 18. dn-006 p0348.03, p0348.14.** φρουρὰ καὶ ἑστία "keeping, and hearth", and φρουραί "keepings". dn-002 p0298.40 renders the same pair "guard and hearth". φρουρά has no ruling; one English is wanted.

**weak 19. dn-006 p0349.02 / p0349.05.** εἰδοποιεῖ "gives form", εἰδοποιία "form-giving", against dn-004 p0323.34 and dn-009 p0358.02 εἰδοποιός "form-making". One root has two Englishes.

**weak 20. dn-009 p0357.11.** ἐπὶ πρόνοιαν τῶν καταδεεστέρων "providence for the inferior", against dn-008 p0356.03 τῆς προνοίας τῶν καταδεεστέρων "the providence of the inferior". The genitive is objective, so "for" is right, and it should be used in both places.

**weak 21. dn-002 p0298.18.** ὡς ὄντα "as being" is lower case, beside capitalised names (ὁ ὤν "He Who Is", § 18). This is inconsistent with § 20's capitals.

## 4. Omissions and additions

**weak 22. dn-003 p0320.25.** τὰ αἰτιολογικὰ πάντα "all the causal names": "names" has no Greek word behind it (CARD). Should be "all the causal ones".

**weak 23. dn-004 p0323.11 and p0325.39.** τῷ κλεινῷ καθηγεμόνι / τοῦ καθηγεμόνος "our illustrious guide", "of our guide". There is no ἡμῶν (CARD: no supplied "our"); compare dn-001 p0296.18, where ἡμῶν stands. Should be "the illustrious guide", "the guide".

**weak 24. dn-010 p0360.12.** κατὰ τὸ ὅλως αὐτοῦ μετέχειν "according to their partaking of it at all". "their" is supplied. Should be "according to the partaking of it at all".

**weak 25. dn-011 p0363.39–41.** καὶ τοῦ καλοῦ καὶ ἀγαθοῦ ἐφίενται, τοῦ εἶναι, καὶ ζῇν, καὶ νοεῖν, τῶν ὄντων ἐφιέμενοι
- English: "longing for the being, and living, and thinking, of beings"
- What is wrong: τῶν ὄντων is the object of ἐφιέμενοι. It answers τοῦ μὴ ὄντος ἐφιέμενοι, τοῦ κακοῦ ἐφίενται four lines on (longing for beings, they long for the Good; longing for non-being, they long for evil). The English turns it into a possessive and loses the antithesis. τὸ εἶναι near τὸ ὄν is also "to be" by the ch. 5 decision.
- Proposed: "longing for to be, and to live, and to think: longing for beings".

## 5. Notes, incl. Scripture

**note 1. dn-002 n.16.** It calls τὰ ἅγια τοῖς ἁγίοις "the deacon's cry before communion". In the Byzantine liturgy this is the priest's exclamation. The note also annotates something the text does not name (CARD).

**note 2. dn-003 n.20.** "The plate's διαερέσεως is read διαιρέσεως". checked/ prints διαιρέσεως; διαερέσεως is the machine reading in the scaffold. As written, the note attributes a misprint to Migne. It should say "the machine reading's".

**note 3. dn-004 n.6.** It glosses θεοπλαστία as "of the same root as διεπλάττετο, 'he was fashioned'". After the addenda sweep the English reads "he was moulded", so the note contradicts its own text. It falls with gloss 6.

**note 4. dn-007 n.2 (διαιρετέον).** The procedure is right: the print has no α-, it is translated, and § 9 (a) applies. The rationale is not. The note says the Beautiful and beauty "are told apart in the cause, as the next sentences tell them apart". But the γάρ-sentence (ταῦτα γὰρ ἐπὶ μὲν τῶν ὄντων ἁπάντων εἰς μετοχὰς καὶ μετέχοντα διαιροῦντες) is the μέν-limb of a contrast. In beings we divide them into participation and participant. The δέ-limb (Τὸ δὲ ὑπερούσιον καλὸν κάλλος μὲν λέγεται … ) gives the one cause both names at once. The sense the γάρ expects is that they are *not* divided in the cause. This is the site a reader of the negations will check first. The note should say plainly that the print is kept and the argument pulls toward a negative, rather than offer a construal the next sentences do not bear out.

**note 5. dn-008 n.10.** It says the quotation of Gal 2:20 is "given in Dionysius's order of words". The English is not in his order: it adds a second "I" (neg 2). NT is unverified on disk.

**note 6. dn-009 n.11.** It says the plate prints φύσικὸν, a misprint corrected under § 9 (c). checked/ prints φυσικόν, and the scaffold's own record (dn-009.md, the p0357.09 line) says the line was "kept … φυσικὸν … plate read (Kraken «φύσικὸν …»)". The second accent is the machine's, not Migne's. The note accuses the plate of a misprint it does not have. Delete it, or recast it as an OCR remark. This is the same class as note 2.

**note 7. dn-011 n.1.** «to keep their own rule» puts guillemets round an infinitive (τηρῆσαι) where Jude 6, as the note itself quotes, has μὴ τηρήσαντας. Either narrow the guillemets to «their own rule» or say in the note that Dionysius adapts. NT is unverified on disk.

**weak 26. dn-010 p0362.05 and n.6.** ὥστε οὐκ ἐν Θεῷ τὸ κακόν, καὶ τὸ κακὸν οὐκ ἔνθεον is rendered "so that evil is not in God, and evil is not in God." This follows the § 19 ruling (ἔνθεος "in God" here, with a T note). But the reader now meets the same clause twice and will take it for a dittography. n.6 explains the word but not the doubling. Either mark it ("and evil is not in-God") or have n.6 say that the repetition is Dionysius's.

**weak 27. dn-011 n.3.** "both negations are printed and kept, 'not ever'". οὐ μή(ποτε) is one emphatic negation and "not ever" is one English negation. The sense is right, but the note's count is loose.

**Scripture checked against Swete, correct as the notes say:**
- dn-002: Judg 13:17–18; Ex 3:14; Ps 135:2–3; Dan 9:24, 7:9, 2:34; Ps 117:22; Ezek 1:26–27; Ps 74:9; Ps 118:43 (omits ἕως σφόδρα, not marked as whole).
- dn-003: Ps 142:10 (Swete τὸ ἅγιον, as the note says); Ex 3:14; Ps 101:28; Ps 103:30.
- dn-004: Ps 81:6.
- dn-006: Gen 1:16.
- dn-008: 2 Kgdms 1:26 (Swete's wording quoted in n.8, and rightly not set as a quotation); Ex 20:5, 34:14 (θεὸς ζηλωτής, n.12).

**Unverified on disk:**
- NT: dn-001 n.4 1 Cor 2:4, quoted without ἀνθρωπίνης, cf. Migne's c1.100; dn-005 Heb 5:14, Gal 1:19, 2 Cor 13:4; dn-007 Luke 7:47, Phil 3:13; dn-008 Rom 11:36, 1 Tim 6:16, Gal 2:20, 2 Cor 5:13; dn-010 Matt 7:18; dn-011 Jude 6.
- dn-008 Prov 4:6, 8 and Wis 8:2: the notes say so themselves.

## 6. OCR tables and checked/

No finding. checked/ with the patches agrees with the English at every site I read, except where a note claims a plate reading that checked/ does not have (notes 2 and 6). Those two have a common cause: **a note written from the scaffold's machine reading rather than from checked/**. A sweep of DN notes for "the plate prints" against checked/ would find any others.

## 7. Glossary and card

**weak 28. ἀλλοίωσις is ruled two ways in GLOSSARY.md.**
- Line 574 (§§ 15–16 table) gives ἀλλοίωσις "change", ἀλλοιωτός "alterable".
- Line 751 sets μεταβολή "mutation" against an "ἀλλοίωσις alteration-class".
- Line 673 gives "alteration" to ἑτεροίωσις.

The DN English follows line 574 ("change": dn-006 p0347.25, dn-010 p0362.09 μεταβολὴν … καὶ ἀλλοίωσιν "mutation and change", dn-009 and dn-011 ἠλλοιώθη "was changed"), and I count that as compliant. But one root then has "change" for the noun and "alterable" for the adjective. The glossary should say which English the noun takes.

**weak 29. ὅλως in a positive clause.** dn-006 p0349.13 ὅλως ἀναλλοιώτου "at all unalterable". § 19's "at all" is idiomatic in negatives and summaries but not English in a positive. § 20 allows "wholly" only against ἐν μέρει. A ruling is wanted, for example "altogether", in line with πάντως "altogether where it measures".
