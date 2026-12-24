# BOETHIUS IN PRINT — design (✅ APPROVED by Wilson 2026-12-23: "The boethius plan is approved let's execute")

Model on the Maximus edition (`translate/MAXIMUS-PRINT-PLAN.md` §9–10, builder
`~/wroot-press/maximus-confessor/build/`).

## 1. Size (measured from `src/english/`, all 29 works ours)
986,954 English words; 430-odd tables and diagrams (arithmetic 125 figure rows+, music 152, geometry 138); 33 inline
musical signs. Reader-facing notes are light: 364 `[cj:]`, 77 `[nt:]`, 30 `[sic:]`, 4 `[ed:]` (≈8K words).
`cruces.md` files are working records and do NOT print. At Maximus density (≈385 words a page) ≈ 2,600 pages
before figures, so ≈ 2,800 in all.

## 2. Volumes (by subject; page counts are estimates)
| Vol | Contents (text idno) | words | ≈ pp |
|---|---|---|---|
| I | The Consolation of Philosophy (7747); theological tractates (7780, 7786, 7791, 7785, 7779); appendix: 7783, 7749 | 89.6K | 260 |
| II | Arithmetic (7746), Music (7748); appendix: Geometry (7764), 7745 | 128.3K | 460–500 |
| III | On Porphyry, both (7789, 7777); On the Categories (7769) | 175.3K | 470 |
| IV | On De interpretatione, both editions (7771, 7770) | 214.5K | 570 |
| V | Syllogisms (7787, 7788); division (7784); topics (7781, 7778, 7790, 7792); appendix: 7782 | 209.9K | 560 |
| VI | Aristotle in Boethius's Latin: Prior, Posterior, Topics, Refutations (7774, 7773, 7775, 7772) | 169.4K | 450 |

KDP 6×9 cream limit is about 776 pages (verify), so no volume is at risk. Vol. I is the thin one and the one people buy.

## 3. Attribution (⚠ SUPERSEDED by `BOETHIUS-ATTRIBUTION.md`, checked 2026-12-23; the list below is the unverified first guess)
Migne prints under Boethius several works usually given to others: *De diffinitione* (Marius Victorinus), *De
disciplina scholarium* (13th c.), *De unitate* (Gundissalinus), the two geometries (pseudonymous), and the Latin
Posterior Analytics (James of Venice). Recommended: keep them, in labelled appendices, so the set is Migne's Boethius
entire; never write "complete" on a cover (Maximus rule).

## 4. Page design (inherited from Maximus unless ruled otherwise)
6×9, cream, EB Garamond, endnotes numbered per work (per book in the long commentaries) with "Notes to pages N–M",
Migne columns in the outer margin, English only (Latin at migne.app), no introduction or headnotes, Wilson's preface,
print all rights reserved, FenMark cover family in a second colour.
Aristotle's lemmata in the commentaries need their own visible style (as the site marks them).

## 5. New engineering (what Maximus did not have)
1. Figures: SVG → PDF; HTML tables (`fNN.en.html`) → print tables; the two full-page sign tables and any wide table
   turned landscape. Gate: every figure row printed once, legible at 6×9 (minimum type 7 pt).
