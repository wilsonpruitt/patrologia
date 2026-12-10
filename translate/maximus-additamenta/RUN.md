# RUN — Maximus queue R5: the *Additamenta* (Epifanovich 1917, CPG 7707) — print vol. IV only

Opened 2026-12-10 (Opus coordinator). **Wilson 2026-12-10: "Opus go"** on the stated burn (≈1.5M for R5; the print build of
vols II–IV + vol. I revision ≈3–5M, also Opus). Scope = `../MAXIMUS-CANON.md` §3a as proposed (stated to Wilson in full
before the go; no objection).

## Source
`raw/epifanovich-1917/epifanovich-1917.pdf` (gitignored; original in ~/Downloads). S. L. Epifanovich, *Materialy k izucheniyu
zhizni i tvorenii prep. Maksima Ispovednika*, Kiev 1917. **Public domain** (1917; Epifanovich †1918). 126 pdf pp., no text
layer, two book pages per pdf page (pdf 20 = pp. 12–13; pdf 120 = pp. 210–211) with a drift: calibrate against the printed
page numbers before any read. Because the book is PD, a working Greek transcription may be committed (unlike Declerck/Canart).
Epifanovich's Russian introduction and notes are NOT translated; we translate the Greek texts only. A one-line note may report
a fact from his apparatus with a page citation (ruling of 2026-12-08).

## Scope (CANON §3a)
- **Translate, new:** Add. 9 *De divina inhumanatione*; 14 *De veritate et pietate* (flag: possible but uncertain); 18 *Capita
  XIII de voluntatibus*; 19 *Capita X de voluntatibus et energiis*; 26 *Theorema* (flag: contested; diagram); 34 *In Isagogen
  et Categorias* (flag: derivative, excerpts from David's lectures); the surplus of 21 *Definitiones* over Opusc. 14 (PG
  91.149B–153B).
- **Fragments, printed beside the works they belong to:** 16 (≈ lost part of Opusc. 13), 17 (chapters attached to the treatise
  to Thalassius, J–B: "do not belong"), 23 and 31 (extra fragments of Ep. 15), 29 (short form of a letter).
- **Out:** 22 (spurious = Opusc. 23a–c), 37 (Dionysius scholia), 20/24/25 (= Opusc. 26a/26b/27, live), 30 (Letter B, R8 lane),
  and every item J–B do not list.
- Badge-equivalent claims: Clarke 2026 has 16–19 in English; never call those "first".

## Lane
Print only (not Migne → no migne.app page). English goes to `translate/maximus-additamenta/print/` (committed). Agents ≤3 at
once. No push/deploy in this run.

## Log
- 2026-12-10: setup agent launched (Opus).

## Setup DONE (2026-12-10, setup agent, brief 157)

**Files (all new, committed):**
- `SETUP.md`: the map, the items, the counts and the burn.
- `greek/add-{09,14,16,17,18,19,21,23,26,29,31,34}.txt`: the working Greek, each line tagged `[E<page>.<line>]`, each read
  twice against the image.
- `greek/add-26-figure.png`: the plate, at native resolution.
- `greek/QUERIES.md`
- `CHUNKS.tsv`
- `CARD.md`
- `GLOSSARY.md`
- `_briefs/ad-001_003.md`

**Map.**
- pdf 18–52: left page = 2n−28.
- pdf 53: p. 78 on the left; the right half is the unnumbered plate (the MS figure of Add. 26).
- pdf 54: the left half is blank; the right half is p. 79.
- pdf 55 onward: left page = 2n−30.
- The drift is the plate leaf. Every arm was checked against the printed corners.
- Book pages per item:
  - 9: 28–29
  - 14: 60–61
  - 16: 61–62
  - 17: 62–63
  - 18: 64–65
  - 19: 66–67
  - 21: 68–70
  - 23: 71–72
  - 26: 78–80 + plate
  - 29: 84
  - 31: 85
  - 34: 91–93

