# RUN — Maximus the Confessor, *Liber asceticus* (PG 90.911–956), queue #11

Opened 2026-11-28 (Opus coordinator) under **Wilson's standing go 2026-11-28: "Keep going on Maximus next work after this is done. No need to check"** (no burn stop;
deploy / push / englishState each still wait for his OK). Expected burn ≈2.5–3M (≈8,400 Greek words at the measured ≈300K/1,000). Models as #9/#10: Opus translation + blind read,
Opus image readers, Sonnet sweep / apparatus / build. English exists: Sherwood (ACW 21, 1955); Berthold (CWS, 1985) → weak badge only.

## Setup 2026-11-28
- **Range** p0459 top (title «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ / ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ / ΛΟΓΟΣ ΑΣΚΗΤΙΚΟΣ / Κατὰ πεῦσιν καὶ ἀπόκρισιν», col. 912; Migne's Latin *Monitum ad librum asceticum*
  is on p0458 below the Or. dom. scholia: not ours) – p0491:46 («… εἰς τοὺς αἰῶνας τῶν αἰώνων. Ἀμήν.»); *Capitum de caritate* follows on p0492.
- ⚠ **Pdf pp. 473–482 are a RE-SCAN of pp. 463–472** (Kraken text identity 0.96–1.0 page for page): reading order **459–472 + 483–491 (24 pages)**; the dup leaves
  recorded in `pg090.json` `duplicateLeaves`. **This is the "10 extra leaves" the map noted between p440 and p699.** Column map: corners read p459 = 911/912, p481 (= p471) = 935/936,
  p482 (= p472) = 937/938, p491 = 955/956, p492 = 957/958 → col = 2×page − 7 to p472, 2×page − 27 from p483. (The queue's «912–956» is right; the pg-heads table's fitted columns for 482–491 were wrong.)
- **Witness:** none (myriobiblos has no *Logos asketikos*). Lost-line audit = kt-lost + seams + the facing Latin only.
- `kt-scaffold.py` WORKS entry added. Kraken launched on the 24 pages (`htr/queue/maximus-liber-asceticus.pages`).
- ✅ Kraken 23/23 (+ p0492 for the Photius tail) → kt-rules 247 changes. **kt-lost:** 3 BODY = the title capitals (CARD gives the title); **p0464 last line LOST (2 Cor 11:27–28) → restored from the plate**;
  p0468 FOOT? = Migne's note (c) (apparatus); **p0491: the whole «ΕΚ ΤΩΝ ΦΩΤΙΟΥ» excerpt (8 lines) was in a footnote-class region → restored by hand from a 600 dpi crop** (`RESTORED-LINES.tsv`).
  ⚠ Lesson: re-running `pg-ocr.sh` on a work dir (to add p0492) re-extracts EVERY page's text/ from xml and wipes hand restorations → re-applied from RESTORED-LINES.tsv. Restore AFTER all OCR.
- **Photius excerpt** (p0491.47 – p0492.17, Bibliotheca on the Liber asceticus + the 400 chapters On Love) = part of this work's range, translated last in la-006 (`FROM PHOTIUS`).
- **CARD** (dialogue shape, numbered sections, no witness, ascetic vocabulary) · GLOSSARY = #10's. ⚠ #10's CARD term block never landed (wrong header match) — the #10 sweep enforced the list; fixed for #11.
- **Chunks** (6, page ends): la-001 p0459–0462 (1,520) · la-002 p0463–0466 (1,690) · la-003 p0467–0470 (1,588) · la-004 p0471, 0472, 0483 (1,208) · la-005 p0484–0487 (1,761) · la-006 p0488–p0492:17 (1,773) = **9,540**.

## Step 1 — translation (Opus). la-001_002 + la-003_004 LAUNCHED 2026-11-28 (beside #10's apparatus reader 1: 3-at-a-time cap); la-005_006 when a slot frees.
- ✅ Brief la-001_002 DONE (≈0.17M): la-001 1,520 → ≈1,897, 38 notes, 63 rows (37 ocr, 13 stray, 6 doubt, 5 space, 2 heading), cols 912–917, title + §1–9; la-002 1,690 → ≈2,022, 39 notes, 65 rows, cols 920–925, §9 (cont.)–19
  (§15 numeral lost, by sequence), ends «νοημά-» rendered whole (T). **p0459 (col. 912) lines 19–36: the right-hand line ends are OBLITERATED by ink damage in our scan** (coordinator saw the plate: black blots over the
  last word of each line). ≈15 line ends rebuilt from hyphenation + Latin (no witness). **Ruling (as the clipped columns): not plate-checkable → `?:blotted_scan` in the image check; the cruces page says
  col. 912's line ends are supplied conjecturally.** Brackets ×13 (all variants; sigla Fr., Al., al., M., «Εr..M. Νο.» unread) — sigla to be read at the image check.
  Least sure: p0465.30 ἄλλῳ → ἄλλως; sigla p0464.46, p0466.33.
