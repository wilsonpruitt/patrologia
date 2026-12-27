# Price and plan: translating the *Pandect* (2026-12-27, for Wilson's decision; NOT approved)
78.3K Greek words: Prologue, 130 homilies, *Exomologesis*; 45 chunks (`CHUNKS.tsv`), no homily cut.
Basis: P1 Hesychius (9.2K words), the same method, all measured: 51K tokens per 1,000 Greek words for plate read + translation; 22K for the blind read.
| step | model | M tokens |
|---|---|---|
| Pilot ap-001 to 003 (4.8K words) with card and glossary | Opus | 0.35 |
| Plate read + translation of the other 42 chunks, 14 stints of 3 | Opus | 3.75 |
| Blind read of all, second pass on negatives | Opus | 1.7 |
| Fixes | Opus | 0.3 |
| Scripture locators keyed through the Latin marks; notes; build | Sonnet | 0.6 |
| Coordinator, introduction | Opus | 0.4 |
| **Total** | | **7.1; expect 6.5-8; STOP 9** |
The pilot re-prices the rest before stint 2. Pulls down: cleaner Greek than P1 (1.7% wrong inside the lines against 4.5%), much repeated Scripture. Pulls up: damaged line ends on right-hand pages, about 1,670 locators, the heresy catalogue in 130.
## Rules proposed for the card (small ones settled unless Wilson objects)
1. Every page opened by the translating stint, foot included; line ends of right-hand pages read in BOTH copies (`ALT-PAGES.tsv`; pdf 908-909 have no second copy).
2. All locators, all variants, all remarks carried (exhaustive rule), numbered and anchored in the text as they are written. Psalm numbers as Migne prints them (Vulgate = LXX).
3. Homily 123 numbered 123 (Migne prints 122 twice in the Greek). Homily 108: no doxology in the Greek; stays so, with a note giving the Latin's.
4. Page numbers of Ducaeus's edition (bold in the Latin): left out of the text.
5. Heretic names in 130: usual English forms, list in the glossary before ap-044.
6. Badge "New". The Prologue belongs to this work, not to the live letter.

## Corrected after the pilot (2026-12-27)
Pilot S1: .30M for 5,074 Greek words (59K per 1,000, with card, glossary and style set-up in it). Left: 42 chunks, about 73.2K words.
| step | M tokens |
|---|---|
| 14 stints of 3 chunks at about .25 (scaffolds cleaned, crops made ready by script) | 3.5 |
| blind read of all | 1.7 |
| fixes | .3 |
| build, notes, indexes (locators are already in the translators' notes) | .4 |
| coordinator, introduction | .4 |
| **Still to spend** | **6.3 (5.8-7); STOP 8** |
Preparation .56 and pilot .30 are on top.
Changes for the stints: ghost lines, Latin headings and foot lines stripped from the scaffolds; Latin in a file apart; crops made beforehand; OCR rows only for differences of sense or word; second copy only where our own line end cannot be read; stints read CARD, GLOSSARY, ap-003.en.md. Scripture places checked by machine against the Septuagint and New Testament on disk (Textus) before the blind read.