**J–B identifications.** All confirmed against Epifanovich's page, with these specifics:
- 16 follows Opusc. 13 in its MS and goes with mo-016.
- 17: the chapters are numbered 58, 59 and 92 "of the same". They go with the treatise of Opusc. 2–3 (mo-004/005), but see ⬜.
- 21: the surplus is 16 spans over Opusc. 14 (map in `add-21.txt`).
- 23: the first half is Ep. 15 at PG 91.557D–560A (me-020). The surplus is E72.3–24 plus the title.
- 29: the short form of Ep. 8 (me-008). Its surplus is the title, one phrase, and a new ending (the baptism of the Jews and
  Samaritans of Africa at Easter; L has Pentecost).
- 31: a Gregory of Nyssa testimony added to Ep. 15 at PG 91.549A (me-019).

**Counts (Greek words; surplus only for 21, 23 and 29):**

| item | words |
|---|---|
| 9 | 100 |
| 14 | 259 |
| 16 | 268 |
| 17 | 398 |
| 18 | 571 |
| 19 | 545 |
| 21 | 402 |
| 23 | 240 |
| 26 | 382 |
| 29 | 95 |
| 31 | 33 |
| 34 | 625 |
| **total** | **3,918** (3,520 without 17) |

**Burn.** At ≈330–400K tokens per 1,000 Greek words, the translation is ≈**1.3–1.6M tokens** (≈1.2–1.4M without 17). This
is in line with the ≈1.5M stated for R5. The plan is three chunks (1,596 / 1,697 / 625) in one stint.

**⬜ for the coordinator:**
1. **Add. 17.** Epifanovich's table of contents calls it "extracts from Damascene" (the chapter numbers fit the *Expositio
   fidei*). Translate it as a fragment, or drop it? (Not checked against Damascene; outside the brief.)
2. **QUERIES readings:**
   - 14 E61.3 ἀδικεῖ/ἀδικεῖν;
   - 17 E63.22 [σωτηρίας];
   - 21: the 4)/5) explicits (θέσεως is a misprint for φύσεως);
   - 23 E72.7: polarity, αὐθυπόστατον οὖσαν;
   - 26 E78.1 δυαθῆναι;
   - 26: the bracketed diagram words;
   - 29: (ἡμῖν), and the Pentecost variant.
3. **Glossary hard cases:**
   - ἔμπολις (23);
   - πρόβλημα of the Spirit (26);
   - θεώρημα (26);
   - ὅρος vs ὁρισμός in 34 (the binding "both = definition" fails there);
   - ἐκνίκησις / μετάδοσις / θεοκίνητος (18);
   - σκινδαψός (34);
   - μέρια (29);
   - πλεονεξία / μειονεξία (14).
   - Every other new-term row is a ⬜ proposal.
4. **Card layout:**
   - the surplus-span layout for 21, 23 and 29 (a bracketed pointer to our existing English, then the new text);
   - the fragment headnote form;
   - the three flag T notes (14, 26, 34), anchored in the headnotes.
5. **Record only, no English turns on these:**
   - 17: the folio (note says f. 116, margin says 140);
   - the errata "84₂₃ 149." (falls in no. XXX);
   - p. 92 line numbering one short (tag E92.18a).

## Coordinator rulings on setup ⬜ (2026-12-10)
1. **Add. 17 OUT.** Its two chapter openings («Τέλειον δὲ Θεὸν ὁμολογοῦντες τὸν αὐτὸν…», «Ἐπειδὴ μὲν γὰρ οὖν δύο φύσεις…») are John of
   Damascus, *Expositio fidei* III.13–14 (= chs. 57–58 continuous; coordinator's identification from the known opening lines, PG 94 not
   on disk), as Epifanovich's own TOC says. Not Maximus; not translated. Scope now 3,520 Greek words, burn ≈1.2–1.4M.
2. **QUERIES readings:** every proposal in `greek/QUERIES.md` adopted as written. Add. 23 E72.7: the printed sense stands, no negative
   added, the tension explained in a T note (never flip a negation on sense).
