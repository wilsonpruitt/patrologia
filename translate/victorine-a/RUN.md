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
  (VTT 8) has 4 sermons only. ⬜ A9 = Wilson's call (≈12–17M at queue rates); if added, byline as Migne, About says the identity is unproved.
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
