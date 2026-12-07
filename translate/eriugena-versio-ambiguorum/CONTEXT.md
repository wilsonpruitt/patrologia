# Eriugena's *Versio Ambiguorum* — context for a future run (written 2026-12-07, at the close of Maximus R4)

Queue item: `translate/ERIUGENA-QUEUE.md` **E6** (idno 9183, class C). This file is **not a go**: no run is planned or priced
here. It records what the Maximus *Ambigua* run (R4, `translate/maximus-ambigua/`) learned about Eriugena's Latin
version while the context was fresh, so the agents of a future *Collected Works of Eriugena* (a companion to the
Maximus series) do not have to rediscover it.

Wilson, 2026-12-07: *"think through Eriugena's translation of the Ambigua as a work in itself for a later collected works
of Eriugena, in the same series as the collected works of Maximus … leave some notes with the context about what is
unique about his version."*

Every claim below either cites a file in this repo or is marked **(verify)**: those are from general knowledge, not
checked this session.

---

## 1. What the work is, and where Migne prints it (TWO printings, and they differ in scope)

**The version.** Eriugena's Latin translation of Maximus's ***Ambigua ad Iohannem***, made at the command of Charles the
Bald. Its preface, addressed to Charles, says he had «nuper» (recently) translated Dionysius for him too. That makes
E6 later than E8, the *Versio operum S. Dionysii*. Eriugena translated **only the Ambigua to John**: our Amb 6–71, after
the letter to John. **The five Ambigua to Thomas (our Amb 1–5) are not in it.** PG 91 faces those with **Thomas Gale's**
version instead (`translate/maximus-ambigua/SWEEP.md` §5; the title note in Migne reads «Interprete Thoma Gale»).

