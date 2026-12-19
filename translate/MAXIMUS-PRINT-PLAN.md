# MAXIMUS IN PRINT — the works of Maximus the Confessor in English, one edition

Written 2026-12-05 (Fable). Wilson: a print edition of Maximus, "as close to what is known of Maximus's works" as we
can make it: exclude what is not his, add the genuine works Migne prints in other volumes (or does not print), "a
version of the SC edition that doesn't exist in English." This file is the score for that edition. It sits beside
`MAXIMUS-QUEUE.md` (the translation queue, which it re-orders) and `MAXIMUS-ENGLISH-STATUS.md`.

**Division of labour.** This plan is the Fable artifact. Everything after Step 0 is cheaper work: Sonnet for web checks,
builds and typesetting; Opus for translation and blind reads, per the kt chain in `MAXIMUS-QUEUE.md`. Every translation
run still needs Wilson's "which model, and go" with its burn stated (hard stop 6). No part of this plan is a go.

## 1. What the edition is

- **A canon edition, not a Migne reprint.** The table of contents follows what scholarship holds to be Maximus's, not
  what PG 90–91 print under his name. The reference list is Jankowiak–Booth, "A New Date-List of the Works of Maximus the
  Confessor" (*Oxford Handbook of Maximus the Confessor*, 2015, pp. 19–83) with the Clavis Patrum Graecorum (CPG 7688–7721).
- **English only in print; the Greek stays on migne.app.** Reasons: (a) facing Greek doubles the page count to ≈3,500 pages;
  (b) several genuine works have no public-domain Greek (§4), so a facing-Greek edition could never be complete; (c) the
  site already is the Greek-beside-English edition, line-tagged to Migne's columns. Every work in print cites its migne.app
  address and PG columns in the margin or the running head, so the book and the site read as one edition in two forms.
- **One source, two outputs** (the "one translation, one home" rule, as Andrewes's *Preces* did it: site + KDP book). The
  print interior is BUILT from the same chunk files the site is built from, with the site's version stamped on the
  copyright page. Never a hand-made second copy. A correction lands in the chunk and both outputs rebuild.
- **Notes are numbered and anchored** from the first page (global rule). Our chunks already carry each note at its anchor
  (`[n: …]`, `[nt: …]`, `[cj: …]`); the print build numbers them per work and sets them as footnotes. No note is keyed by
  catchword, and none waits for typesetting.
- **Rights:** conventional copyright or CC BY-NC is Wilson's call for the printed book (`wroot-press-licensing` memory: read
  it, and read the remote LICENSE, before any rights statement is written).

## 2. The canon table (⚠ Step 0 verifies every row before anything is built on it)

Confidence: **H** = I am sure of the standing; **M** = likely, check; **L** = from memory only. "Words" are English:
measured from the built pages where we have the work, else Greek × 1.27 (our measured ratio; range 1.22–1.40).

### A. Genuine works — IN the edition

