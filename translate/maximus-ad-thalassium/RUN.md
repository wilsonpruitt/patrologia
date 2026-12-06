# RUN — Maximus the Confessor, *Quaestiones ad Thalassium* (+ scholia), PG 90.244–785, queue R3

Opened 2026-12-06 (Opus coordinator) under **Wilson's go: "Let's keep going with Maximus. Opus go"**. Deploy / push / englishState each still wait for his OK.
English exists (Constas 2018, FOTC, complete) → weak badge only.
**Burn stated: ≈ 99K Greek words (queue) to ≈ 126K with the scholia (print plan) × ≈ 340K tokens / 1,000 words ≈ 34–43M tokens. Multi-session; agents THREE AT A TIME (CLAUDE.md rule 5).**

## Setup 2026-12-06 (coordinator)
- **Column map, plate-read corners:** pdf p124 = 241/242 (Monitum, Latin), p125 = 243/244 (end of the Monitum; the work opens on this page), p126 = 245/246 (Greek left), p127 = 247/248 (Greek right) → **col = 2×page − 7**, the same offset as p394 = 781/782 (`pg090.json`). Range **pdf pp. 125–396** (p396 = the end of the scholia, then the *Quaestiones et dubia*). 272 pages. ⚠ Duplicate-leaf scan still owed (as the Liber asceticus's re-scanned leaves).
- **Kraken** `htr/pg-ocr.sh raw/pg-pdf/090.pdf 125 396 raw/kraken/maximus-ad-thalassium` LAUNCHED (background; log `raw/kraken/maximus-ad-thalassium.run.log`).
- Witness: myriobiblos `prosthalassion1–4.html` (gaps at cols 481–488, 516–524, 565–572 per MAXIMUS-QUEUE.md).
- ⬜ Next, once Kraken finishes: Sonnet setup agent (as R1's: column map entry + duplicate leaves, kt-rules, kt-witness, kt-lost, kt-scaffold, chunks, CARD, GLOSSARY, briefs), then Opus translators three at a time.