- ✅ Brief la-003_004 DONE (≈0.17M): la-003 1,588 → ≈1,890, 36 notes, 76 rows (40 ocr, 9 space, 17 stray, 9 doubt, 1 heading), cols 928–933, §20–29 (§25 printed «κʹ» → by sequence), ends «Foreseeing this,» (προθεω-|ρῶν);
  la-004 1,208 → ≈1,540, 36 notes, 45 rows, cols 936–940 (p0471, 0472, 0483), §30–35, ends mid Isa 1:8. Brackets ×11 (variants; p0468.12 [r. μὴ ἐᾷν ἐν τῷ] keeps the negative; p0468.35 [τῷ Θεῷ] supplied «[God]»).
  Least sure: **p0468.03 παρὰ ῥάβδον — Migne's note (c) says «Nobil. πατρὸς legit»: the apparatus/fixer settles**; p0471.09 ἀκούομεν vs Latin future; p0483.01 Δηλοῖ δὲ.
- la-005_006 LAUNCHED (slot freed).
- ✅ Brief la-005_006 DONE (≈0.19M): la-005 1,761 → ≈2,076, 45 notes, **129 rows** (106 ocr …: dense), cols 941–948, §35 (tail)–40 (§37 numeral lost → by sequence), ends mid Isa 30:15;
  la-006 1,773 → ≈2,229, 47 notes, 82 rows, cols 949–957, §40–45 + Amen + FROM PHOTIUS. Brackets ×10 (variants, sigla Fr., al.; p0489.47 «οὐ παρόψει Fr. οὐχ ὑπερόψει» brackets lost in our Greek).
  **Coordinator plate p0485 foot / p0486 head: NO line lost** — the Greek runs «… οὐρανοῖς· καὶ | διὰ τὸ ἔλεος τοῦ ἁγίου σου Πνεύματος»; the Latin's «propter viscera unigeniti Filii tui» is the Latin's own plus → fixer: drop the [?], T says so.
  Least sure: p0488.40 τοῦ Ἰσραήλ (LXX + Latin Jezreel: English «Jezreel», doubt); p0484.44 ἀνοίσω (LXX ἀνήσω); p0486.20 περιέπεις; p0490.46 σεαυτόν/ἑαυτόν; p0491.39 ἕξωμεν/ἕξομεν.
- **Translation burn ≈0.53M** (0.17 + 0.17 + 0.19).

## Step 2 — sweep (Sonnet, `SWEEP.md`) LAUNCHED 2026-11-28
- ✅ Sweep DONE (Sonnet): 11 edits — «kingdom of the heavens» (βασιλεία οὐρανῶν, plural) ×2; «the brother said» (one present tense); «brothers» not «brethren» ×2; §19 closing quote added; 2 Kgdms LXX locator form;
  ὁ ἐνεργῶν «working in them» unified; 3 verbatim S duplicates → cross-refs. §1–45 once each, in order; seams clean; one T note for p0459; one `[?]` (la-005 §37, settled at the plate → fixer). Left: Only-begotten case follows the Greek.

