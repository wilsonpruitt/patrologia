# RUN — E8, Eriugena, *Versio operum S. Dionysii* (PL 122.1025–1194C; idno 9184; class C)

Opened 2026-12-09 (Opus coordinator). **Wilson's go: "Opus go"** on the stated ≈6–9M tokens, multi-session.
Queue: `translate/ERIUGENA-QUEUE.md` (E8 row; order ruled 2026-12-08: after the Greek Dionysius, so the `[gr:]` glosses cite OUR Dionysius English). Gap map `data/briefs/PL122-ERIUGENA-GAP-MAP.md`; witnesses `data/briefs/PL122-WITNESSES.md`.
Binding register: `translation-style.md` "Eriugena — register rules E1–E9" (E1–E28; class C = E20–E28, written for E6 with Maximus, here applied with Dionysius in Maximus's place) + E11.
Model run (class C): `translate/eriugena-versio-ambiguorum/` (E6: SETUP, CARD, CONTEXT, GLOSSARY, CROSSWALK, PILOT, RUN, BLIND-FIXES). Latin-side model: `translate/eriugena-e3-ierarchia/` (E3, live).
Our Dionysius English (cited, never borrowed — E27): `/pg/3/de-caelesti-hierarchia/`, `de-ecclesiastica-hierarchia/`, `de-divinis-nominibus/`, `de-mystica-theologia/`, `epistulae/`; glossary `translate/dionysius/GLOSSARY.md` §§ 1–27.
≈56K words (queue). Seam with 9183 (E6) at 1193–1194.

## ✅ Setup DONE (2026-12-09, Sonnet) — full report `SETUP.md`; `CROSSWALK.tsv` (75 rows), `CHUNKS.tsv`, `CENSUS.md`, `FOOT-INVENTORY.tsv`, `CARD.md` + `GLOSSARY.md` (DRAFT/seed)
- **Chunked** (`chunk-work.mjs 9184`, default 1200/1600): **49 chunks, 671 column marks, 56,097 words** (queue 55,995), cols 1025–1194C with no gap; 13 non-monotone anchors at book/front seams; capitula tables scrambled in the TEI. `src/latin/9184/` written. `data/volumes.json` md5 unchanged.
- **Inventory:** Testimonia I–III (Nicholas I ×2, Anastasius) 1,322 w · dedicatory verses 141 · Praefatio 1,248 · CH 10,464 (1036A–1070C) · EH 13,901 (–1112B) · DN 21,555 (–1172B) · MT 1,355 (–1176C) · Epp. I–X 5,983 (–1194A) · verses on Rome 93 (1194A–C). Seam with 9183 at n635 exact at text level; labels 1193C/1194C collide (resolver chooser).
- **Plate:** leaf = (odd col + 77)/2, n551 (1025/26) … n635 (1193/94) = 85 leaves, all corners read, 0 mismatches. Google Princeton `PA<odd col>` works (PA1025, PA1029). **PG 3/4 do not reprint Eriugena's version** (PG 3 only cites it, prints Corderius's Latin): no second printing, E11 only, E26 not applicable.
- **Floss, counted not transcribed (every leaf's foot viewed):** **845 VL** (851 entries with 6 starred) on all 85 leaves, front-loaded (n551–562 = 386); **271 NOTAE** on 63 leaves, almost all Scripture locators (n597 66, n598 26), ~10 prose. Coverage `partial` entry added for 9184.
- **Stints:** 10 (S1a, S1b, S2–S9), three at a time, 4 rounds, each ending at a section boundary; round 1 = S1a, S3, S5 with harmonisation before round 2. **No separate pilot** (E6's card transfers; round 1 is the pilot).
- **Burn:** ≈ 6.5–8M, central ≈ 7M, inside the stated 6–9M.
- **Rulings owed:** Testimonia in/out (propose in); verses on Rome (in); Floss's Scripture-locator NOTAE class (`fn` + English `[nt:]`; index?); verse-as-lines; epigrams/EH summary as printed; chunk size (keep default?); pilot vs round-1; page ids and the 1193/1194 resolver. Registry proposal (not added): key 9184, work 4160, slug `versio-operum-s-dionysii`, citRange 1025–1194.

## Coordinator after setup (Opus, 2026-12-09)
Setup accepted (56,097 words, 49 chunks, 85 leaves corner-read; no second printing: E11 yes, E26 no; VL 845, NOTAE 271; burn ≈6.5–8M, inside the go). Rulings, all as the setup recommends:
1. Testimonia I–III **in**, headed "Testimonia" (not Eriugena: byline as printed). 2. Verses on Rome **in**. 3. Scripture-locator NOTAE: `[fn:]` Latin + short English `[nt:]` locator, English book names; scripture-index reading of them = later script work, not now. 4. Verse: one English line per Latin line, no rhyme. 5. Epigrammata and the EH summary: rendered as printed. 6. Chunker default kept; stints group at section ends. 7. **No separate pilot: round 1 is the pilot**, then a harmonisation + GLOSSARY § before round 2; 10 stints / 4 rounds as `CHUNKS.tsv`, Opus. 8. Page ids and the 1193/1194 two-works resolver as E6 RUN §5.
Flags for the stints: the sigla-block page (S1a), the title banner TEI patch (E13), `maqno`, `ἀποφατικαἰ` at the plate. CARD adopted (DRAFT box removed).

## Round 1 DONE (Opus stints S1a, S3, S5; 2026-12-09)
S1a 0000–0003 (front + CH 1; 253 VL, 7 NOTAE, 3 [gr:]); S3 0014–0018 (EH 1–3; 53 VL, 22 NOTAE, 83 [gr:]); S5 0025–0029 (DN 1–3; 60 VL, 100 NOTAE, 31 [gr:]). Reports `reports/S1a.md`, `S3.md`, `S5.md`; notes TSVs, TEI patches, plate reads in `reports/`. Inventory corrections: n553 46 VL (two blocks), n557 42, n581 NOTAE 6, n595 14.
Coordinator rulings → `GLOSSARY.md` § R1. Next: harmoniser (Opus, English only) ∥ integrator (Sonnet: merge notes TSVs, TEI patches, injector multi-letter keys, stamping — Latin/data only).
⚠ Live DN Greek owes two repairs found by S5: 684A παρἔργου (plate παρ-|έργου), 648A Θεολογικὰς (plate θεολογικὰς) — fix before the next migne.app deploy.
