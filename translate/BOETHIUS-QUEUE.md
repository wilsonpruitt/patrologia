# BOETHIUS QUEUE — Boethius in Migne (PL 63–64), smallest and least known first

Written 2026-12-02. Wilson: "put a queue order of Boethius starting with the smaller and lesser known" (a donor's request).
Source: `data/works.json` (26 works attributed to Boetius; word counts are Migne's Latin from the Corpus Corporum TEI,
already on disk, so **no OCR/Kraken step**: the Latin base is the plate-checked TEI route used for the other PL works).
Each work is its own run with its own go (model + burn), its own `translate/<slug>/RUN.md`, shipping to `migne.app/pl/<vol>/<slug>/`.

## Rules for this queue
- **Order = tier, then size ascending.** Tier A (obscure, mostly doubtful or spurious attributions) → B (the short
  *Opuscula sacra*, famous, English exists) → C (the logic corpus, ascending) → D (the famous trio, last).
- **Badge:** "First English translation" only where `workStatus` is verified `none` (none is, for any of these). Every
  entry below defaults to **"New English translation"**; do NOT go hunting to upgrade it (CLAUDE.md rule 8).
- **Attribution is not settled for Tier A.** The Migne title says Boetius; several are probably not his. The notes
  column is from memory and is **unverified**: check before any about-text names an author. Migne's heading is what we print.
- **Cost is unmeasured for Boethius Latin.** Maximus Greek ran ≈250K tokens per 1,000 words, including OCR. Latin from clean
  TEI should be cheaper; **A1 + A2 are the calibration pair** (they share columns 1217–1224). Quote a measured rate
  after them, then cost the rest. Hard stop before each run: "which model, and go?"

## ▶ REMAINING, queued 2026-12-06 (Wilson: "queue up the rest of … boethius")
Live: A1–A8, B1–B4, C1–C10. Measured tier C rate ≈ 111K tokens per 1,000 words (C1–C7 ≈ 15M; C8–C10 ≈ 12.6M).
Each row still needs its own "which model, and go?".

| # | work | words | est. burn | before it runs |
|---|---|---|---|---|
| C11 | In De interpretatione, ed. minor | 43,776 | ≈ 5M | ✅ glossary RULED (Wilson 2026-12-19): *colligere* = "to infer" where it draws a conclusion (as 7772); *subalternus* = "subaltern" (as 7773/7789). Live outliers (7788 "collect"; 7787/7788 "subalternate") left as shipped. ✅ GO: Opus |
| C12 | Commentaria in Topica Ciceronis | 57,270 | ≈ 6.5M | ✅ GO Opus 2026-12-19; BUILT LOCALLY ≈6.4M, preflight 13/13; awaits Wilson's About read + deploy/push/ours OKs |
| C13 | In Categorias Aristotelis | 58,284 | ≈ 6.5M | |
| C14 | In De interpretatione, ed. maior | 108,131 | ≈ 12M | ✅ LIVE + ours 2026-12-22 (≈9.7M); text 7770; brief `data/briefs/BOETHIUS-C14-BRIEF.md`, run `translate/boethius-c14/RUN.md` |
| D1 | De consolatione philosophiae | 26,419 (text tier) | ≈ 3.5M text tier; Interpretatio/Notae unestimated | ✅ **scope RULED (Wilson 2026-12-19): (a) text tier only**, Interpretatio as witness (LV7), Notae unrecovered and said so on the page; (b)/(c) kept for a print edition. ✅ glossary rows *aevum*, *animus* RULED 2026-12-22 (`translate/boethius-verse/GLOSSARY.md`); ✅ 7747 listed in `data/pl-verse.json`. ✅ **LIVE 2026-12-23 + ours** (dpl_3ZFMTeya5TyNFjV3eeLNq9iUPFW5, ≈4.3M); run `translate/boethius-d1/RUN.md` |
| D2 | De arithmetica | 28,432 | ≈ 4M (3.5–4.5M) | ✅ brief written 2026-12-23, `data/briefs/BOETHIUS-D2-BRIEF.md`: 76 tables + 51 diagrams counted, all absent from the TEI. ✅ **LIVE 2026-12-23 + ours** (dpl_5s99fmUyhjRikddq9ECBHsavhoZr, ≈4.15M), run `translate/boethius-d2/RUN.md` |
| D3 | De musica | 34,158 | ≈ 6M (5.5–7M) | ✅ brief written 2026-12-23, `data/briefs/BOETHIUS-D3-BRIEF.md`: ≈390 lettered notes (Glareanus's readings), 39 tables + 112 diagrams, ≈30 inline musical signs, all absent from the TEI. ✅ GO Opus 2026-12-23; translated + BUILT LOCALLY 2026-12-23 (≈6.1M), run `translate/boethius-d3/RUN.md`; ✅ LIVE 2026-12-23 (dpl_CzmDUhzqcCgrRRxESXjNJ44SFzNR), ours |

**Remaining ≈ 356K words ≈ 40–45M tokens** (more if D1 takes the Interpretatio or Notae).

## Progress and the measured rate
- ✅ **A1 + A2 (7790, 7792) BUILT LOCALLY 2026-12-02**, preflight 10/10, nothing deployed or pushed, `englishState` NOT set.
  Wilson: "Opus go." Steps: chunk (3 chunks) → notes stint (Opus, pp. 616–619, 14 lettered notes) → translation + inline plate
  read (Opus) → verify + plate-gate + build + index → blind polarity read (Opus, 48 negation sites, 0 defects, 1 construction
  crux logged) → preflight. **Measured, subagent tokens: notes 173K + translation 245K + blind read 80K = ≈ 498K for 2,150 words
  (≈ 230K per 1,000 words, all-in; not counting this orchestrator).** That is close to Maximus's 250K, NOT cheaper: dense
  codex-variant notes and a clipped page cost what OCR would have. Use ≈ 230K/1,000 words for the rest of Tier A.
- ⚠ Lessons: (1) PL 64 scan `raw/scans/pl064/pl064.pdf`, **PDF page = (col + 15)/2**; second printing
  `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (labelled Augustine, is PL 64), **page = (col − 13)/2**. (2) Every
  A-tier page may carry lettered codex-variant notes, so the "spot check" is really a full notes read. (3) The collatinus
  venv from the Air is dead; use `~/.venvs/collatinus-arm/bin/python scripts/build-lookup.py` (pycollatinus needs the
  `collections.abc.Callable` one-line patch, already applied there).
- ✅ **A3 *De unitate et uno* (7749) BUILT LOCALLY 2026-12-02**, preflight 10/10 (local only, `englishState` unset). Plates 541–542 of
  `raw/scans/pl063/pl063.pdf` (**PDF page = (col + 7)/2**), checked zero for notes (no foot notes, no authorship note). ONE combined
  Opus stint (notes + re-chunk + anchors + translate + plate read) = **234K tokens for 1,748 words (≈134K per 1,000)**, plus a blind
  read 88K → ≈ 322K all-in (≈ 184K per 1,000). Combining the stints was ≈ half the per-word cost of A1/A2, but that gap is mostly
  A1/A2's 14 dense codex-variant notes; budget **≈ 130–190K per 1,000 words for a no-notes work, ≈ 230K when notes are dense.**
  Blind read: 4 source-side polarity sites (Migne's printing: 1075B, 1075C, 1076A, 1078C), 0 ours; all four in the cruces, English
  kept literal. One TEI patch (1078A *propositione*; plate wins over CC's *praepositione*).
- ✅ **A4 *Confessio fidei* (7779) BUILT LOCALLY 2026-12-02**, preflight 10/10, local only. 2 chunks, pp. 684–686 of `pl064.pdf`.
  ⚠ **THE PL 64 PAGE MAP DRIFTS: `(col + 15)/2` at cols 1217–1224 (A1/A2) but `(col + 35)/2` at cols 1313–1338 (A4); p674 = 1313/1314,
  p684 = 1333/1334. CALIBRATE AT THE PRINTED CORNERS FOR EVERY WORK.** Second printing `pl064-w2`: page = (col − 13)/2 held at 1333–1338.
  Two asterisk notes (Migne's editor's authorship argument on p684; Greek/Latin parallels mid-page on p686). **Measured: stint 299K +
  blind read 75K = ≈ 374K for 1,922 words (≈ 195K per 1,000)**; blind read 0 sites. **Title question for Wilson:** plate head is
  *Brevis fidei christianae complexio*, our records/running head say *Confessio fidei*; shipped as *Confessio fidei*, about text names both.
- ✅ **A5 *Ars geometriae et arithmeticae* (7745) BUILT LOCALLY 2026-12-02**, preflight 10/10, local only. 5 chunks, 4,776 words, TWO sequential
  Opus stints (stint 1 notes + chunks 0–1 + whole-work glossary 323K; stint 2 chunks 2–4 276K) + blind read 107K = **≈ 706K (≈ 148K per 1,000
  words)**. No foot notes (checked zero), one figure (F1, 1356: described in the cruces, not reproduced). Work starts at the FOOT of col 1352
  on p681. **PL 63 page map: `(col + 11)/2` at cols 1349–1364 (it was `(col + 7)/2` at 1075–1080): it drifts, calibrate per work.**
  ⚠ **TWO PRINTINGS: our scan (`pl063.pdf`) and the TEI's copy text are DIFFERENT PRINTINGS of Migne's PL 63** (same line breaks; 50+ small
  differences and 3 numerals); a second printing is on disk (`raw/scans/pl063-w2/`, `204unkngoog` page = (col+15)/2, `208unkngoog` (col+7)/2) and agrees
  with the TEI at every difference. English translates the TEI twin. **Ruling owed by Wilson: extend translation-style E11 (ruled for PL 122) to PL 63?**
  Six sites (1355B, 1361A, 1361B, 1361C, 1363A, 1363C) follow our scan's printed reading where the TEI's does not construe. (a) extend E11 and
  patch the TEI at all six (English then agrees with its Latin pane) or (b) revert the English to the TEI literally. Cruces §Z has the list.
  TEI patches applied: 1359C *opulentia*, 1362A *In secunda parte* (both printings + our scan agree). Blind read: 6 sites, 1 ours (the 1355B
  one above), 5 Migne's/the printings' (*nullus*/*Nilus*, *servus* for an ordinal, 416/496, 150/546/152 numerals).
- ✅ **A6 *De disciplina scholarium* (7783) BUILT LOCALLY 2026-12-02**, preflight 10/10, local only. 6 chunks, 6,616 words, THREE sequential Opus
  stints (326.9K + 251.6K + 281.8K) + blind read 123.8K = **≈ 985K (≈ 149K per 1,000 words)**; same rate as A5, so for words-over-5K works budget
  ≈ 150K per 1,000. Pages 619–626 of `pl064.pdf`, `(col + 15)/2` (confirmed at both ends; p627 is a stray leaf of 1219/1220). No foot notes on any
  page (checked zero). Second printing `pl064-w2` (page = (col − 13)/2) is a DIFFERENT SETTING and was collated at every difference: the TEI follows
  OUR scan almost everywhere. 8 TEI patches applied where both printings contradict the TEI (assistere, lascivire, Pyrrhi, assignabat, in fine,
  libellis, meridianus, Subministrantium); held (one witness unclear): 1234C *uti*, 1238B *Caute*, 1230D *artocopi*. Two `[cj:]` (1226D *nullatenus*,
  1233C *proba* for *probra*). Blind read ≈ 170 negation + 141 comparative sites: 3 findings, 1 ours (*si minus* → "if not", fixed), 2 the source's.
  **The verse: eight lines, rendered line for line, literal, NOT a verse pilot; TEI runs line 1 onto the prose; Wilson decides on a pilot.**
- ⚠ **RULINGS OWED BY WILSON (collected):** (1) **Extend translation-style E11 ("follow the printing that construes", ruled for PL 122 only) to PL 63/64?** Sites:
  A5 six (1355B, 1361A, 1361B, 1361C, 1363A, 1363C: English follows our scan where the TEI does not construe) and A6 TEN dropped-letter fragments
  (1225D *es et*, 1226C *li et*, 1226D *De et*, 1230D *es*, 1231C *al quo*, 1232B *a finium*, 1232D *bima um*, 1234C *inte est*, 1237D *favo is*; plus 1231D *cuja*)
  that the TEI copies from our scan and the second printing prints whole; the English carries the fragments in italics. If extended: patch the TEI (cheap) and
  the English renders whole words. (2) Titles: A4 and A5 plate heads differ from our records. (3) The verse: pilot or leave.
- ✅ **(1) RULED AND APPLIED 2026-12-02: E11 extended to PL 63/64** (commit `27da30ae`). `translation-style.md` E11 carries the extension; the TEI
  is patched TOWARD the construing printing (`data/tei-patches/7745.json` six sites toward our scan; `7783.json` thirteen toward the second printing:
  *esset, licet, Debet, est, artocopi, aliquo, cujas, affinium, bimatum, interest, uti, favoris, Caute*); the English has whole words (12 edits in
  7783, none needed in 7745); sentence ids unchanged (243 / 343); verify + plate-gate pass; both rebuilt, preflight 10/10. No `[sic:]`/`[var:]` for a
  printing difference; the cruces record the other printing. `data/briefs/7783-PENDING-TEI-PATCHES.md` is SUPERSEDED by this (its held three are applied).
- ✅ **(3) VERSE PILOT DONE 2026-12-02 (Fable, inline).** `translation-style.md` has a new section "Latin verse (Boethius, PL 63–64)", rules
  **LV1–LV11** (LV, because L1–L8 are the liturgical ordines and V1–V10 Greek verse). Anchor + glossary: `translate/boethius-verse/` (*Consolatio*
  I m.1 elegiacs, I m.7 adonics, III m.9 hexameters, all read at the plate with their ARGUMENTA; A6's eight lines). A6: ONE English line changed
  (line 7, "I pray you, O young men"); four of its lines do not scan by classical quantities and stand as printed (cruces).
  ✅ **PL verse mode BUILT the same day** (`data/briefs/PL-VERSE-MODE-BRIEF.md`, status block): opt-in per work in `data/pl-verse.json`; 7783 listed,
  re-chunked, English renumbered, rebuilt, preflight 10/10. **Add 7747 to `data/pl-verse.json` (with `"boldNumerals": true`) BEFORE chunking it.**
- ⬜ Wilson: read the DRAFT about texts (`data/work-about.json` 7790, 7792, 7749, 7779, 7745, 7783) + the RECENT lines; then strip DRAFT → rebuild →
  ONE deploy (own OK) → push (own OK) → `englishState: "ours"` (own OK).
- ✅ **A7 *De diffinitione* (7782) BUILT LOCALLY 2026-12-02**, preflight 10/10, local only. Pages 451–460 of `pl064.pdf`, **(col + 11)/2** (not A6's +15); second printing (col − 9)/2. **Migne prints the whole work as ONE paragraph** (both printings), so ONE chunk of 8,103 words, translated in three sentence-range stints (s1–106, s107–205, s206–313) appended to one `⟦p1⟧`. Opus: 329K + 202K + 199K + blind read 117K = **≈ 847K (≈ 105K per 1,000 words)**. No foot notes (checked zero). 9 TEI patches (3 E11 toward the second printing, 1 toward ours, 2 Greek breathings, *eum*/*cum*, *quod*/*quo*, a Greek accent). One `[sic: *sorte*]` (910B, both printings). Blind read: 1 source site (910B, Cicero's question printed with a full stop, plate read), 0 ours. ⚠ Stint 1 dropped the tail of its last sentence; stint 2 caught it. ⚠ `merge-stint-plate-reads.mjs` re-serializes `data/plate-reads.json` (JS reorders numeric keys: a 29,725-line rewrite, reverted); it now refuses and writes a block to splice as text.
  ⬜ Wilson: read the DRAFT about text (`data/work-about.json` 7782) + RECENT line → strip DRAFT → rebuild → ONE deploy (OK) → push (OK) → englishState (OK).
- ✅ **TIER B LIVE 2026-12-03, ours** (deployed + pushed at f21eee7e; Wilson approved titles/thou/Lonitate as built). Was: **built locally 2026-12-02** (commit cfb9a2bb): 7780 De Trinitate, 7786 De praedicatione, 7791 Quomodo substantiae, 7785 Contra Eutychen; ≈1.49M all-in; preflight 11/11. ⬜ Wilson: read the four DRAFT about texts; decide (1) add Migne's printed titles? (2) "thou" for singular address to John the Deacon? (3) 1301B *Lonitate* patched-to-plate + [sic:]; then strip → deploy (OK) → push (OK) → englishState (OK). Next: Tier C (C1 De divisione).
- ✅ **TIER A COMPLETE 2026-12-02**: A1–A8 live and ours (A8 commit 306d3efc; 1317B *exterior* kept by Wilson). ▶ **Next: Tier B** (needs "which model, and go?").
- ✅ **A8 Stage 0 (figure machinery) BUILT 2026-12-02 (Sonnet)**: traced vectors + text captions, tables as HTML; tested end to end, old/new builder identical on 5 works; preflight 11/11. ▶ **Next: A8 Stages 1–3 (Opus, three stints + blind read; ≈1.2–1.7M)** per `data/briefs/BOETHIUS-A8-BRIEF.md`; needs "which model, and go?". (Old line kept below.)
- ▷ Was next: A7 *De diffinitione* (8,095 words, PL 64.891B–910C; probably Marius Victorinus) ≈ 1.2M; A8 *Geometria* (8,188 words, PL 63.1307A–1352C; heavy DIAGRAMS: p680 is full of figures) ≈ 1.3M+ and a figure-handling decision first. Calibrate the map at the printed corners for each.

## Tier A — obscure, short (≈33,400 words)
| # | idno | work | PL col. | words | notes (unverified) |
|---|---|---|---|---|---|
| A1 | 2797 | Distinctio locorum rhetoricorum | 64.1221D–1224C | 683 | rhetoric; pair with A2 |
| A2 | 2799 | Speculatio de rhetoricae cognatione | 64.1217C–1222C | 1,470 | rhetoric; shares columns with A1 |
| A3 | 2756 | De unitate et uno | 63.1075A–1078D | 1,748 | probably Dominicus Gundissalinus, not Boethius |
| A4 | 2786 | Confessio fidei (plate head: *Brevis fidei christianae complexio*; = *De fide catholica*, Opuscula sacra IV) | 64.1333A–1338C | 1,922 | ✅ built; NOT obscure: genuine Boethius by current scholarship, English exists |
| A5 | 2752 | Ars geometriae et arithmeticae (plate head: *Boetii liber de Geometria*) | 63.1352D–1364D | 4,776 | ✅ built; pseudo-Boethian surveyors' handbook + number ratios |
| A6 | 2790 | De disciplina scholarium | 64.1223D–1238D | 6,616 | ✅ built; medieval school-life treatise in 6 chapters + 8 verse lines; starts at the foot of p619 |
| A7 | 2789 | De diffinitione | 64.891B–910C | 8,095 | ✅ built locally 2026-12-02; Marius Victorinus per modern scholars; ONE printed paragraph |
| A8 | 2771 | Geometria (✅ LIVE 2026-12-02, ours; 137 traced figures + 2 tables) | 63.1307A–1352C | 8,188 | pseudo-Boethian; diagrams, so image care |

## Tier B — the short theological tractates (≈10,800 words; English exists, weak badge)
| # | idno | work | PL col. | words |
|---|---|---|---|---|
| B1 | 2793 | De praedicatione trium personarum | 64.1299D–1302C | 540 |
| B2 | 2798 | Quomodo substantiae bonae sint (*De hebdomadibus*) | 64.1311A–1314C | 1,374 |
| B3 | 2787 | De Trinitate | 64.1247–1256A | 2,947 |
| B4 | 2792 | De persona et naturis duabus (*Contra Eutychen*) | 64.1338D–1354D | 5,911 |

## Tier C — the logic corpus, ascending (≈ 489,000 words in all, so a long tail)
| # | idno | work | PL col. | words |
|---|---|---|---|---|
| C1 | 2791 | De divisione | 64.875D–892A | 6,229 |
| C2 | 2779 | Interpretatio Elenchorum sophisticorum | 64.1007C–1040D | 13,753 |
| C3 | 2788 | De differentiis topicis | 64.1173B–1216D | 17,434 |
| C4 | 2780 | Interpretatio Posteriorum analyticorum | 64.711C–762B | 22,461 |
| C5 | 2795 | De syllogismo hypothetico | 64.831B–876C | 22,755 |
| C6 | 2796 | Dialogi in Porphyrium | 64.9A–70D | 25,849 |
| C7 | 2794 | De syllogismo categorico | 64.761C–832A | 27,044 |
| C8 | 2781 | Interpretatio Priorum analyticorum | 64.639A–712C | 33,873 |
| C9 | 2784 | Commentaria in Porphyrium | 64.71A–158D | 36,715 |
| C10 | 2782 | Interpretatio Topicorum | 64.909D–1008C | 41,667 |
| C11 | 2778 | In De interpretatione, ed. minor | 64.293D–392D | 43,776 |
| C12 | 2785 | Commentaria in Topica Ciceronis | 64.1039D–1174A | 57,270 |
| C13 | 2776 | In Categorias Aristotelis | 64.159A–294C | 58,284 |
| C14 | 2777 | In De interpretatione, ed. maior | 64.393–640A | 108,131 |

## Tier D — the famous trio, last
| # | idno | work | PL col. | words |
|---|---|---|---|---|
| D1 | 2754 | De consolatione philosophiae | 63.580D–870A | 26,419 |
| D2 | 2753 | De arithmetica | 63.1079A–1167A | 28,432 |
| D3 | 2755 | De musica | 63.1167C–1300B | 34,158 |

⚠ Count includes the verse of the *Consolatio*; many English translations exist, so this would be a "New" badge.

### D1 scoping, found by the verse pilot at the plate (2026-12-02): decisions for Wilson BEFORE D1 is estimated
Migne reprints Callyus's Delphin edition, and the page has **three tiers**. Our TEI (text 7747) has only the first.
1. **TEXT**: 39 metra (908 verse lines) + the prosae, with an italic ARGUMENTUM before each (in the TEI). The 26,419 words are this tier.
2. **INTERPRETATIO**: a prose paraphrase of every metrum, under the verse. NOT in the TEI. ≈ the length of the verse again.
3. **NOTAE**: a lemma-keyed, numbered commentary on prose and verse alike. NOT in the TEI. It is the bulk of most pages (the bold edition-page
   numerals show three or four verse lines to a Delphin page), so it may well exceed the text in words. Unmeasured.
Also on the plate: an asterisked foot note naming the metre at each metrum's head; raised letter and numeral keys in the prose; bold edition-page
numerals (342 in the TEI, as `<emph>`), which the VARIAE LECTIONES (cols 863–870, Vallinus; in the TEI) cite by page and line.
**To decide:** (a) translate the text tier only, with the Interpretatio used as a witness (LV7) and the Notae left unrecovered, stated on the page;
or (b) recover and translate the Interpretatio; or (c) recover and translate the Notae too (a plate-OCR job on ≈145 pages, of the Dorotheus kind).
The exhaustiveness rule governs passes over a layer once it is in scope; WHICH tiers are in scope is this decision. (b) and (c) each need their own
estimate. The two glossary rows once open here (*aevum*, *animus*) were RULED 2026-12-22; *aevum* does not in fact occur in V pr. 6.
TEI faults already seen in three metra: two full stops where the plate has commas (I m.1 line 1, I m.7 line 28), one missing pentameter indent.

## Not in this queue
- idno 3646 *Annales de gestis Caroli Magni* (Poeta Saxo, PL 99): matched "Boetius" in a note; not Boethius.
- The commentary on the *Consolatio* at 64.1239–1246 is in A6's neighbourhood but is a separate text; check its attribution
  if it comes up.
- Wilson to decide: if the donor wants a particular work (e.g. the *Consolatio*), it moves to the front.

## Open questions for Wilson
1. Did the donor name a work? (If so, it jumps the queue.)
2. Shipping target: migne.app only, or also a Wroot Press book? (Tier A/B together ≈ 44K words would make a small volume.)
3. Start with A1 + A2 as the calibration pair?

## Print edition: Greek comparison (Wilson, 2026-12-20)
Wilson: *"When we do the print edition I want to compare the Latin to a Greek version."* Applies first to C13 7769 *In Categorias*, and by the same logic to the other commentaries on a Greek text: 7771 (*De interpretatione*, ed. minor), C14 (ed. maior, if shipped), 7789/7777 (Porphyry's *Isagoge*).
- **What is compared:** Boethius's lemmata (his own Latin translation) against the Greek. In 7769 they are 121 whole italic paragraphs, ≈9,500 of 58,200 Latin words (16%), so each aligns to a Bekker range.
- **Which Greek:** a public-domain text only, e.g. Bekker (Berlin 1831) or Waitz (*Organon*, 1844–46) for Aristotle, Busse (CAG IV.1, 1887) for Porphyry. Minio-Paluello's OCT (1949) and the *Aristoteles Latinus* edition of Boethius's translation are in copyright: Zelzer rules (local verifier only, never transcribed or republished).
- **Not on the site.** The web edition stays as built (Latin as printed, no correction toward the Greek, per the tier rule). The comparison is a print-layer apparatus, decided per work at the print promotion.