## Step 3 — image check: `kt-sheet` → **358 rows, 15 sheets** (318 word, 39 line, 1 MISSING); 23 rows on p0459 (blot rule). Brief `IMAGE-CHECK-BRIEF.md`. Readers ONE AT A TIME (Opus): A 001–005 · B 006–010 · C 011–015, after #10's apparatus reader 2.
- ✅ Reader A (sheets 001–005, 120 slots, ≈0.20M): **R 77 · P 7 · M 6 · ? 30** (17 `?:blotted_scan` p0459 — 2 of them blank line ends, not ink; 8 breathing_1bit). **p0465.30 ἄλλως R; negatives p0465.38, p0468.12 R.**
  M: p0464.12 ἐνεδείκνυτα, p0466.49 «τὸ νοῦν», p0462.53 Εἶπε (imperative needed); **3 worn sorts (κ·ὶ p0462.01, ἀντίστηιε p0466.02, Θ·ῷ p0469.04) → coordinator: `?:worn_sort` (single scan: wear vs scan damage undecidable; never a [sic] on it).**
  P: p0460.37 no ὁ (Καί φησιν Ἀδελφός). **Sigla as printed:** p0459.28 [Fr. alterque M. ἡμῖν ἐχαρίσατ-… (blot)] · p0461.06 [All.(?) ἄκουσον τί παρ᾿. Fr. ἄκουε οἷα] · p0461.48 [alt. ἅπτεσθαι] · p0461.53 [all.(?) τὴν διάνοιαν] ·
  p0463.14 [Fr. alterque M. γεννηθεὶς] · p0463.33 [al. πᾶν τὸ ἀνθρώπινον] · p0463.35 [al. κατάγει. Fr. κατῆγε] · p0463.39 [al. τὸν διάβολον] · p0464.46 [Fr. al. M. Nob. ἔργοις] · p0465.27 [al. καὶ κρατήσαντες, τοὺς κρατεῖν ἐλπ. Fr. νικήσαντες, τοὺς κρατεῖν ἐθέλοντας] ·
  p0465.38 [al. οὐ γὰρ] · p0466.19 [Fr. alterque M. συχνὴ] · p0466.32 [al. εὕροι] · **p0467.24 [Sixt. πιστῶν, fidelium]** · p0467.33 [al. πλημμελημάτων] · p0468.12 [Fr. μὴ ἐᾷν ἐν τῷ] · **p0468.19 [ἄλογον fort. leg. Nobil. quod amentem reddit]** · p0468.35 [al. τῷ Θεῷ] · p0469.19 [al. διηνεκῶς καὶ ἀδιαλ.].
  Section numerals seen on the plate: ιϛʹ p0465.32, ιζʹ .51, ιθʹ p0466.45, κʹ p0467.05, κβʹ .29, κϛʹ p0469.18, κζʹ .31. Reader B (006–010) LAUNCHED.
- ✅ Reader B (sheets 006–010, 120 slots, ≈0.21M): **R 52 · P 4 · M 7 · ? 57** (≈45 `?:blotted_scan`). ⚠ **p0484 (col. 941) lines ≈20–55 and the top of p0486 (col. 945): ink blots over the line OPENINGS** (coordinator saw p0484: confirmed).
  la-005's ≈106 ocr rows are largely the translator's fills there (Isa 1 LXX + Latin). **Ruling: as col. 912 — fills displayed, cruces page says the line openings of cols. 941 and 945 (top) are supplied, not plate-checked. §37's numeral (p0484.50) is under the blot.**
  M with sense: p0470.23 ἐκάθησεν (Dan 7:9); **p0484.06 ναῦν for νοῦν** (Rom 1:28); p0485.48 πονηρωτάτῳ; p0485.52 παραδόης; questions ending «.» (M ×3). **P: p0484.44 «οὐκέτι οὐ μὴ ἀνοίσω» printed; p0485/0486 no lost clause (= coordinator).**
  p0484.28 «πάλιν· Ὁρῶν» (main verb ἔλεγεν). p0483.08 Χριστοῦ `?:worn_sort`. Sigla: [Fr. Κυρίῳ ὑμῶν] · **[Sixt. συνεδρίῳ αὐτῶν παιζ.]** (no ἐν) · [Fr. περὶ ἡμῶν] · [Fr. φιλοσκῶπται] · [Fr. περιάκται] · **[Sixt. μάταιον θυμίαμα, non satis apte]** · [Fr. καὶ ἀκαθαρσίας] · [Fr. παραδῷς].
  Reader C (011–015) LAUNCHED.
- ✅ Reader C (sheets 011–015, 118 slots, ≈0.22M): **R 64 · P 9 · M 7 · ? 38.** M with sense: **p0490.46 σεαυτὸν** (Latin *in seipso* = ἑαυτόν); **p0488.40 Ἰσραήλ** (sense + Latin Jezreel); **p0487.54 ἔτι** for ὅτι;
  p0488.50 Ἐξαγόρευσα (LXX Ps 31:5 ἐξαγορεύσω; a real aorist — fixer: English as the LXX/Latin future? T either way). Negatives p0490.50 οὐ σώσει, p0488.02 Μὴ οὐκ, p0489.47 R. p0491.39 ἕξω-|μεν: vowel under the blot (?).
  **Sigla corrected by the plate:** p0488.45 «ὅτι [al. πῶς] ἐνετράπη» (not [ὡς]); **p0488.45–46 «[Six. Ἑώρακας ὡς κατενύγη. Fr. εἶδες ὅτι]»** («Ἐνεῖδες» = Fr. + εἶδες); p0487.28 «[al. ὡς ἀληθῶς. Sic et Fr.]»; p0487.13 «[ἄλ. ὄντως]» (Greek type);
  p0486.28 «[Fr. alterque M. ἀνομήματα]»; p0486.18 ἐγκαταλ[ε]ίπῃς. **More blots:** p0488 l.1–45 openings (mostly legible), **p0490 l.2–13, 16–24, 40, 45 openings**, **p0491 ≈28–40 line ends** → same ruling (cols 953, 955: cruces note).
  The hand-restored Photius lines (p0491.47–54) had no flagged rows; the coordinator transcribed them from a 600 dpi crop.