3. **Glossary:** every ⬜ proposal in GLOSSARY.md adopted, including the hard cases; where Add. 34 itself distinguishes ὅρος from ὁρισμός,
   two English words as the proposal gives, with a T note at first use saying why the Opuscula's single "definition" yields here.
4. **Card layout:** as CARD.md proposes (pointer to our existing English, then the surplus; fragment headnote; the three flags as T notes
   in the headnotes).
5. Record-only items: recorded, no action.
- Translator launched (Opus), brief `_briefs/ad-001_003.md`, Add. 17 skipped.

## Translation DONE (2026-12-10, Opus translator, brief `_briefs/ad-001_003.md`, Add. 17 skipped per ruling)

**Files (new, committed):** `print/ad-001.en.md` (Add. 9, 14, 16, 18) · `print/ad-002.en.md` (Add. 19, 21 surplus, 23 surplus,
26, 29 surplus, 31) · `print/ad-003.en.md` (Add. 34).

**Size.** English body ≈1,610 / 3,065 / 855 words (≈5,530; ad-002 includes the pointer lines to our Opusc. 14 / Letter 15 /
Letter 8 English). Notes 25 / 29 / 10 = **64**, every one numbered and anchored in the sentence; marker and definition
sequences checked by script.

**Plate.** Every item checked at the page image (pdf 28, 44–50, 53–55, 57, 60–61) and the Add. 26 plate opened. The
transcription agreed with the page everywhere English turns. One small divergence, no English effect: at E84.3–4 the
"(" printed is at the head of line E84.3 (left margin), and the ")" after ζημιωθῶ belongs to the note call ²); so
"(ζημιωθῶ" in `add-29.txt` is probably not a bracket round the word (inside the Letter 8 overlap anyway).

**Rulings applied.** All QUERIES proposals as written (14 E61.3 printed + T; 16 E62.8 T; 23 E72.7 polarity kept,
concessive "though it is self-hypostatic", T, no negative; 26 δυαθῆναι T, νῷ T, both deletion brackets kept + T; 29
(ἡμῖν) + T, Pentecost T; 21 explicits no T; 34 [ἐχόντων] once). All glossary ⬜ proposals, incl. inhumanation,
prevailing / communication, God-moved, self-hypostatic, collection, that which dwells in (ἔμπολις), commonness,
projection (πρόβλημα, S Greg. Naz. Or. 29.2), "A contemplation of the divine Maximus", reasoning power, most generic
virtues, getting more / getting less, insensibility, equal order, *skindapsos*, good portions (μέρια). Add. 34: ὁρισμός
definition / ὅρος **boundary-definition** (the note's proposal; the table cell read "term-definition?") / ὁροθέσιον
boundary-mark, T note at first use.

**For the sweep (clashes with the shipped corpus, ruled here by adoption, flagged in T notes):**
- ἐνανθρώπησις: *inhumanation* here vs "becoming man" in the Epistulae and Opuscula.
- ἄθροισμα: *collection* here vs "aggregate" in Opusc. 14 (mo-016) and Letter 15 (me-019), right beside the Add. 21 pointers.
- τὸ λογιστικόν: *reasoning power* (adopted) vs the Opuscula glossary § II "rational power".
- διάκρισις in Add. 14: *discernment* (adopted, a virtue) vs binding "distinction".

**Terms not in either glossary (chosen, held):** γένεσις (Add. 9) coming-to-be; ὀδύνη pain; πρόξενος procurer; ἐπιτίμιον
penalty; ἀφανισμός obliteration; χηρεύειν be bereft; οἰκονομεῖσθαι (Add. 19) be governed; συναναιρεῖσθαι be destroyed
together; ἀπαύγασμα radiance; ἀρχή (16) origin; τὸ τριχῇ διαστατόν extended in three dimensions; γνωρίσματα marks;
καινοπρεπής new-fashioned; ἀντικαταλλάττεσθαι take in exchange; ἀντιστρέφειν convert; ἐπιστημονικός scientific;
γραμματικός literate.

**Least sure.**
- 14 title: "the confessor *of truth and piety*" (the Greek makes the words the epithet, not a title; the CPG label
  reads them as the title) — T note.
- 14 E61.3: the doubled ἀδικεῖ, sense uncertain.
- 18 E64.13 ἀνωτέρω "above" (the preceding chapters in the MS, or "of old") — T note; 18 E65.1 (ch. 9) construal of
  κατ᾽ ἐκνίκησιν καὶ τὴν θέωσιν ἐπὶ ἑνώσει; 18 ch. 12 patristic saying not located (S note gives only Ps 134:6).
- 16 E62.4 ὑπὸ μίαν οὐσίαν (subject supplied "they"); ἐκ τῆς ἀρχῆς τοῦ Πατρός "from the origin, which is the Father".
- 23 E72.5 ἡ τῶν προσόντων αὐτῷ ἀτόμων, ἤγουν προσώπων σύνοδος, rendered literally + T note.
- 26 E78.3 Τριὰς πρὸ Τριάδος = "a triad before the Trinity" (identical words told apart by sense) — T note.
- 26 E80.8 ἐπί after ἵσταμαι / καταντῶ rendered "at" (else "to" fixed) — T note.
- 29: the prefect identified as "probably George" (P note); ἀντικαταλλαττόμενος "taking shame in exchange for glory".
- 34 E92.25: the definition example includes "able to laugh" — T note (text seems to have lost the descriptive example).

**Open cruces (no action taken, for the coordinator):** none beyond the above; Add. 21's 4)/5) explicits left without a
note as ruled (a reader sees the same explicit twice).

## Coordinator: sweep rulings on the translator's clashes (2026-12-10; the fixer applies them with the blind findings)
The edition is one book: where the shipped corpus has a settled English, the Additamenta follow it (the glossary proposals yield).
- ἐνανθρώπησις → **"becoming man"** (as Epistulae/Opuscula); Add. 9's heading likewise ("On the divine becoming man" form; the Latin
  label *De divina inhumanatione* may stand in the headnote).