| CPG | work | Greek text | English words | our state | conf. |
|---|---|---|---|---|---|
| 7699 | Epistulae 1–45 | PG 91.364–650 | 70,000 | ✅ live | H (J–B doubt a few letters: check which) |
| 7697 | Opuscula theologica et polemica 1–27 | PG 91.9–286 | 63,200 | ✅ live | M (some pieces are fragments of others or doubtful: Step 0 lists them) |
| 7698 | Disputatio cum Pyrrho | PG 91.287–354 | 15,100 | ✅ live | M (a record of the debate; Noret argues a later redaction: say so, keep it) |
| 7704 | Mystagogia | PG 91.657–717 | 14,100 | ✅ live | H |
| 7692 | Liber asceticus | PG 90.912–956 | 11,600 | ✅ live | H |
| 7693 | Capita de caritate | PG 90.960–1080 | 24,900 | ✅ live | H |
| 7694 | Capita theologica et oeconomica | PG 90.1084–1173 | ≈18,700 | ⬜ queue #13 | H |
| 7695 | Capita XV | PG 90.1177–1185 (= *Diversa capita* I.1–15) | ≈1,300 | ✅ inside *Diversa capita* (extract at build) | M |
| 7691 | Expositio orationis dominicae | PG 90.872–909 | 9,000 | ✅ live | H |
| 7690 | Expositio in Psalmum LIX | PG 90.856–872 | 3,300 | ✅ live | H |
| 7696 | Quaestiones ad Theopemptum | PG 90.1393–1400 | 2,000 | ✅ live | H |
| 7689 | Quaestiones et dubia | PG 90.785–856 prints 79; Declerck (CCSG 10, 1982) has 239 | 10,800 (the 79) + ≈15–22,000 (the rest) | ✅ the 79 live; ⬜ the other ≈160 | H that Migne is partial (web-checked 2026-12-05). Declerck on disk: Greek text = his pp. 3–171 (pdf 257–425), ≈20–25K Greek words in all by page count, so ≈12–16K beyond Migne's 8.3K → ≈15–20K English to add |
| 7688 | Quaestiones ad Thalassium (with its scholia) | PG 90.244–785 | ≈126,000 | ⬜ queue #16 | H |
| 7705 | Ambigua ad Thomam, ad Iohannem | PG 91.1031–1417 | ≈92,000 | ⬜ queue #17 | H |
| 7706 | Computus ecclesiasticus | PG 19.1217–1280 | ≈15,000 | ⬜ not queued (PG 19 scan: `raw/pg-pdf/019.pdf`, Kraken done) | M |
| 7700 | Epistula secunda ad Thomam | NOT in Migne (Canart 1964; CCSG 48) | ≈2,000? | ⬜ no PD Greek (§4) | M |
| 7701 | Epistula ad Anastasium monachum | PG 90.132 (in the Acta) | <1,000 | ⬜ with queue #15 | M |
| 7702 | Epistula ad Thalassium (Latin fragment) | PL 129 (Anastasius Bibliothecarius) | <1,000 | ⬜ PD Latin | L |
| 7703 | Epistula 8, the ending Migne lacks | Devreesse 1937 | <1,000 | ⬜ check PD status | L |
| 7707 | Additamenta e variis codicibus (Epifanovich 1917) | Epifanovich, Kiev 1917 (PD) | ≈10,000? | ⬜ not on disk; mixed authenticity, item by item | L |

### B. Printed under his name, NOT his — OUT of the edition (they stay on migne.app, re-labelled where needed)

| CPG | work | what it is | our state |
|---|---|---|---|
| 7715 | Diversa capita (5 centuries), PG 90.1177–1392 | Byzantine compilation from *Ad Thalassium*, its scholia and the *Ambigua*; only I.1–15 (= Capita XV) is a work of his | ✅ live, about text already says compilation |
| 7716 | Capita alia, PG 90.1401–1461 | The *Anthologium gnomicum*, attributed to Elias Ekdikos (11th/12th c.; De Ridder, *REB* 73, 2015). Web-checked 2026-12-05 | ✅ live, ⚠ **about text calls it Maximus's: correct it** (§6) |
| 7718 | Loci communes, PG 91.721–1017 | Pseudo-Maximus florilegium | not translated; drop from the queue (#18) |
| 7719? | Hymni, PG 91.1417–1424 | Maximus Margunius († 1602) | ✅ live, already labelled |
| 7708 | Scholia in Dionysium, PG 4 | Mostly John of Scythopolis; Maximus's share cannot be separated | out; a Dionysius project if ever |
| — | Life of the Virgin (Georgian) | Attribution disputed, no Greek | out of scope; name it in the introduction |

### C. Documents about him — a labelled appendix volume (Wilson's call, §7)

| work | Greek text | English words | our state |
|---|---|---|---|
| Relatio motionis; Disputatio Bizyae; Ep. Anastasii ad Theodosium; Hypomnesticon | PG 90.109–222 | ≈27,000 | ⬜ queue #15 |
| Vita (BHG 1234) | PG 90.67–110 | ≈10,000 | ⬜ queue #14 |

These are by his disciples and biographers, not by him. An edition of *his works* can leave them out; an edition that wants
to be the one place for Maximus includes them as "Documents of the Trial and the Life", clearly marked. Recommended: in.

**Totals.** In the edition and already translated: ≈227,000 words. To translate: ≈270–280,000 (Thalassius 126K, Ambigua
92K, Cap. theol. 19K, Computus 15K, QD remainder 15–22K, Additamenta ≈10K, small letters ≈4K). Documents: +37,000.
**Whole edition ≈ 500–545,000 words.** Translated but outside the edition: ≈59,000 (Diversa capita less its first fifteen,
Capita alia, Hymni) — not wasted: they stay on the site as what Migne printed.

## 3. Volumes

KDP's black-and-white paperback tops out near 828 pages at most trims (third-party figure; ⚠ confirm in KDP's Trim Size
table before the spec is frozen), with a 0.875 in gutter above 700 pages. At a 6 × 9 page with footnotes we should plan
≈330 words a page, so ≈200,000 words is a comfortable volume and ≈250,000 the ceiling. Two volumes cannot hold 500K+.