- ✅ **Image check merged → `IMAGE-CHECK.tsv` (358): R 193 · M 17 · P 20 · ? 128.** kt-apply → `checked/`: 144 applied, 15 applied~, 28 doubt-same, 6 already, **4 NOT FOUND** (p0463.35, p0472.21–22, p0484.28 whole period, p0488.46) → GREEK-PATCHES.

## Step 4 — apparatus (Sonnet, 3 readers of 8 pages, ONE AT A TIME): tiles 70. Reader 1 (pp. 459–466) LAUNCHED.
- ✅ Apparatus reader 1 (pp. 459–466, ≈0.19M): 43 numbered (1–43), 1 lettered ((a) p0466), 14 bracket-inline; 58 lines; 1 note without a call (Matth. xx, 57, key 25 p0463).
  ⚠ It wrote p0459/p0460 after those images had dropped from its context → **coordinator re-read both page feet at the plate: notes 1–3 and 4–12 match exactly.**
  **p0460.25: Migne brackets a whole stretch with no siglum «[πάσας τὰς ἐντολὰς, τοσαύτας γε οὔσας, ποιεῖν; Ἔφη ὁ γέρων· … Καὶ τίς δύναται]»** (a doubled/suspect passage?) → fixer: check la-001's English + T note.
  Reader 2 (pp. 467–472, 483–484) LAUNCHED (told to write each page at once).
- ✅ Apparatus reader 2 (pp. 467–472, 483–484, ≈0.28M): 58 numbered (44–99, then «1», «2» on p0484 — Migne's count wraps at 100), 2 lettered ((b) p0467, (c) p0468 in full), 12 bracket-inline; 4 markers illegible; 73 lines.
  **Coordinator: note (c) matches the p0468 plate (read earlier) word for word — the editor KEEPS ῥάβδον against Nobilius's πατρός («bene autem in lectione, quam sequor»).**
- ✅ Apparatus reader 3 (pp. 485–492, ≈0.33M): 57 numbered (3–11 on p0485, six keys blobbed; then 12–59), 10 bracket-inline, **1 asterisk: the Photius title note «Ad superiorem librum Asceticum, et sequentia capita de charitate.»** (no codex named); 76 lines.
  **Coordinator plate check p-0489 foot: notes 39–46 match** (incl. Migne's «III Cor. vii, 8»; 44 «Psal. xlix, 14, 15»: the reader's [...] is legible as 14 at the plate — build: use «14»).
- **Apparatus total ≈0.80M, 0 unread pages.** ENGLISH-FIXES.md (18 rows). Opus fixer LAUNCHED. BUILD.md written.
- ✅ English fixer (Opus, ≈0.17M): all 18 rows. Every bracket note quotes the plate's siglum; **(c) παρὰ ῥάβδον → «receives nothing beyond the rod»** (editor's construal, Latin *nec praeter virgam aliud recipit*); p0460.25 doublet bracket T note;
  p0484.44 printed ἀνοίσω followed («no more will I bear it»), T on LXX ἀνήσω; **p0488.50 aorist followed: «I said, I declared against myself»** (T: LXX/Latin future); p0490.46 σεαυτόν does not construe → «himself» kept, T;
  la-005 `[?]` removed (Latin plus, T); misprint T notes (Εἶπε, ἔτι, παραδόης); §37 blotted-numeral note; blotted-stretch T notes for cols 941, 945, 953, and p0491 (no column named). Pointer la-006 n19 → «note 25, la-001».
  Coordinator plate reads: **p0461.53 siglum = Greek «ἄλλ.»** (la-001 n33 fixed); p0461.06 «[All.» confirmed Latin italic; **p0491's Greek is col. 956** (BUILD.md fixed).

## Step 5 — build (Sonnet, `BUILD.md`) LAUNCHED 2026-11-28