- ἄθροισμα → **"aggregate"** (as mo-016, me-019, which sit beside the Add. 21 pointers).
- τὸ λογιστικόν → **"rational power"** (Opuscula glossary).
- διάκρισις in Add. 14: keep **"discernment"** where the sense is the moral virtue (a different sense from the Christological
  "distinction"); one T note at first use.
- Add. 21 4)/5): add a one-line T note where the same explicit recurs, so the reader is not left wondering.
- Blind read launched: R1 ad-001, R2 ad-002+003 (`BLIND-READ.md`).

## Fixes DONE (2026-12-10, Opus fixer; table in `FIXES.md`)
- **BLIND-R1:** all 4 "should" and 5 "consider" applied, each checked at the page image. R1 #4 (n. 19) and #5 (n. 23)
  report Epifanovich's own loci with page citations (p. 64 n. 2; p. 65 n. 3 + errata p. 221: Greg. Nyss., *Contra Eunomium*,
  PG 45.988B), no Greek from his apparatus.
- **BLIND-R2:** all 4 "should" and 8 "consider" applied, except #10 (ἐπί "at" in Add. 26) **kept** per ruling, with the
  exception recorded in GLOSSARY. Add. 21 2) "[each with its like]"; 4) pointer now ends at our s7 "… into one and the same
  essence".
- **Sweep:** "becoming man" (Add. 9 heading + title; Add. 23 E72.13; Latin label kept in the headnote), "aggregate" (6 places),
  "rational power" (2), "discernment" + T note; Add. 21 4)/5) T note. Translator notes that described the old renderings
  rewritten (ad-001 n. 1, ad-002 n. 5). GLOSSARY rows updated.
- **Notes:** ad-001 25 → 26, ad-002 29 → 30, ad-003 10; markers = definitions, sequential, by script. Polarity recounted
  in every touched sentence: no negative added or dropped.
- Open for the coordinator: GLOSSARY ὅρος row still reads the setup proposal (not a sweep row).
