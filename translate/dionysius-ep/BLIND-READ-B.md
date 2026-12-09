# Blind read B: *Letters*, ep-004 to ep-007

Reader B, blind, 2026-12-09. Chunks ep-004 to ep-007: Letter VIII from col. 1093 to its end, Letters IX and X (p-0547:1 to p-0560:8, about 3,650 Greek words). Every sentence was read Greek against English.

**Read against:**
- the checked Greek, `raw/kraken/dionysius-ep/checked/p-0NNN.txt`, with `verify/GREEK-PATCHES.tsv` and `verify/RESTORED-LINES.tsv` applied. The scaffolds were diffed line by line against checked/ and checked/ governs where they differ (56 lines differ, all OCR-level; the two that touch the English, p0555.06 ἰτέον and p0555.49 ὑγρά; ταύτας, are rendered as checked/ has them);
- Migne's variants in `notes/result-1.jsonl` (c1.93 to c2.70, every one checked against the English);
- `translate/dionysius/CARD.md`, `GLOSSARY.md` §§ 1–26 whole, `translation-style.md` (Pattern 7a, Pattern 17, the negation rule).

**Read blind:** I did not open PLATE-FIXES, HARMONISE, IMAGE-CHECK*, reports/, MATERIAL.md, or any published English.

**Scripture:** LXX against Swete (`~/wpb/data/swete-corrected/`, Swete's numbering). The NT was checked against SBLGNT, which is on disk at `~/wpb/raw/SBLGNT/data/sblgnt/text/` (ep-006 n.11–12 already cite it). Proverbs, Numbers, Deuteronomy, 3 Kingdoms and the Song are not on disk: unverified on disk.

**Classes** (as the brief): **err**, **neg**, **gloss**, **note**, **weak**.

## Summary

| chunk | Greek span | negations | α-privatives | err | neg | gloss | note | weak |
|---|---|---|---|---|---|---|---|---|
| ep-004 | p0547.01–p0550.48 (Ep. VIII, end) | 45 / 45 | 34 / 34 | 2 | 0 | 2 | 6 | 7 |
| ep-005 | p0552.03–p0554.50 (Ep. IX a) | 11 / 11 | 20 / 20 | 0 | 0 | 0 | 0 | 4 |
| ep-006 | p0555.01–p0557.31 (Ep. IX b) | 9 / 9 | 20 / 20 | 0 | 0 | 2 | 0 | 4 |
| ep-007 | p0559.03–p0560.08 (Ep. X) | 4 / 4 | 4 / 4 | 0 | 0 | 0 | 2 | 2 |
| **total** | | **69 / 69** | **78 / 78** | **2** | **0** | **4** | **8** | **17** |

Notes counted once where they cover several chunks (note 6, note 7 and note 8 span ep-004 and ep-007).

**Negations: no fault.** All 69 negations the Greek prints are in the English, each in its place and with its polarity. None is added. The two idiomatic carries are correct: ὡς οὐκ ὤφελον "as I would I had not" (p0548.02), and ὅσον οὔπω "all but" (p0550.16). The triple οὐδὲν ἐν οὐδενὶ κατ᾿ οὐδέν (p0555.37) is carried word for word: "nothing in nothing in no respect". Not counted as negations: Καὶ μήν (p0553.53), and privative compounds (listed separately below).

**α-privatives: no fault.** All 78 are rendered as privatives or with a negative sense. One is rendered with a positive word: ἀτρεμῆ "steady" (p0556.10), which keeps the sense ("unshaking"). It is listed for the record only.

**Pattern 17.** Thou/thee/thy is used for Demophilus (ep-004), for Titus (ep-005, ep-006: Ἐπιζητήσεις "thou wilt seek", μετελεύσῃ, εὑρήσεις), and for John (ep-007: σε, σοι, σῆς, ἀφεθήσῃ). "You" is used for every plural: ὑφ᾿ ὑμῶν p0555.05, ὑμῖν p0557.18, ὑμῶν p0557.22, ὑμᾶς p0559.29, .32, .36, ὑμῖν αὐτοῖς p0560.03. Imperatives are bare (Χαῖρε "Hail", ὅρα "see", μὴ γελάσῃς "do not laugh"). Αὐτός … ἀφόριζε p0547.26 is "Thou thyself … mark off"; αὐτός supports it. Compliant.

**§ 9 / § 22 / § 16 (variants).**
- Four sites follow Migne's apparatus, each with a T note giving the cycle.number: c2.9 συνοικίσαντες (ep-004 n.37), c2.51 ἐφιεμένη (ep-006 n.3), c2.58 ἀγαθότητι (ep-006 n.9) and c2.69 ὕστερον (ep-007 n.10). In each the print is a Greek word that does not construe, so (b) applies correctly.
- Every other variant from c1.93 to c2.70 was checked against the English, and the English translates the print. There is one exception that looks like a silent follow: c2.20, at weak 6.
- The cited variants were checked against result-1.jsonl: c2.5, c2.9, c2.15, c2.37, c2.38, c2.39, c2.51, c2.58, c2.65, c2.69. Every reading and siglum is quoted correctly. The "no variant is printed" claims (ep-005 n.24, ep-006 n.16) are true.

**Column anchors.** These were checked against the scaffold page headers: [1093] [1096] [1097] [1100], [1104] [1105] [1108], [1109] [1112] [1113], [1117] [1120]. All are present, in order, and at the right break. Two are one or two words off, which is harmless: [1105] sits after "records", and [1113] sits after "the many".

## 1. err

**err 1. ep-004 p0548.32–34.** The plural verb's subject is made "these things"; the disciples are left hanging.
- Greek: ταῦτα γὰρ ἀκούοντα τὸν Ἰησοῦν οὐκ ἤρεσκον, οἱ τοῦ πραέος τότε καὶ ἀγαθοῦ πνεύματος ἀμέτοχοι μαθηταί.
- English: "for these things did not please Jesus as he heard them, the disciples then unpartaking of the meek and good spirit." Note 24: "οἱ … ἀμέτοχοι μαθηταί stands loose in the nominative".
- What is wrong: the nominative οἱ … μαθηταί is not loose. It is the postponed subject of the plural ἤρεσκον, the only finite verb, and ταῦτα is the object of ἀκούοντα ("as Jesus heard these things"). The English makes ταῦτα the subject and leaves the disciples with no verb. That changes who displeased Jesus: in the Greek it is the disciples, not "these things". This is Pattern 7a, reference mis-bound, and note 24 then misdescribes the Greek.
- Proposed: "for, as Jesus heard these things, they did not please him, the disciples who were then unpartaking of the meek and good spirit." Note 24 to say that the nominative is the postponed subject of ἤρεσκον.

**err 2. ep-004 p0549.34–35.** "until today" misreads ἄχρις οὗ τὸ σήμερον, which is the Hebrews phrase.
- Greek: καὶ μὴ διαλιπεῖν νουθετοῦντα διὰ βίου παντὸς, ἄχρις οὗ τὸ σήμερον.
- English: "and not to leave off admonishing them through all his life, until today".
- What is wrong: the phrase is Heb 3:13, ἄχρις οὗ τὸ Σήμερον καλεῖται (SBLGNT, on disk), "as long as it is called Today". Dionysius drops καλεῖται, but ἄχρις οὗ with an understood present still means "as long as". In English, "until today" means "up to the present day". That clashes with "through all his life", and it is not what the Greek says. There is also no S note.
- Proposed: "through all his life, as long as there is a today", with an S note "cf. Heb. 3:13 (ἄχρις οὗ τὸ Σήμερον καλεῖται; SBLGNT)".

## 2. neg

No faults. Every site is listed here; each was checked in the English.

**ep-004, 45.**
- p0547: .06 μή · .12 εἰ μή · .13 οὐκ · .18 οὐκ · .19 μή · .32 οὐ · .36 οὐκ οἶδ᾿ · .38 εἰ μή · .45 οὐ · .47 οὐκ · .49 οὐ.
- p0548: .01 εἰ μή · .02 οὐκ ὤφελον · .02 οὐκ ἄν · .04 οὐκ · .05 οὔτε · .14 μή · .14 μήτε · .23 οὐχ · .26 οὐκ · .26 μή ("unable") · .28 Οὐκ · .28 οὐδέ · .30 οὐκ · .31 οὐδ᾿ · .32 οὐκ · .36 οὐ · .38 οὐ · .44 Μή · .45 μή.
- p0549: .01 μηδέ · .03 οὐ πάντως · .15 μή · .20 μή · .25 οὐδέ · .26 μή · .34 μή · .39 μή · .39 οὐκ οἶδ᾿ · .45 οὐδέ · .47 οὐκ εὐαγῶς · .48 οὐκ.
- p0550: .16 ὅσον οὔπω ("all but") · .31 μή · .43 μή.

**ep-005, 11.** p0552.13 οὐκ οἶδα · .30 οὐκ · p0553.24 οὐκ · .36 Μή · .39 μή · .53 οὐδέ · p0554.07 οὐ μόνον · .29 οὐ · .34 μηδέ · .37 οὐ μόνον · .50 μή.

**ep-006, 9.** p0555.04 μή · .37 οὐδέν · .37 οὐδενί · .37 οὐδέν · .40 οὐδαμῶς · .41 οὐδέ · .45 οὔτε · .45 οὔτε · p0556.30 οὐκ ἄλλο.

**ep-007, 4.** p0559.17 οὐδέ · .29 οὐκ ἄν ποτε · .33 οὐκ ὀρθῶς · .37 οὐδέ.
- On .33: the plate's comma falls after οἰομένους and before οὐκ ὀρθῶς. The English gives "and suppose, not rightly, that they confine". This is a defensible scope, and either reading keeps the sense.

**α-privatives, 78.** All are rendered as privatives or with a negative sense.

ep-004, 34:
- p0547: .06 ἀδικείτω "wrong" · .11 ἀσεβεῖν "act impiously" · .14 ἀδικούμενον "wronged" · .16 ἀσεβῆ "impious" · .16 ἄδικον "unjust" · .17 ἀταξίαν "disorder" · .17 ἀκοσμίαν "unadornment" · .24 ἄπιστος, .25 ἄπιστος "unfaithful" · .35 ἀσεβῆ "impious" · .43 ἀμείλικτον "implacable" · .47 ἀσεβεῖς "the impious".
- p0548: .09 ἀσθένειαν "weakness" · .18 ἀσεβοῦσιν "impious" · .20 ἀσεβείας "impiety" · .20 ἀνηλεῶς "pitilessly" · .27 ἀσθενείαις "weaknesses" · .27 ἄκακος "guileless" · .30 ἀζηλώτους "no object of zeal" · .34 ἀμέτοχοι "unpartaking".
- p0549: .01 ἀδικεῖν "wrong" · .05 ἀτιθάσσων "untamed" · .12 ἀνημέροις "savage" · .18 ἀμέτοχος "unpartaking" · .28 ἀπίστων "unbelievers" · .30 ἄθεον "godlessness" · .37 ἀλόγως "without reason" · .49 ἄθεοι "godless".
- p0550: .02 ἀνηλεῶς "pitilessly" · .10 ἀπείρων "infinite" · .17 ἀστασίας "instability" · .27 ἄκοντες "unwilling" · .30 ἀμελεῖν "neglected" · .32 ἀδυνατήσαντα "being powerless".

ep-005, 20:
- p0552: .15 ἀνήκοος "unhearing" · .18 ἀτοπίαν "absurdity" · .18 ἀτελέσι "imperfect" · .22 ἄβατον "untrodden" · .22 ἀπιστοῦμεν "disbelieve" · .35 ἀπιθάνου "unpersuasive".
- p0553: .24 ἀδικίᾳ "wronging" · .32 ἀμερίστων "unpartitioned" · .32 ἀμορφώτων "unshaped" · .33 ἀτυπώτων "without impress" · .38 ἀθεάτου "unseeable" · .50 ἄρρητον "unspeakable" · .52 ἀδιδάκτοις "untaught".
- p0554: .07 ἄχραντα "unstained" · .09 ἀμέριστον "unpartitioned" · .11 ἀπαθές "impassible" · .22 ἀοράτων "invisible" · .25 ἀχράντως "unstainedly" · .28 ἀφανῶν "unseen" · .34 ἀτιμάζειν "dishonour".

ep-006, 20:
- p0555: .07 ἀτέλειαν "imperfection" · .08 ἀσθενές "the weak" · .11 ἀτελοῦς "what is imperfect" · .25 ἀνάρχου "without beginning" · .25 ἀτελευτήτου "without end" · .27 ἀκινήτῳ "unmoved" · .28 ἀνεκφοιτήτῳ "without departing" · .41 ἀκινήτου "unmoved".
- p0556: .04 ἀδιαίρετον "undivided" · .10 ἀτρεμῆ "steady" (positive word; sense kept) · .18 ἀφθόνων "ungrudging" · .18 ἀνεκλείπτων "unfailing" · .27 ἄφατον "unsayable" · .27, .32 ἀμετρίαν, .38 ἀμετρίας "measurelessness" · .28 ἀσύμμετρος "incommensurate".
- p0557: .01 ἀπήμονα "unharmed" · .04 ἄφθονον "ungrudging" · .13 ἀκοινώνητον "without communion".

ep-007, 4: p0559.14 ἄδικοι "unjust" · .17 ἀοράτων "invisible" · .27 ἀπαθείᾳ "impassibility" · .32 ἀδικοῦντας "wrong".

## 3. gloss

**gloss 1. ep-004 p0550.07 χῶρος.**
- English: "region": ἐκ τοῦ οὐρανίου χώρου "from the heavenly region".
- § 17 rules χῶρος "place". § 26 flags this very site and leaves it unruled, because τόπος "place" stands in the same parenthesis.
- Proposed: the coordinator rules. "region" reads well and avoids a collision with τόπος. If kept, it needs a § 26 row and a T note.

**gloss 2. ep-004 p0547.40 ὥρα.**
- Greek and English: καὶ ὥρα σοι … ζητῆσαι, "it is time for thee to seek".
- § 26 rules ὥρα "hour". The idiom ὥρα + infinitive means "it is time", and "hour" would mislead here.
- Proposed: keep "time", and add the idiom to § 26 as a sense rule.

**gloss 3. ep-006 p0556.03–04 δυνατός.**
- Greek: κατὰ ἑστῶσαν καὶ δυνατὴν καὶ ἑνιαίαν … γνῶσιν, rendered "standing, and powerful, and unitary … knowledge".
- § 18 rules δυνατός "possible / able by sense", and "powerful" is § 23's word for ἐνδύναμος.
- Proposed: "strong". The sense is the strong knowledge of Heb 5:14, where the solid food belongs to the mature. Or rule "powerful" for δυνατός of knowledge.

**gloss 4. ep-006 p0556.41 βασιλεία.**
- Greek and English: τὰ ἐν τῇ βασιλείᾳ τοῦ Θεοῦ τῶν ὁσίων συμπόσια, "the symposia of the hallowed in the kingdom of God".
- § 20 rules βασιλεία "kingship", with "kingdom" only in a Scripture quotation meaning a realm. This is a scriptural phrase, not a quotation, and the sense is a realm.
- Proposed: keep "kingdom", but add a T note naming § 20 and the realm sense (cf. Luke 13:29, 14:15). Otherwise the § 20 sweep will catch it.

## 4. note

**note 1. ep-004 n.24.** Wrong about the Greek: the nominative is the subject of ἤρεσκον (err 1).

**note 2. ep-004, at p0549.35.** An S note is missing for Heb 3:13 (err 2).

**note 3. ep-004 n.23.** It says of Elijah that "the disciples cite him at Luke 9:54". SBLGNT, on disk, has no Elijah there: ὡς καὶ Ἠλίας ἐποίησεν is a variant of the received text that SBLGNT leaves out.
- Proposed: "the disciples' words at Luke 9:54 recall him; some manuscripts add ὡς καὶ Ἠλίας ἐποίησεν (not in SBLGNT)".

**note 4. ep-004 n.22, n.23.** Both cite Numbers (25:11; 25:7–13) without "not checked against Swete" (§ 19). ep-003 marks Numbers so at every site.

**note 5. ep-004 n.29.** "Carpus: a hierarch in Crete". The Greek says only ὁ ἱερὸς Κάρπος, a man who celebrated the rites of the mysteries; it does not name his order.
- Proposed: "a holy man of Crete who celebrated the mysteries; the name at 2 Tim. 4:13 (SBLGNT)". Note 31's claim that the ἱλάριαι ἡμέραι are "the festal days of the newly baptised" is likewise an inference the text does not make. Either say "perhaps", or drop it.

**note 6. «» around Migne's apparatus (§ 22: «» is for Scripture only).**
- ep-004 n.37 has «lege συνοικίσαντες, ut habet D.», and ep-007 n.10 has «ὕστερον». Both should take plain "…".
- The same quotation also stands in the ep-004 OCR row p0549.04.

**note 7. Note numbers out of text order.**
- ep-004 [^36] stands between [^16] and [^17], and [^37] between [^26] and [^27].
- ep-007 [^10] comes before [^9].
- Proposed: renumber in text order. CLAUDE.md's anchoring rule is kept (every marker is in its sentence), but a reader meets 16, 36, 17.

**note 8. OCR tables (no English effect).**
- (i) The four § 9 (b) sites are typed `doubt`: ep-004 p0549.04, ep-006 p0555.19 and p0556.11, ep-007 p0560.03. The card's kind for Migne's own misprint, followed with a T note, is `print`.
- (ii) Six image-check annotations say "checked/ keeps the OCR form", but checked/ now carries the repair. They predate the hand repairs:
  - ep-004 p0547.30, where checked/ has εἴ;
  - ep-005 p0553.35, where checked/ has Θεοειδῆ πάντα (two rows);
  - ep-005 p0553.38 ἀποῤῥήτου;
  - ep-005 p0553.40 ἀνακαλύπτεσθαι;
  - ep-007 p0559.34 ἀφεμένους.
- The English is right at all six sites.

**Scripture checked and correct.**
- Swete: Isa 22:4 · Jer 2:12, 2:13, 8:21, 18:6 · Ps 11:7, 32:6, 43:24, 44:2, 55:14, 77:65, 109:3, 114:9, 118:140 · 4 Kgdms 1:10 · Gen 6:4, 11:4 · Mal 3:2 · Hab 3:8 · Dan 7:9 (both versions) · Isa 42:2.
- SBLGNT: Heb 2:17, 4:15, 5:2, 5:14, 7:26, 9:7, 12:23, 12:29 · Matt 12:19, 13:34, 18:12, 18:32 · Luke 12:37, 15:4–5, 16:10, 23:34 · 1 John 2:2 · Acts 13:10, 17:34 · 1 Tim 3:5 · 2 Tim 2:25, 4:13 · 1 Thess 4:17 · John 1:18 · Rom 1:20 · 1 Cor 15:23.
- Every «» in ep-004 and ep-006 is verbatim, or case-adjusted with a note: Jer 2:12, Heb 4:15, Matt 12:19, 1 John 2:2, Acts 13:10, Heb 12:23.
- Unverified on disk: Prov 9, Num 25, Deut 4:24, 3 Kgdms 22, the Song. Each S note says so, except Numbers (note 4).

## 5. weak

**weak 1. ep-004 p0547.41.**
- Greek: καὶ Θεὸν ζητῆσαι, καὶ ἱερέας ἑτέρους.
- English: "to seek both another God and other priests".
- ἑτέρους agrees with ἱερέας; "another" before God has no Greek word.
- Proposed: "to seek both a God and other priests". Or keep it, with a T note that ἑτέρους is read with both nouns.

**weak 2. ep-004 p0547.44.**
- Greek: ἡμεῖς αὐτοὶ πρὸς τὸ πάντη ἅγιον ἀποτετελέσμεθα.
- English: "have we ourselves been rendered unto the in-every-way holy".
- This is stiff to the point of obscurity.
- Proposed: "have we ourselves been rendered in every way holy", or "been brought to completion, to the in-every-way holy".

**weak 3. ep-004 p0548.30.**
- Greek: σου τὰς ἀζηλώτους ὁρμάς.
- English: "thy impulses, no object of zeal".
- The adjective is attributive. The § 23 English ("no object of zeal", from DN's predicate use) reads here as an apposition.
- Proposed: "thy impulses, that are no object of zeal".

**weak 4. ep-004 p0549.03.**
- Greek: ἐκείνους μὲν οὐ πάντως ἔδρασαν ἅπερ ἠθέλησαν.
- English: "did not altogether do to those what they wished", then "they will be full".
- The aorist is gnomic. The English past tense, set against the future that follows, makes it read as a story about particular people.
- Proposed: "do not altogether do to those what they wish".

**weak 5. ep-004 p0549.45–47.**
- Greek: διανίσταται μὲν οὐδὲ τῶν ὕπνων αὐτῶν … ἔξω ταραχῆς παραπολαύσας.
- English: "he rises, not having enjoyed even his sleeps themselves, many as they were and ever cut off, without disturbance".
- With the comma, "without disturbance" can be read with "rises". It belongs inside the negated participle: he did not enjoy his sleep free of disturbance.
- Proposed: "he rises, not having enjoyed even his sleeps themselves, many as they were and ever interrupted, free of disturbance".

**weak 6. ep-004 p0549.46.**
- Greek: ἀεὶ ἐγκοπτομένων.
- English: "ever cut off".
- The print ἐγκόπτω means "cut into, interrupt". "Cut off" is the sense of variant c2.20, ἐκκοπτομένων (Ch. S. P.), so the English reads as a silent follow of the variant (§ 16).
- Proposed: "ever interrupted".

**weak 7. ep-004 p0547.35, p0547.43.**
- Greek: Περὶ δὲ τῆς εἰς τὸν ἄνδρα … ἀπανθρωπίας, and τῆς φίλης ἀπανθρωπίας.
- English: "thy inhumanity toward the man", and "thy dear inhumanity".
- Neither phrase has a σου. The card says to supply no "thy".
- Proposed: "the inhumanity toward the man", and "the dear inhumanity". φίλης may carry "thine own" in sense, but then say so in a T note.

**weak 8. ep-005 p0552.16–17.**
- Greek: πάσας … τὰς τῶν λογίων περὶ Θεοῦ δοκούσας εἶναι τοῖς πολλοῖς τερατολογίας.
- English: "all the tales of portents of the oracles about God, as they seem to the many to be".
- The English asserts "tales of portents" and then hedges. In the Greek, τερατολογίας is the predicate of δοκούσας εἶναι.
- Proposed: "all the things of the oracles about God that seem to the many to be tales of portents".

**weak 9. ep-005 p0552.35.**
- Greek: τὰ γὰρ ἐκτὸς αὐτῆς.
- English: "for the things outside it".
- This reads as "things other than the sacred fashioning". What is meant is its outside, the surface that the hidden comeliness within (p0553.33–34) is set against.
- Proposed: "for its outward parts", or "the things on the outside of it".

**weak 10. ep-005 p0553.17–18.**
- Greek: πεπωκότα, καὶ μεθύοντα.
- English: "having drunk, and drunk".
- This reads as a dittography.
- Proposed: "having drunk, and being drunk".

**weak 11. ep-005 p0552.27–28.**
- Greek: σεφθείημεν πηγὴν ζωῆς εἰς ἑαυτὴν χεομένην, καὶ ἐφ᾿ ἑαυτῆς ἑστῶσαν ὁρῶντες.
- English: "we would venerate a fount of life pouring into itself, and seeing it standing upon itself".
- ὁρῶντες governs both participles, and σεφθείημεν stands absolute. The English makes the fount the object of "venerate" and adds an "it".
- Proposed: "we would venerate, seeing a fount of life pouring into itself and standing upon itself". This is minor.

**weak 12. ep-006 p0555.07–08.**
- Greek: τὴν ἀτέλειαν αὐτῶν καὶ τὴν ἔνδειαν ἀποπληροῦσα.
- English: "fulfilling their imperfection and want".
- The § 14 "fulfil" (of a thing) makes the food bring the imperfection to completion, which is the opposite of the sense: it makes the lack good.
- Proposed: "filling up their imperfection and want". If § 14 binds, the coordinator should rule a sense exception for a lack as object.

**weak 13. ep-006 p0555.39–40.**
- Greek: ἀεὶ κατὰ ταὐτὰ καὶ ὡσαύτως ἔχων.
- English: "ever holding in the same respects and in the same way".
- ἔχω with an adverb is "be (so)", and "holding" has no object. The participle ἔχων at p0555.48 does have objects and is rightly "holding".
- Proposed: "ever being in the same respects and in the same way".

**weak 14. ep-006 p0556.37.**
- Greek: μεμεθυσμένος ἅμα καὶ ἐξεστηκώς ἐστιν ὁ Θεός.
- English: "God is at once drunk with and stood out of all things".
- "is … stood out of" is not English.
- Proposed: "God is at once drunk with, and has stood out of, all things whatever are good". This keeps § 23's "stand out (of)".

**weak 15. ep-006 p0557.05–08.**
- Greek: τούτου δὴ τοῦ εὐφραίνειν Ἰησοῦ καὶ ἀνακλίνοντος αὐτοὺς, καὶ διακονοῦντος, … καὶ … διανέμοντος ἅμα καὶ ἐπιρρέοντος.
- English: "of this gladdening, indeed, it is Jesus who makes them recline, and serves, … and apportions and at once pours in the fulfilment".
- The cleft "it is … who" adds an emphasis the Greek lacks and turns genitive participles into finite verbs, so "of this gladdening" is left with nothing to attach to. Also, ἐπιρρέω is intransitive ("flow in"), but "pours in" gives it the object.
- Proposed: "this gladdening being Jesus's, as he makes them recline, and serves, and gives as a gift the everlasting repose, and apportions the fulfilment of the beautiful things and at once flows in upon them". Note 14 to be adjusted to match.

**weak 16. ep-007 p0560.04–05.**
- Greek: Ἀξιόπιστος δὲ πάντως εἰμὶ τὰ προεγνωσμένα σοι ἐκ Θεοῦ, καὶ μαθὼν καὶ λέγων.
- English: "having both learned from God and saying the things foreknown for thee".
- ἐκ Θεοῦ stands with προεγνωσμένα, before the comma, as the agent ("foreknown for thee by God"). μαθών has no "from" of its own. The English moves God to Dionysius's learning.
- Proposed: "having both learned and saying the things foreknown for thee by God".

**weak 17. Supplied possessives.**
- ep-007 p0559.14: τὰ κατ᾿ ἀξίαν "what is according to their worth". "their" is not in the Greek, and the phrase is "what is according to worth" everywhere else in the letters.
- ep-006 p0557.11: καὶ τὴν ἐγρήγορσιν "and his waking". "his" is not in the Greek.
- Both break the card's rule against supplying a possessive. Drop the possessive in each.

## 6. Points checked and found sound (for the fixer, so they are not reopened)
- The ep-004 opening "beings, through the first, to the second is dispensed …" runs on correctly from ep-003.
- p0547.38–40 τοῦ καὶ ἡμῶν, rendered "alien to him, and to us": the construal and note 7 are right.
- p0548.04 τὸν ἀγαθὸν ἐπὶ πάντα Θεόν is attributive: "God, good toward all".
- The c2.5 punctuation (n.36) and the c2.9 follow (n.37) are both right.
- ep-004 n.28: δικαιωτοῦ construes as δικαιωτής, so § 9 (a) applies and the print is translated.
- ep-005 p0554.09 αὐτό, "this very thing" (n.19), translates the print, and the variant is quoted correctly.
- ep-006 p0555.44 μένων·: following the raised point is the § 22 (a) reading (n.6).
- p0555.49: checked/ has ὑγρά; ταύτας, and the English has the question.
- ep-006 n.16: ὑμῶν "your Symbolic Theology" translates the print.
- The four § 9 (b) sites each meet the test: the print is a word that does not construe, and the variant's word does.
- § 25 and § 26 rows were checked by lemma and all are kept: τὰ ὅλα the universe · ἀφορίζω set apart (persons) / mark off (things) · ἀφίημι let go, with ἄφεσις forgiveness · ἀγνόημα error of ignorance · ἰδιοπραγία · προέχω · στάσις faction · ἐμφανής evident · ἄφατος unsayable · θεραπεύω heal · δίκη penalty · καιρός season · ἀστασία instability · σέβομαι venerate · πηγή fount · ἀναγράφω record · θεογονικός of divine begetting · ἀπάτη / δόλος deception / deceit · θεολογέω theologise · εἰκός reasonable · κήρυγμα heralding · κατὰ τὸ κρεῖττον / χεῖρον · αἰτιάομαι blame · ἀνανεύω look up · ἀξία worth / dignities · ἀναπλασμός representation · ἐπιρροή / ἐπίρροια influx · πέρα further than · ὑπήκοος obedient · φιλάνθρωπος (predicate "lover of mankind", attributive "mankind-loving") · θεοπτεία God-seeing · ὑπάρχω + predicate "being".
