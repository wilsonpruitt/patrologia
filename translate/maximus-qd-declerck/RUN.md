# RUN — Maximus, *Quaestiones et dubia*: the questions Migne lacks, from Declerck (CCSG 10, 1982)

Opened 2026-12-05 (Opus coordinator). For the print edition (`../MAXIMUS-PRINT-PLAN.md`, volume II).
**Wilson 2026-12-05: "Let's do English only print and we can point to migne.app. Opus go for the translation. I think
printing out declerck's transcription would be a bridge too far but translating from it is open and fair use."**
Stated burn: ≈4–6M (≈12–16K Greek words new, at the measured Maximus rate).

## Rules of this run (from the ruling)
- Source: `raw/maximus-qd-declerck/declerck-ccsg10.pdf` (gitignored; Google scan, 575×911 px, NO text layer).
  Greek text = Declerck pp. 3–171 = pdf 257–425. Concordances pdf 428 ff.
- **Declerck's Greek is NEVER transcribed into a file, quoted at length, or published.** Translators read the page
  images and write English only. Short Greek words may be cited in cruces/notes to justify a rendering (as any
  translator's note does); no running Greek text anywhere.
- **His apparatus, notes, introduction: out of scope.** We translate his text. Our notes = our own scripture references
  and translator's notes, numbered and anchored.
- Tags: each English unit = his question number; each paragraph tagged with his page.line (e.g. `[D46.10]`), the role a
  PG column plays elsewhere.
- Glossary + card inherited from `../maximus-quaestiones-dubia/{GLOSSARY,CARD}.md` and its SWEEP rulings.
- ✅ Wilson 2026-12-05: Migne's 79 are NOT revised ("the mission of migne.app is to print migne"). This run translates
  ONLY the units Migne lacks; in print they follow Migne's 79 as their own section, under Declerck's numbers.

## Step 0 — map (Sonnet): DECLERCK-MAP.tsv, his 239 units → PG column or "not in Migne"
- ✅ Map DONE (Sonnet, bb30619a): 239 units in 4 series (main 1–195; selections I 1–83, II 1–27, III 1–26, mostly stubs);
  79 in Migne (all found, one-to-one); **160 not in Migne, 2,692 lines ≈ 20,400 Greek words** (7.6 words/line, measured on
  Migne's 79 = 1,090 lines = 8,269 words). Burn re-stated ≈6.5–8M; **Wilson 2026-12-05: "Opus go"** on it.
  Odd: lacunae `***` Qu. 1, 167, 168, 188 (breaks off l. 14), 195 (breaks off l. 4); Qu. 32 titled to Cyril of Alexandria;
  I,69–71 bracketed whole, = Comb. 68–70 (Isidore of Pelusium per Declerck; IN Migne, not ours here).

## Step 1 — translation (Opus; card `CARD.md`; chunks `CHUNKS.tsv`, 13 × ≈1,600 Greek words)
Briefs: A = dq-001–003, B = dq-004–006, C = dq-007–009 (3 at once); then D = dq-010–011, E = dq-012–013.
- ✅ A dq-001–003 (50d9d846), ✅ C dq-007–009 (7cdc18e0), ✅ B dq-004–006 (this commit's successor). Sweep items so far:
  πρόληψις prepossession (A) vs preconception (B); σχῆμα form/shapes; σύστασις constitution/sustaining; ἀναγωγή
  "bringing-up" once (C, Qu. 122); map: Qu. 92 ends l. 31, not 30. Unchecked identifications: Gregory Or. 16 for Qu. 101 (C);
  Job "like rust" behind Qu. 48 (B, not found).
