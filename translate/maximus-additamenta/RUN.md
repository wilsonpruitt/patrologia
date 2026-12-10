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