| vol. | title (working) | contents | words | pages ≈ | ready? |
|---|---|---|---|---|---|
| **I** | Letters and Christological Works | Epistulae (+ CPG 7700–7703 when cleared), Opuscula, Disputatio cum Pyrrho | ≈150,000 | 470 | **all translated: can ship first** |
| **II** | Ascetic, Spiritual and Exegetical Works | Liber asceticus, Capita de caritate, Capita theologica et oeconomica, Capita XV, Expositio orationis dominicae, In Psalmum LIX, Ad Theopemptum, Quaestiones et dubia (all 239 if §4 clears), Mystagogia, Computus | ≈120–140,000 | 400 | needs #13, Computus, QD remainder |
| **III** | Questions to Thalassius | Ad Thalassium with its scholia | ≈126,000 | 400 | needs #16 |
| **IV** | The Ambigua; Additamenta; Documents | Ambigua ad Thomam and ad Iohannem; Additamenta; appendix: the Acta and the Vita | ≈140,000 | 440 | needs #17, #14, #15, Additamenta |

Volume I is a real unit (the dyothelite dossier plus the letters) and needs no new translation. If Wilson wants two
physical books instead of four, the only shape that fits is I+II and III+IV as two ≈800-page volumes at tight type; not
recommended (gutter, spine, and volume two would wait on everything).

**Series spec** (fix once, before volume I, because KDP resets its defaults per title and a set cannot be re-trimmed):
trim, paper (cream), type, footnote style, running heads (work title + PG columns), spine and cover system in the Wroot
palette. Take the Christian Library trade spec as the starting point and decide deliberately.

## 4. The rights question that decides how complete "complete" is — ✅ RULED 2026-12-05

**Wilson, 2026-12-05: "I am confident in the different copyright between transcription of Greek and translation. The
notes are out of scope."** So: option 2 below. We translate from the critical editions' Greek, publish the English only,
and do not reproduce the editors' Greek text, apparatus, notes or introductions. The first such source is on disk:
`raw/maximus-qd-declerck/declerck-ccsg10.pdf` (Declerck, CCSG 10, 1982; 507 pp., gitignored, never published). The rest
of this section is the question as it stood.

**Refined (Wilson, 2026-12-07, at R8):** "transcription stands for the purpose of publishing a translation but we should not publish a
transcription that is still in copyright." A working transcription of a copyrighted edition may be made and kept on disk (gitignored
`raw/`) to translate from; it is never committed, deployed or printed. A piece whose only Greek is such an edition is **print-only** (no
migne.app page, which would need the Greek). R8: Ep. ad Thalassium → migne.app (Migne, PL 129); Ep. 2 ad Thomam + end of Ep. 8 → vol. I print.

Three genuine pieces have no public-domain Greek: the ≈160 *Quaestiones et dubia* outside Migne (Declerck 1982), the
*Epistula secunda ad Thomam* (Canart 1964 / Janssens 2002), and possibly the end of Ep. 8 (Devreesse 1937). We would be
translating from a critical edition still in copyright and printing no Greek. Translating an ancient text from a modern
edition is ordinary practice (Prassas's English QD is made from Declerck), but the house has only ever worked from
public-domain bases, and migne.app's method (plate reads, the Greek beside the English) has no plate to read here.
Options:
1. **PD only (recommended for volumes I–II as first printed):** the edition is "the works of Maximus for which a
   public-domain text exists", and the introduction lists exactly what is absent and why. QD = Migne's 79.
2. **Translate from the critical editions, English only,** citing them; no Greek on the site for those pieces. Completes
   the canon; needs the editions in hand (library) and a method note for works with no plate.
3. Option 1 now, option 2 as a later supplement or second printing.
This also governs whether the cover may say "complete" (§5).

### 4b. Method for a work with no plate (Quaestiones et dubia from Declerck; later Ep. 2 ad Thomam)
- **The scan:** a Google Books copy, 575 × 911 px a page, NO text layer. The Greek is a clean modern face and reads at
  native size (extract with `pdfimages`, not `pdftoppm` upsampling); breathings are the weak point, so a doubtful word is
  settled from sense and from Migne where Migne has the question.
- **Declerck's own apparatus is the map:** the margin gives the PG column of every question Migne prints (e.g. Qu. 59 =
  824BD), the heading gives the other recensions' numbers, and pdf 428 ff. is the *Inter recensiones concordantiae*
  (his number ↔ Combefis). First job: a table `translate/maximus-quaestiones-dubia/DECLERCK-MAP.tsv`, his 239 units →
  PG column or "not in Migne". That table says exactly which units are new and gives volume II its order.