2. Verse (the Consolation's 39 metra), line for line.
3. Inline signs as images on the baseline.
4. `[cj: / nt: / sic: / ed:]` → numbered endnotes; `[read N]` in tables and captions stays where it is.
5. Greek glyph check.

## 6. Order
0. Attribution check + a figure census by print width (small). 1. Vol. II first as the proof of the hard machinery?
Recommended: **Vol. I first** (cheap, sellable, settles verse and design), then II (settles figures), then III–VI in a batch.
Rough build cost (not measured): ≈ 2–3M tokens for all six proofs, Sonnet building, Opus deciding. KDP is a separate OK
per volume.

## 7. Rulings (Wilson 2026-12-23, all as recommended)
1. ✅ Six volumes as in §2.
2. ✅ Doubtful and spurious works kept, in labelled appendices.
3. ✅ Vol. VI in, last.
4. ✅ English only.
5. ⬜ Preface text: Wilson's, one for the series (placeholder in proofs).
Proofs only: KDP is its own OK per volume.

## 8. Run log
- 2026-12-23: Step 0 attribution check (Sonnet, → `translate/BOETHIUS-ATTRIBUTION.md`) + Vol. I build (Sonnet, brief
  `~/wroot-press/boethius/BUILD-BRIEF-VOL1.md`) started. Coordinator's print rulings for the *Consolation*: Delphin page and line numbers and the
  closing Various Readings do not print; the editor's Arguments stay, small italic; verse line for line.
- 2026-12-23: Step 0 DONE (≈0.17M). `BOETHIUS-ATTRIBUTION.md`. Changes to the plan: 7787 holds TWO genuine works (*Introductio ad syllogismos
  categoricos* 761C ff., then *De syllogismo categorico* from ≈793C): title both in Vol. V. 7774/7775/7772 are Boethius's versions in a revised
  printed text: say so in Vol. VI. 7773 = James of Venice. 7745/7764 "attributed, probably not his" (one source only; which is Geometry I / II
  UNRESOLVED: settle before Vol. II). 7790/7792 doubtful, no source (before Vol. V). Vol. I: 7749 Gundissalinus, 7783 anonymous 13th c., 7779 accepted.
- 2026-12-23: **Vol. I PROOF BUILT** (≈0.29M; 193 pp, spine 0.48 in; all gates pass; coordinator viewed it and fixed the PL 63 year to 1847, the Contents, two wordings).
  `~/wroot-press/boethius/out/vol1/`. ⬜ Wilson: read, preface, back cover. Vol. II build started (Sonnet, `BUILD-BRIEF-VOL2.md`, ≈0.8M).
- 2026-12-23: **Vol. II PROOF, first build** (≈0.21M): 420 pp, spine 1.05 in, 412 figures, 116/116 tables match; F3 fails for one diagram (7748 f137, ≈5.1 pt), accepted by the
  coordinator as legible. Second pass running: letter-only captions out, scan specks out of the print SVGs, geometries' note in ("thought to be medieval compilations, and probably neither is his").
- 2026-12-23: **Vol. II PROOF DONE** (≈0.31M in all): 416 pp, spine 1.04 in. 118 label-only captions out, 52 specks out of 39 figures (coordinator overlaid all 39: every removed mark in blank space). Coordinator accepted f137.
  Vols III–VI build started (Sonnet, `BUILD-BRIEF-VOLS3-6.md`, ≈0.8M). Posterior Analytics goes in an appendix of VI (not his: ruling 2). ⬜ Wilson: read II; tracings kept or redrawn?
- 2026-12-23: **Vols III–VI PROOFS, first build** (≈0.20M for the four): III 359 pp, IV 426, V 429, VI 345; with I 193 and II 416 = **2,168 pp in all**. Coordinator viewed all 16 figure pages, 13 body pages per volume, the six covers. Fails accepted: 7789 f01 ≈4.9 pt (caption gives every label).
  `[cj:]` endnotes reworded in all six ("Migne prints *a*, translated here; the sense calls for *b*"): the first wording ("the translation reads") was the coordinator's error. Small fixes running: IV title, VI contents, three headings in III, 7781 f03 out.
  ⬜ Wilson: *On Division* and *On Definition* are each ONE paragraph of 25–35 pages, as Migne prints them: break them for readers?
- 2026-12-23: **ALL SIX PROOFS DONE** (193 / 416 / 359 / 426 / 429 / 345 = 2,168 pp; `~/wroot-press/boethius/`, 1b622ed6). Small fixes in: IV title, VI contents, 22 all-caps headings in III styled, 7781 f03 out, bare-numeral notes shortened. Accepted fails: 7748 f137, 7789 f01.
  Next is Wilson's: read; preface; back covers; tracings; paragraph breaks in *On Division* / *On Definition*. EPUBs not built. KDP = own OK per volume.

- **2026-12-23, Wilson:** "i like the covers a lot" = cover DESIGN liked, keep it as is (not a KDP go). The series preface is his: he has an idea and plans to write it 2026-12-24. ⬜ Still open: paragraphing of *On Division* / *On Definition*, diagrams, back cover copy, proofs read.
- **2026-12-24, Wilson: "break up on division and on definition and draft the back covers".** DONE. Breaks (print only; the site keeps Migne's one paragraph) = `BREAKS_DIV` (54), `BREAKS_DEF` (66) in `build/volumes.py`, before whole sentences, no word changed, one line on the copyright page. Vol. V 429 → 431 pp, 13/13 gates.
  Back covers = `build/back.py`, on all six cover proofs; ⬜ Wilson approves the copy. (`spot.py` crashes on Vol. V: it wants a landscape table; harmless, after the gates.)
  ⬜ Found on the way: 7784 0882B *Non enim esse hominem, species est* says the reverse of the argument, logged in the cruces but with NO `[cj:]` for the reader (site and print); live Abouts of 7773 (credits Boethius, not James of Venice) and 7749 ("open to doubt": it is Gundissalinus's) lag behind `BOETHIUS-ATTRIBUTION.md`. ✅ ALL THREE FIXED and LIVE 2026-12-24 (Wilson "yes"; dpl_GyB2jpaD6N3rzdoybbwySqYj2vXe); Vol. V rebuilt, 431 pp, 13/13 gates.
- **2026-12-24: SERIES PREFACE IN** (Wilson's text; `build/preface.py`, every change in `PREFACE-CHANGES.md`), one page, all six rebuilt, page counts unchanged (193 / 416 / 359 / 426 / 431 / 345 = 2,170), gates as before (only the two accepted small-lettering fails). No placeholders left. ✅ "Christianized the commentatorial tradition" swapped with his OK. ⬜ Wilson: back cover copy; read proofs; tracings; then EPUBs; KDP = own OK per volume.
- **2026-12-24, Wilson: "Keep the diagrams"** = the traced diagrams stay (no redrawing), the two small-lettering ones (7748 f137, 7789 f01) included. ⬜ Left: back cover copy, proofs read → EPUBs → KDP per volume.
- **2026-12-24, Wilson: back cover copy APPROVED (all six).** ⬜ Left: proofs read → EPUBs → KDP per volume.
