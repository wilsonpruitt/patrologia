# RUN — Victorine queue, tier A (the minor Victorines)
Opened 2026-12-14 (Opus coordinator). Wilson: "Let's do Victorine a" + model **Opus**; decisions answered the same day:
1. Tier order: A first (his choice of A).
2. **A7 Adam of St Victor (11328 + 11514): Fable verse pilot FIRST.** A7 is NOT in this Opus run; it waits for a Fable session that
   extends `translation-style.md` for rhymed accentual sequences. Wrangham 1881 (PD) exists.
3. **Absalon's *Sermones* (PL 211): check the attribution, report, add as A9 only on Wilson's OK.**

Scope of this run: **A1–A6 (the abbots' letters) + A8 (Walter, *Contra IV labyrinthos*)** ≈ 31.3K words. Estimate at ≈110–150K/1,000
words ≈ **3.5–4.7M** all-in (setup, stints with inline plate reads, harmonise, blind reads, fixers, build).
Score: `translate/VICTORINE-QUEUE.md`. Pipeline: `translation-runbook.md`; precedent: `translate/eriugena-e7-praedestinatione/RUN.md`.
Badge: "New English translation" by default (rule 8: no hunting). Bylines as Migne prints them; doubts in the About text.

| # | idno | work | PL cols | words |
|---|---|---|---|---|
| A1 | 11513 | Achard, *Epistolae* | 196.1381B–1382D | 411 |
| A2 | 11517 | Gilduin, *Epistolae* | 196.1379A–1382A | 435 |
| A3 | 10826 | Auctor incertus (Gausselmus S. Victoris **Massiliensis**?), *Epistola* | 166.1335C–1338D | 960 |
| A4 | 11516 | Ervisius, *Epistolae* | 196.1381D–1388D | 2,064 |
| A5 | 11518 | Guarinus, *Epistolae* | 196.1387D–1398B | 3,031 |
| A6 | 11525 | Odo, *Epistolae* | 196.1399A–1418B | 6,920 |
| A8 | 11577 | Walter of St Victor, *Contra IV labyrinthos Franciae* (excerpta) | 199.1129A–1172A | 17,454 |

⚑ **A3 flag (coordinator, 2026-12-14):** works.json names the author "Gausselmus S. Victoris *Massiliensis*?" — St Victor of
**Marseille**, not the Paris abbey. It is in the queue because of the name; it is not a Paris Victorine. Kept in the run (small),
byline and About say what Migne prints and what is doubted. Wilson may drop it.

Scans: PL 196 on disk `raw/scans/pl196/patrologiaecurs104unkngoog.pdf`, **PDF page = (col + 41)/2** (verified 2026-08-31 on 11535/11550;
re-check corners at this range). PL 166 + PL 199: to download at setup (rule 6, runbook 4a‴).

## Log
- 2026-12-14: run opened; setup (Sonnet) launched with `SETUP-BRIEF.md`; Absalon attribution check launched separately.
- 2026-12-14: **Absalon check DONE** (`ABSALON-CHECK.md`): identity with Absalon abbot of St Victor 1198–1203 **disputed** (Poirel 1998,
  Ziegler 1998, Prelog distinguish; Courcelle 1972, Rouzies 1912, Bonnard conflate; Włosiński 2024 agnostic). Common ground: the
  Springiersbach abbot was earlier a canon at St Victor, Paris. PL 211.13–294D, 113,447 words (TEI 11771, work 6721). English: Feiss 2018
  (VTT 8) has 4 sermons only. A9 = Wilson's call (≈12–17M at queue rates); if added, byline as Migne, About says the identity is unproved.
- 2026-12-15: **Wilson: skip A9 for now.** Absalon parked (not dropped); `ABSALON-CHECK.md` stands if he revisits.
- 2026-12-14: **SETUP DONE** (Sonnet, ≈0.5M; `SETUP.md`): 29 chunks / 32,113 words; maps PL196 (odd col+41)/2 pp710–729, PL166 (odd col+15)/2
  pp675–676, PL199 145unk (odd col+39)/2 pp584–605, PL199 10unk (odd col+35)/2 (second witness for A8). One apparatus layer: 18 numbered
  historical foot notes (A3 (1); PL196 (28)–(44)), absent from the TEI. Burn re-estimate 4.3–4.6M (inside the stated 3.5–4.7M go).

### Coordinator rulings on SETUP § 8 (2026-12-14)
- **Notes:** the 18 numbered notes are editors' PROSE (historical: who the persons are, where printed), not Migne's *Forte* conjectures:
  layer **`fn`** (as Floss's notes in E7), key = the printed number, English **`[nt:]` translated in full** (content test, Pattern 15).
  Recovered BEFORE translation (prep step), so the stints translate injected Latin. Not `[cn:]`.
- RULING 4 (title blocks patched from the plate, E13 banner convention): YES. RULING 5 (both A8 capitula lists to plate order; 18-vs-26 kept
  as printed + crux): YES. RULING 6 (1130C→1130B; book-heading bare anchors left): YES. RULING 7 (A3 kept, flagged): YES pending Wilson.
  RULING 8 (Notitiae, Epitaphium out): YES. RULING 9 (A8 byline Walter; Bulaeus named as excerpter in the About/title): YES.
  RULING 10 (heads `## LETTER I.` / `## BOOK ONE`): heads are TRANSLATED from the Latin head line 1:1 per the runbook; no invented labels.
  RULING 11 (*aliquid* "something" etc.): YES. § 8.14 (A6 locator misprints): render as printed; `[sic:]` only after the plate read.
- **Second witness for PL196:** Google `PcYUAAAAQAAJ` pages for cols 1379–1418 fetched ONCE in prep (signed-src recipe, E7 SETUP § 2) to
  `raw/scans/pl196/google/`, so no stint fetches page by page.
- Order: prep (Sonnet: patches, notes TSVs, Google pages, re-chunk, mark-sentences) → round 1 S1, S2, S4 (Opus) → round 2 S3, S5, S6.
- 2026-12-14: **PREP DONE** (Sonnet; `PREP.md`): 18/18 notes injected as `[fn: N | …]` (5 in A5 carry `…`, S2 re-reads); patches for all 7
  (titles, capitula order, 1130B); re-chunked (boundaries unchanged), stamped (332 ¶ / 1,577 sentences); coverage entries added.
  Google PL196 = limited preview: only PA1379/1381 → pp712–729 single-witness (brief updated). Scripts: `fn` keys may now be numeric
  (inject-plate-notes, verify-english). ⬜ BEFORE SHIP: `build-work-page.mjs` labels `[fn:]` "Floss, notae" and its regex wants letters —
  needs a per-work label (these are the Martène/d'Achery editors' notes). ⬜ A6 title patch wrote *Spicilegio* where the plate prints
  *Spteilegio*: decide (plate's own misprint → print as plate + crux). ⬜ A8 second 1160C→1160D (S6 confirms).
- 2026-12-14: round 1 launched (Opus): S1 (A1–A4), S2 (A5 + A6 0000–0001), S4 (A8 0000–0004). Brief `data/briefs/VICA-STINT-BRIEF.md`.
- 2026-12-14: **S1 DONE** (A1–A4, 5 chunks; `reports/S1.md`): verify OK ×4; 1 `[var:]` (10826 1338A *amabant*); 0 `[sic:]` (p711 shows archive ≠ TEI
  copy-text printing); pending TEI patches filed (incl. 10826 *coeli*→*crudeli*, 11513 *impedendatis*→*impendatis* E11). Note (1) misread by PREP
  fixed by hand in TSV + Latin chunk (*se reclusit*; stamped chunk, no re-chunk). Open: `[nt:]` without the printed number (E10 precedent) — keep.
  S1 TERMS (domnus "dom", animus "spirit", stubs) passed to S3. Round 2 S3 launched in S1's slot.
- 2026-12-14: **S2 DONE** (A5 + A6 I–II, 5 chunks; `reports/S2.md`): verify 11518 OK; 0 `[sic:]`/`[var:]` (single witness); 1 `[cj:]` 11525 @1400A
  (*necdum non* → *nos*, Pattern 18; blind readers to test). 15 plate misprints where the TEI is sound (crux only) → the TEI copy-text is a
  corrected printing of PL 196: ⬜ E11-style ruling for PL 196 (TEI = other printing; plate-only misprints are crux, not `[sic:]`) — coordinator
  proposes YES, as PL 122/63/64. Notes (33)/(35) illegible confirmed; (36) a word lost after *caput*; (38) "… Eugenio III" — TSV to update at
  integration. Plate spellings PREP normalised in notes ((34) *Guillemus*, (44) *Robertam*, *videntnr*): notes TSV to follow the PLATE. 
  ⬜ Head convention clash: S2 "FIRST LETTER." vs S1 numerals; harmoniser settles. ⬜ *S. et A. B.* expanded by S2, kept by S1: harmonise.
  S5/S6 held until S4's TERMS exist (they bind A8).
- 2026-12-14: **S4 DONE** (A8 0000–0004; `reports/S4.md`): verify OK on its chunks; both PL199 copies read (a = 1855 printing = our TEI's
  copy-text; b = 1860, corrected). Markers: `[cj:]` ×3 (1130B–C, 1133A, 1139B), `[sic:]` ×2 (1136A *tractatui*, 1138A *connivit*), `[var:]` ×2,
  `[d:]` ×1; 6 pending TEI patches. Coordinator checked on disk: Leo's Tome (TEI 7630) reads *inviolabilis naturae est unita passibili* (1139B cj
  supported); Clementine Jer 31:22 *creavit* (var supported). Rulings: labels "HERESY:" / "CATHOLIC:" as the plate (S4's choice) — YES;
  S4 TERMS bind S5/S6. Brief now names the on-disk Clementine (S1–S4 collated from memory: harmoniser re-checks their VULGATE lists on disk).
- 2026-12-14: round 2 S5 (A8 0005–0009) + S6 (A8 0010–0013) launched (with S3 running = 3).
- 2026-12-14: **S3 DONE** (A6 III–VII; `reports/S3.md`): verify 11525 OK (7 chunks); `[var:]` ×4 + `[sic: in]` ×1 on read columns, plate = TEI,
  whole words; 9 pending patches; locator misprints confirmed (crux, no `[sic:]` on digits); 3 more locator problems logged.

### Coordinator rulings after round 1 + S3 (2026-12-14)
- **R1 single-witness markers (PL196):** a `[var:]` or `[sic:]` STANDS where the column is plate-read, the plate AGREES with the TEI, and the
  marker is on a whole word or quoted clause (CLAUDE.md 8a class split). Never on a single letter, a digit, or a clipped word. So S1's and
  S3's markers stand; **S2's VULGATE list is to be re-scored by the harmoniser under this rule** (whole-word divergences on read columns, e.g.
  Matt 5:28 omissions, Job 38:11 *infringes*, become `[var:]`).
- **R2 PL196 is two printings (E11 by analogy, as PL122/63/64):** the archive copy and the TEI's copy-text differ by press. Where the plate is
  clean and construes, follow the plate and patch the TEI toward it; where the plate fails (no verb, nonsense), follow the TEI, crux only;
  plate-only misprints = crux, never `[sic:]`. Same logic already applied to PL199 (copy a = TEI copy-text, b corrected).
- **R3 headings:** to be harmonised to ONE form per work by the harmoniser, translating each Latin head 1:1 (EPISTOLA PRIMA → "FIRST LETTER.";
  EPISTOLA II. → "LETTER II."; plate punctuation kept).
- **R4 Vulgate re-check:** S1–S4 collated from memory; harmoniser re-checks every VULGATE list on disk (`sources/vulgate/clementine-flat.txt`).
- 2026-12-14: **S6 DONE** (A8 0010–0013; `reports/S6.md`): both copies read; 2nd 1160C = **1160D** on plate (anchor patch at integration, Latin +
  English together). Markers: `[sic:]` ×3 (1161D *libri*, 1164A *Humanitatis*, 1166C *Abae lardosanctus*), `[cj:]` 1170A *voluerint*→*noluerint*
  (Jerome TEI 7170 has *noluerint*). 7 TEI patches (both copies agree vs TEI). ⚑ For the A8 harmoniser: 1166C is a fused/split word — test the
  line-break hypothesis at the plate before letting a `[sic:]` stand (CLAUDE.md: break first); 1164C *Christus est non Filius* kept literal.
- 2026-12-14: **S5 DONE** (A8 0005–0009; `reports/S5.md`): verify 11577 OK (14 chunks); `[sic:]` ×6, `[var:]` ×4, `[cj:]` 1157D (*non* supplied,
  Cyril anath. 10); 2 TEI patches. ⚑ 1158C `[sic: *caret*]` rendered "is careful" (= a silent conjecture *curat* inside the English: violates 7a's
  "never translate a word as anything other than what it means") — A8 harmoniser to recast as literal + `[cj:]`, or literal + crux.
  ⚑ Several A8 `[sic:]` sit on REAL words (*erga*, *hominis*, *ipse*): a `[sic:]` accuses the TYPE; a real word that construes may be Bulaeus's
  or Walter's own reading → harmoniser tests each (8a: single-word `[sic:]` is the class that falls).
- 2026-12-14: all 29 chunks translated. A8 harmoniser launched beside the letters harmoniser.
- 2026-12-14: **LETTERS HARMONISED** (`HARMONISE-LETTERS.md`, GLOSSARY § LETTERS L1–L7): 76 replacements; verify OK ×6; negations unchanged.
  `[var:]` 5 → 17 (on-disk Clementine; R1 applied to all stints). Coordinator: R1 was meant as ONE rule for all stints — L7 stands, all 12
  additions kept. Names Guarin, Gilduin, Fontaine-Jean, Arrouaise: YES (English usage where identified). `[nt:]` without the printed number
  (E10 precedent): YES.
- 2026-12-14: **A8 HARMONISED** (`HARMONISE-A8.md`, GLOSSARY § A8): 20 sites; verify OK; negations unchanged. `[sic:]` 11 → 8; `[cj:]` 6; `[var:]` 6.
  1158C now literal "does without" + crux (conjecture *cavet*, not *curat*). 1166C break hypothesis FAILED (mid-line) → marker stands.

### Coordinator ruling R5 (2026-12-14) — `[sic:]` vs `[cj:]` on A8 (translation-style Patterns 12 and 18)
`[sic:]` wraps CARRIED type: a run that is not a Latin word or cannot be rendered (*penserunt*, *Abae lardosanctus*, *erga* with no object).
A printed form that IS a real Latin word and construes but misleads (*tractatui*, *desineret*?, *ipse*, *Humanitatis*, *libri*) takes Pattern 18:
rendered as printed + `[cj: *printed*; read *…*, "…"]`, additive. 1161D *libri*: the point leaves an abbreviation reading open → crux only.
The blind-read fixer applies R5 to each A8 `[sic:]`, deciding per site with the reason.
- 2026-12-14: **INTEGRATION DONE** (Sonnet; `INTEGRATION.md`): 46 TEI patches merged + hand-applied to stamped Latin; A6 title *Spteilegio*;
  notes TSV to plate; 1160D fixed both sides; plate reads merged (text insertion); verify ×7 OK; plate-gate ×7 exit 0; align 100% (11516 97.7%,
  S1's salutation merge). Coordinator: no new ⟦s⟧ ids at the 5 new stops (segmenter is heuristic; runbook 1a′). Blind reads launched (3 Opus).
- 2026-12-14: **Blind read A DONE** (`data/briefs/VICA-BLIND-READ-A.md`): neg 3 (F2, F3 new), err 2, migne 4 (logged), anchor 1 (F10: 10826 English
  `[1337B]` displaced ~25 words — confirmed by coordinator; Latin *cupiditatis vitio [1337B] vinctus*). F1 *simultatibus* → "feuds" in 11518 ONLY:
  coordinator checked 11535 — Richard sets *simultas* beside *simulatio* in the aes/silver figure (pretence is his sense there), so the
  11535 convention stands and NO sweep.
- 2026-12-14: **Blind read B DONE** (`VICA-BLIND-READ-B.md`): 11 new (neg 1: 11577 @1137B scope; err 6; migne 4: 11525 @1407D *vellet*/*vitam*,
  11577 @1137C *immortale*/*mortale* (Augustine) — fixer tests both as Pattern 18 `[cj:]` at the plate, @1140C, @1132B). Stray ⟦s1⟧ in the
  Bulaeus citation of 11577/0000: fixer checks against align output.
- 2026-12-14: **Blind read C DONE** (`VICA-BLIND-READ-C.md`, 11577/0004–0013): neg-scope 4, err 10, migne 15, register 4; serious: @1160C
  *quod nullus* (Peter's TEI 11777 *nullus potest*), @1155B, @1166C, @1161A; Migne @1148C *multa*/*nulla*, @1164B *si*/*nisi*.
### Fixer rulings (2026-12-14) — two Opus fixers (letters; A8), shape `translate/eriugena-versio-dionysii/BLIND-FIXES-C.md`
1. Verify each finding against the Latin; APPLY / APPLY-MOD / REJECT with the reason. "Logged, disputed" findings are decided on the Latin.
2. Negation scope: the English must say unambiguously what the Latin's polarity and scope say; never add or drop a negation.
3. Migne-class findings: read the plate (both PL199 copies; PL196 single witness) — Pattern 18 `[cj:]` where a REAL word misleads and the
   source on disk (Clementine; Fathers' TEI) supports the conjecture; otherwise crux only. R5 applies to every A8 `[sic:]`.
4. 10826 F10: move the English `[1337B]` to the place matching the Latin. 11518 F1 *simultatibus* → "feuds" (11518 only; no sweep).
5. Stamps: do not hand-edit ⟦s⟧; run `align-sentences --write` after the fixes. After: verify, plate-gate, negation counts before/after.
- 2026-12-14: **Letters blind fixes DONE** (`BLIND-FIXES-LETTERS.md`): APPLY 2, APPLY-MOD 4, REJECT 5; `[cj:]` in letters 1 → 3 (10826 @1336C
  double negative; 11525 @1405C dropped *nec*); F10 anchor moved; verify/plate-gate/align OK ×6. 3 new plate reads in
  `BLIND-FIXES-LETTERS-READS.json` (merge at build). GLOSSARY *simultas* rows amended (pretence vs feud by context).
- 2026-12-14: **A8 blind fixes DONE** (`BLIND-FIXES-A8.md`): 28 replacements; 6 scope fixes; 5 new `[cj:]` (sources on disk) + 1 `[var:]` (Heb 7:3);
  R5: `[sic:]` 8 → 5 (*ipse*, *Humanitatis* → cj; *libri* crux). Coordinator: **1148C *multa* promoted to `[cj:]`** (internal control, as
  1130B–C/1133A; crux in cruces-S5); *tractatui*/*desineret* kept `[sic:]` (no grammatical slot = carried type). A8 markers: sic 5, cj 14, var 7, d 2.
  Plate reads of both fixers merged (text insertion, +518 lines, 0 deletions). verify + plate-gate OK ×7. Polarity recorded ×7
  (sites: 10826 1, 11516 1, 11525 2, 11577 12; others 0).
- NEXT: build (About DRAFT texts, author bios, RECENT, build-site, index, preflight) → Wilson's OKs (deploy, push, englishState ours).