- **No Greek base is transcribed or published.** Translators and blind readers work from the page images, question by
  question; each English unit carries Declerck's number and page.line as its tag (the role the PG column plays elsewhere).
  We translate his text, not his notes: `[n:]` notes are ours (scripture references), numbered and anchored as everywhere.
- **The site:** migne.app's page stays what Migne prints (79, Greek beside English). Whether the other ≈160 also go on the
  site as English with no Greek is a separate call, after the translation exists.
- Burn: ≈12–16K Greek words new ≈ 4–6M tokens at the measured Maximus rate, plus the collation of our 79 if 4a = yes.
  ✅ **Wilson 2026-12-05: "Opus go for the translation."** Run: `translate/maximus-qd-declerck/RUN.md`.

## 5. The claim

Wilson's standing rule is no "First" hunting; a cover is the most outward-facing place there is. What can be defended, in
rising order of what must be true:
- "The works of Maximus the Confessor in English" — true of any honest volume.
- "The first collected edition in English" — needs a web check (Step 0): no multi-volume English Maximus exists that I
  know of, but CUA's Fathers of the Church now has Thalassius (Constas 2018) and the Opuscula (Clarke 2026), and Harvard
  has the Ambigua; a publisher's series is not a collected edition, but the claim must be checked, not assumed.
- "Complete" — only if §4 goes to option 2 and Step 0 finds nothing else missing; otherwise say what is absent.
Never claim per-work firsts on the cover; the Epistulae may be named as "the first complete English of the Letters"
only after its own check (`MAXIMUS-ENGLISH-STATUS.md` grades that row "medium").

## 6. Step 0 (Sonnet, web + repo; ≈0.3–0.5M tokens; needs Wilson's go) — before any build

1. **Verify table 2 row by row** against Jankowiak–Booth 2015 and CPG III + Supplementum: authenticity, CPG number, the
   edition of record. Output: `translate/MAXIMUS-CANON.md`, one row per work, each with its source. In particular: which
   Opuscula and Epistulae J–B judge doubtful or not his; what the Additamenta contain item by item; whether Capita XV is
   exactly *Diversa capita* I.1–15; the Computus's standing; anything genuine that table 2 misses (e.g. fragments,
   *Capita gnostica*).