| printing | where | what it holds | on disk |
|---|---|---|---|
| **PL 122.1193–1222B**, idno **9183** (Floss's edition) | Corpus Corporum TEI `sources/pl/tei/9183.xml` | **ONLY the preface + the first part:** 10,336 words, eight *capitula*, breaking off in Amb 10 at «… siccis pertransierunt vestigiis» = **PG 91 col 1117**, just before the *Contemplatio Moysis* (col 1118) | TEI (good text) |
| **PG 91, the column facing the Greek, cols 1061/1062–1417** | our own plates of PG 91 | **The WHOLE version**: the preface to Charles (pdf p. 585) and all of Amb 6–71 | `src/pg-latin/maximus-confessor-ambigua/0005–0047.md`, about **70,000 words** of archive.org OCR, a witness only and dirty (e.g. «quzxcunque», «æslimandæ», «Kyzico»). Page images in `raw/kraken/maximus-ambigua/pages/`. |

⚠ **The queue's "10,280 words" for E6 is Floss's fragment, not the version.** The whole of Eriugena's *Ambigua* is about
**7× larger** and exists in Migne only in PG 91. Scoping E6 is therefore a real decision for Wilson:
- (a) translate 9183 as PL 122 prints it, a fragment, saying so on the page; or
- (b) translate the whole version from PG 91's Latin column; or
- (c) both, with PL 122 as a collation witness for cols 1062–1117.

The ship convention ("one translation, one home": memory `reference_one-translation-one-home`) also decides where (b)
lives: `pl/122/…` or `pg/91/…`. Ask, don't assume.

**The two printings differ in their text.** The prefaces alone show it: PL «archiepiscopi Cyzici … quanto magis in
Graecis», against PG «archiepiscopo Kyzico (a) … multo magis in Graecis». PG 91 also carries lettered notes on the Latin
(«(a)», «(b)» …) that PL 122 lacks. So for cols 1062–1117 there are two printings to collate, and their differences are
not ours to resolve from one copy (CLAUDE.md, "a volume has more than one scan").

**Structure differs from our English numbering.** PL 122 numbers ***capitula***:
- Cap. I «Ex sermone de hospitalitate. In hoc: Parco ut cooperatori» = our Amb 6 (Gregory, Or. 14, Φείδομαι ὡς συνεργοῦ).
- Caps. II–V = the next lemmata.
- **Caps. VI–VIII are the SUB-HEADINGS of Amb 10**: «Quomodo est nimbus et velamen caro», «Quomodo voluptas fit», «Quomodo
  et quanti motus sunt animae».

Migne's Greek prints no numbers at all. Our English numbers Amb 1–71 by sequence, with Amb 26 ruled its own Ambiguum
(`maximus-ambigua/RUN.md`). A future run needs a **crosswalk** (capitulum ↔ Ambiguum ↔ PG column). Derive it from
`translate/maximus-ambigua/verify/SUBHEADS.tsv` (114 sub-headings, page and line) and `verify/GREEK-BREAKS.tsv` (all
breaks). Do not rebuild it from memory.

**Modern edition (verify):** É. Jeauneau, *Maximi Confessoris Ambigua ad Iohannem iuxta Iohannis Scotti Eriugenae latinam
interpretationem*, CCSG 18 (1988). It is under copyright: Zelzer rules apply (local verifier only, never transcribed or
republished; CLAUDE.md hard rule 3).

---

## 2. Why it is a work in its own right (what the R4 run actually saw)

R4 used the facing Latin only as a witness to the Greek; the English follows the Greek. Even so, 73 English notes cite
«Eriugena» by name, and about 93 more cite «the Latin» from am-005 on. They are collected in
`R4-NOTES-CITING-ERIUGENA.txt` beside this file (the 73 by name; grep `translate/maximus-ambigua/am-0*.en.md` for
`the Latin` for the rest). They show five things a translator of Eriugena must
know:

### 2a. His Greek manuscript was not Migne's, and sometimes it was better
- **p679 (Amb 21, col 1245C):** Migne's Greek lost a clause to an eye-skip, from one κόσμῳ to the next. Eriugena has it:
  «et quod in sensibili mundo **terra**, id in intellectuali mundo justitia est». Our English supplies it in brackets from
  him (Wilson's ruling, `maximus-ambigua/BLIND-FIXES.md` B5).
- **am-006 n18:** he **adds** a clause, naming those «who introduced to us the sacred knowledge of the divine mysteries»,
  that is absent from the Greek of both ed. Gal. and cod. Gud. (Gale's own note says so).
- **p750 (am-042 n21):** «fidei additamenta habens **et cognitionis**». The Greek, plate-read on two copies, has nothing
  for «et cognitionis».
- **Amb 70 lemma (am-046 n19):** his lemma is longer: «aliter accidit quin incrementum ex eo quod laudetur accipiat».

⇒ In an English of **Eriugena**, these are not errors. They are his text, and the English renders them, with a note
that the Greek (Migne) lacks them.

### 2b. Readings that imply a different Greek word, or a different division of the letters
These come from his manuscript, his eye, or scriptio continua. Each is in the cited note:

| place | Migne's Greek | Eriugena | implies |
|---|---|---|---|
| am-015 n12 | παίειν | *illusio* | παίζεσθαι |
| am-032 n16, col 1284 | ἐπιτροπὴν ἢ ἀποτροπήν | *advertunt aut avertunt* | ἐπιστροφὴν ἢ ἀποστροφήν |
| am-033 n16 | ἐπίσκηψον | *considera* | ἐπίσκεψαι |
| am-040 n17 | ὅλος καὶ ὅλῳ | *omnis in omni* | ἐν ὅλῳ |
| am-042 n17 | ὡς ἐσμεν | *dum ibi sumus* | ἕως |
| am-045 n22, col 1400 | ἐξουσίας | ***de** potestatis* | he kept the preposition ἐξ (the parallel *de materia*) but read the noun as ἐξουσία: a scriptio-continua reading of ἐξ οὐσίας. Ungrammatical Latin, and a telling one. |
| am-006 n2, col 1068 | λογίσαι (active λογίζω, «make rational») | *cogitando decenter* | he took it as λογίζομαι, «think» |

### 2c. Where he agrees with Migne's print against an easier conjecture, his Latin is evidence for the print
- **p716 (col 1312), ἀτιμιώτατα:** *ad ea quae vilissima sunt*. Wilson ruled the print stands, partly on this.
- **am-038 n16:** *libertati ac generationi*, with the noun as the print has it.
- **am-019 n13:** *alterum se antiquius non habet*.

### 2d. His literalism: word-for-word, even where the Latin will not construe
- *de potestatis* (above) and *libertati ac generationi* are the type.
- He keeps Greek words: *archetypiam* (am-032 n19) for ἀρχετυπία.
- An English of Eriugena must decide early whether it renders his Latin **as Latin** (smoothing what does not construe) or
  **as a window on his Greek**. This is the central convention question for E6 and E8. Pilot it on a few columns before
  any volume run, as the Maximus print edition's translation-convention pilots were done (memory `maximus-print-edition`).

### 2e. Where the Greek is hardest, he paraphrases
- am-015 n37 (ἤπερ τούτοις)
- am-021 n19 (τὸ δεινῶς, οἶμαι → *didicit animam … perfecte solutam esse*)
- am-008 n23 (*per virtutes etiam id famulari Deo efficit*)

Expect his paraphrase exactly where the Greek is corrupt or hard. These are good places to see what he understood.

---

## 3. His vocabulary: a starter crosswalk (from the R4 notes; extend it, don't trust it blind)

| Greek (R4 English) | Eriugena | note |
|---|---|---|
| ὁ Λόγος / λόγος | ***Verbum*** for the Son (am-009 n7); ***Sermo*** (am-045 n31, am-043 n9/n22); ***ratio*** (am-017 n4/n7, am-018 n4/n9); ***Scriptura*** (am-035 n10, am-036 n8) | He disambiguates λόγος *by choosing a word*, which is exactly the place where our English needed a T note. His choice is a datum about how he read each place; it is not always ours (am-017: ours «the Word», his *ratio*). |
| κατ᾿ ἐπίνοιαν (in conception) | *cogitatione* | am-037/039 (B7 F2) |
| ἀφορίζω (mark off) | *excommunicare* | am-012 n39 |
| θέσις | *per consilium ac voluntatem* | am-026 n25 |
| ἐδικαίωσε αὐτόν | *justificavit* | am-014 n8 |
| οὐκ ἔτι | *nondum* | blind read B2, rejected candidate (col 1081) |
| ἀρχετυπία | *archetypiam* | kept as Greek |
| μέλος / μέρος | *portio … et pars* | am-009 n17 |

Our Maximus term rulings are in `translate/maximus-ambigua/GLOSSARY.md` § XII and `SWEEP.md` §1. **The two Englishes
should share a glossary where Eriugena's Latin is a calque of the same Greek term**, which was the queue's original reason
for running E6 beside R4. Where his Latin word *differs in sense* (*excommunicare*, *Sermo* for the Son), the English of
Eriugena renders his word, not Maximus's.

---

## 4. What a future run inherits for free (and should not redo)
- **The plates.** The whole PG 91 Latin column is on our 600 dpi page images (`raw/kraken/maximus-ambigua/pages/`,
  pp. 585–771; **the Latin is the RIGHT column on ODD pages, LEFT on EVEN**, the mirror of the Greek), plus two more
  copies:
  - BIM `raw/pg-alt/091--bim-1860.pdf`, page = (colLeft+1)/2;
  - HARV `raw/pg-alt/091--harvard-hopf.pdf`, +27 then +10 more from about col 1300;
  - the column map in `translate/maximus-ambigua/IMAGE-CHECK-BRIEF.md`.

  No new scan is needed.
- **The ink damage.** Damaged columns are listed on the cruces page and in `IMAGE-CHECK.tsv` (`?` verdicts «blotted»).
  The *Latin* columns opposite them were not surveyed.
- **Migne's notes on the Latin.** The `lettered` series in `translate/maximus-ambigua/notes/result-*.jsonl` has 54 notes,
  read from the plates and listed on the cruces page. Some are Gale's (p564–584); the rest annotate Eriugena's Latin.
- **The English of the Greek**, aligned to the same columns: `src/english/maximus-confessor-ambigua/`. An Eriugena
  translator can read Maximus's sense opposite every Latin sentence.
- **PL 122's witness work** is in `data/briefs/PL122-WITNESSES.md` and `PL122-ERIUGENA-GAP-MAP.md` (class C). It covers
  the PL printing only.

⚠ **Do not reuse the `src/pg-latin` OCR as a text.** It is archive.org OCR, never corrected, and it was used only as a
witness. A Latin run needs its own OCR (Kraken or the PL 122 TEI for cols 1062–1117) and its own plate check, under the
same exhaustiveness rule as everything else (CLAUDE.md, "BIAS TO EXHAUSTIVENESS").

## 5. Decisions

**⭐ WILSON RULED 2026-12-07 (scope):** *"translate PL 122 as is, but the full Ambigua for the print readers' edition."*
- **migne.app:** E6 = idno 9183 **as PL 122 prints it**: the preface plus capitula I–VIII, to PG col 1117, shipped at
  `pl/122/…` like the other PL 122 works, with the page saying it is Floss's fragment of a longer version.
- **Print reader's edition (the Eriugena collected works):** the **whole** version, translated from PG 91's Latin
  column (Amb 6–71, about 70K words), with PL 122 as a collation witness for cols 1062–1117.
- Still open: whether the full version also goes online (one translation, one home); the convention (3); the order (4).

Earlier questions, kept for the record:
1. **Scope of E6:** PL 122's fragment (9183), the whole version from PG 91, or both? (§1)
2. **Home:** `pl/122/` or `pg/91/`? If the whole version is translated, it is one translation with one address.
3. **Convention:** render Eriugena's Latin as Latin, or as a window on his Greek? Pilot first. (§2d)
4. **E8** (the Dionysius version) goes **before** E6 in time of composition (the preface's «nuper»). Should the series
   order follow that?