2. **Correct the live about text for *Capita alia*** (it says "of Maximus the Confessor"): draft the correction on the
   model of the *Hymni* about text; Wilson reads; it rides the next deploy. Check the Philokalia (vol. 3, "Ilias the
   Presbyter, Gnomic Anthology") as the existing English and fix the badge if it claims "New".
3. **Check the claim wording** of §5 on the web.
4. **Confirm KDP's page limits** for the chosen trim and paper from KDP's own table.
5. **Measure** the Greek of the Computus (PG 19 Kraken text is on disk) and estimate the QD remainder from Declerck's
   table of contents, so §2's "≈" rows become numbers.

## 7. Decisions owed by Wilson (each answerable in a word)

1. ✅ English only in print, pointing to migne.app (Wilson 2026-12-05). Declerck's Greek is never printed or transcribed ("a bridge too far"); translating from it is "open and fair use".
2. Four volumes as in §3, or two? (recommended: four)
3. Documents volume C in or out? (recommended: in, as an appendix to IV)
4. ✅ Rights: option 2 (ruled 2026-12-05, §4). ✅ **4a ruled (Wilson 2026-12-05): our 79 are NOT revised against Declerck: "the mission of migne.app is to print migne."** Volume II prints Migne's 79 as they stand (our migne.app English), then the questions Migne lacks, translated from Declerck, as their own section, each headed with his number. Whether that section also gets a migne.app page is a later call (it is not Migne).
5. ✅ **GO, Sonnet (Wilson 2026-12-19).** Go for Step 0 (Sonnet, ≈0.3–0.5M)?
6. Print licence: conventional copyright or CC BY-NC?

## 8. Order of work after Step 0

1. **Print pipeline + volume I** (Sonnet): a builder from the chunk files to a typeset interior (numbered footnotes, PG
   columns in the margin, front matter, the introduction's canon note), then the KDP interior margin gate
   (`reference_kdp-interior-margin-gate`), a proof PDF for Wilson, and only then KDP (publishing is an outward-facing send:
   its own OK). Volume I needs no translation, so the pipeline is the whole job. The introduction and each work's headnote
   are new prose: Wilson's voice or a draft for him to rewrite; never shipped unread.
2. **Translation queue, re-ordered for the edition** (replaces #13–#18 in `MAXIMUS-QUEUE.md`): #13 Capita theologica →
   Computus (new) → [QD remainder, if §4 allows] → volume II builds. Then #16 Ad Thalassium → volume III. Then #17 Ambigua,
   Additamenta, #15 Acta, #14 Vita → volume IV. #18 Loci communes is dropped.
3. **Honest clock.** At the measured Maximus rate (≈330–400K tokens per 1,000 Greek words, well above the queue's 115K
   estimate) the ≈215–230K Greek words still to translate are ≈70–90M tokens. Volume I can be in proof within days of the
   pipeline; volume II in about two weeks of work; III and IV are a month or more each at the pace the checks allow.
   "Volume two next week" is possible only for the §3 volume II, and only if #13 and the Computus start at once.

## Sources checked 2026-12-05
- Capita alia = *Anthologium gnomicum* (CPG 7716), Elias Ekdikos: researchportal.be (De Ridder, critical edition project);
  pinakes.irht.cnrs.fr manuscript notices.
- Quaestiones et dubia, 239 units, Declerck, CCSG 10 (1982): dig.corps-cmhl.huji.ac.il/node/11166; oeaw.ac.at record
  9781501755354. Migne's 79: ccel.org Schaff–Herzog, s.v. Maximus.
- Jankowiak–Booth 2015, pp. 19–83: bibbase.org record (the list itself NOT read: Step 0).
- KDP limits: kdp.amazon.com help G201834180 (limit varies by trim/paper); 828 / 550 from kindlepreneur.com (third party).

## 9. Series design rulings
- **Endnotes, not footnotes** (Wilson 2026-12-05: "so it is more readable"). All translator notes go to a Notes section at the
  back of each volume, grouped by work and then by letter / opusculum, with numbers restarting at each letter or opusculum.
  The running head in the Notes reads "Notes to pages N–M", so a reader holding a page number finds its notes. Every note
  still has its numbered marker at the word it was written for (anchored from the quote in `cruces.md`).
- Volume I front matter: half-title, title page, copyright page, Wilson's preface, contents. No introduction or headnotes.
- Cover: canvas board "A + C · Watermark" (FenMark).
- Print licence (Wilson 2026-12-05): **all rights reserved** for the print volumes (migne.app keeps CC BY-NC). Preface: Wilson's, one text for every volume. Back cover: per-volume works text + short author note on Maximus. Dispute: our title only, Migne's heading dropped.

## 10. Volumes II–IV build (Wilson 2026-12-10: "Opus go")
- Every work for II–IV is translated and live except the *Additamenta* (R5, running; source on disk `raw/epifanovich-1917/`). Sizes scaled from Vol. I (242K source words = 362 pp): II ≈385, III ≈305, IV ≈390 pp — four volumes as §3, Documents as IV's appendix.
- Builder (Opus) generalises `~/wroot-press/maximus-confessor/build/` per volume (Vol. I proven unchanged), proofs II + III first; then IV (with the Additamenta) and a revised Vol. I interior (Ep. 2 ad Thomam, the end of Ep. 8, Ep. ad Thalassium). Proofs only: KDP is its own OK.
