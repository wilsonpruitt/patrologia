# BLIND FIXES — A7, fixer F1: 11514 chunks 0000–0008 (proses I–XVIII) + 11328, 2026-12-15

Brief `BLIND-FIXES-BRIEF.md`. Reports `data/briefs/VICA7-BLIND-READ-{A,B,C}.md` (every finding falling in 0000–0008 or 11328).
Binding: `RUN.md` (N1, R2, S1-1, H1-*), `TERMS-RULING.md`, `translation-style.md` LS1–LS12, Patterns 7, 7a, 17. Each finding was
decided from the Latin twin and Clichtove's notes; the cruces were then checked for a prior entry. Latin, plate-notes, TEI patches,
plate-reads untouched; no ⟦p⟧/⟦s⟧ stamp, column marker or `[nt:]` position moved. F2's chunks 0009–0017 and cruces-S3/S4 untouched.
Backups and scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-F1/`.

## Verdicts

Readers: A = reader A (its ids), B = reader B (#n), C = reader C (its ids). One row per distinct finding; duplicates merged.

### FIXED (English changed; ⟦p⟧ = chunk paragraph)

| finding | where | before → after | reason |
|---|---|---|---|
| A-A7, B#21 (neg) | 0002 ⟦p26⟧ V:25 note | "forbade Abraham that he should not sacrifice his son" → "forbade Abraham to sacrifice his son" | the brief's ruling: pleonastic *ne* after a verb of forbidding takes no English "not" (7a protects the sense; the doubled negative read as an order to sacrifice). cruces-S1 V:25 line updated |
| A-A1 (err) | 0002 ⟦p89⟧ VI:1 note | "nay rather which follows the Sabbath in the seventh place" → "nay rather, which the Sabbath follows in the seventh place" | *quam* acc. relative, *Sabbatum* subject; Sunday is first (next sentence), the Sabbath seventh after it |
| A-A2 (err) | 0003 ⟦p178–179⟧ IX 39–40 | "And of perfect liberty / May it make us worthy by the gift." → "And of the gift of perfect liberty / May it make us worthy." | *dignus* + abl. of the thing deserved; "the gift" up one row inside the stanza (LS1). No Clichtove note; the rival (*dignos* + gen.) is late and less natural |
| A-A5, C-A8 (err) | 0001 ⟦p10⟧ III 10 | "Eve mourning: the fruit of life" → "Eve grief: the fruit of life" | *luctum* noun, object of the gapped *edidit*; no point added inside the line (LS5) |
| A-A6 (register/LS4) | 0005 ⟦p37⟧ XII 35 | "at once she alone" → "at once she being one" | *una* is "one" two rows up (*singularis, una*); "alone" adds exclusivity. "she, one," would add a point inside a line (LS5), so "being" carries the apposition. cruces-S2 XII line updated |
| A-B6 (register) | 0001 ⟦p26⟧ III:25 note | "the rod of Aaron for the house of Levi" → "in the house of Levi" | *in domo Levi* as printed (Douay wording had crept in) |
| A-B10 (register) | 0003 ⟦p4⟧ VII 3 | "Resurrection to death." → "Resurrection succeeds death." | "to death" read as resurrection unto death; the gapped *succedit* repeated, as *fert* at III 28–30. Reader's "To death, resurrection." needs a point inside the line (LS5) |
| C-A4 (err, referent) | 0008 ⟦p39–40⟧ XVII 37–38 | "Because his own were nourished by / The providence of Christ." → "Because the providence of Christ / Nourished his own." | the passive bound "his own" to the persecutor of the rows before; *suos* is Christ's. Rows exchanged inside the stanza (LS1). cruces-S2 XVII line updated |
| B#31 (err, agency) | 0008 ⟦p128⟧ XVIII 38 | "The wise of the world overcomes / The wisdom of God." → "The wise of the world are overcome by / The wisdom of God." | the active let "the wise" read as subject (7a mech. 5); the passive keeps every word on its row |
| B#33 (LS12) | 0008 ⟦p113⟧ XVIII 22 | "Changes poison into balm" → "Changes poison into spice" | 0012 XXV 16 / XXV:15 has "spice", where Clichtove defines *pigmentum* (*confectio ex diversis speciebus aromaticis*); one term. (*pigmentarius* "perfumer's" in XIII stays: the adjective, Douay's word) |
| C §D (silent repair, no crux) | 0007 XVI:19 note | English unchanged ("far more openly"); **crux added** | *longe patentibus* in the plate row **and s262** (p830 read): Migne's type in both printings, a form with no slot; R5 would fire `[cj:]`, N1 forbids it; cruces-S2 BLIND FIXES now records it |

### REJECTED

| finding | where | reason |
|---|---|---|
| A-A4 (LS7) | 0001 ⟦p55⟧ III 54 *fomentum* "nourishment" | the triad *Lux … unguentum … fomentum* answers the nut's *unctionem, Lumen et aedulium* (III 46–47); *fomentum* is the food of the triad and bears "nourishment" (*fovere*). Clichtove's III:45 *nutrimentum* confirms the construal, it does not supply a word the verse lacks. "comfort" would break the triad. Recorded in cruces-S1 BLIND FIXES |
| A-B9 (LS5) | 0001 ⟦p29⟧ III 28 full stop | an H1 line-end stop with its crux (cruces-S1 III 28); the English repeats the gapped verb ("The creature bears the Creator"), so the clause before it is complete |
| A-B11 | 0004 X 16 "those of the world" | "those" is the pronoun English needs for the substantival *mundi* (LS6 allows it); the reader's "[people]" is a bracket gloss LS6 forbids. Logged cruces-S2 X 16 |
| A-B13 (structure) | 0005 ⟦p16⟧ second ⟦s1⟧ in the English line | stamps are not the fixer's to alter (brief). It is the one paragraph `align-sentences` leaves at paragraph level (2,422/2,423, as at integration). **For RULING** (below) |
| B#22 (err) | 0001 ⟦p100–103⟧ IV 33–36 cherub | ruled in LS7 itself: Clichtove makes Christ the subject and *Cherubim* a genitive; the English takes the construal that needs no supplied word (the cherub as subject). ANCHOR text |
| B#32 (consistency) | 0000 II:1 Horace, 0008 XVII:58 Claudian translated; 0005 XIII:19, 0006 XV:7, XV:16 Virgil kept in Latin | a principled split, not drift: a line is translated where the English word carries his point (*votive*, "their service done" = *emeritus*, the glossary word), and kept in Latin where his point is Latin form or construction (*fretus* + abl., *papillam*, *provecti*), as cruces-S2 XIII:19/XV:7 say. Hymns are text, translated. No English gloss follows any Latin verse line in 0000–0008, so the brief's gloss rule removes nothing here |
| C-B10 (migne) | 0006 XV:27 vs XV:58 stanza counts | no inconsistency: on s262's verse openings (p829) the oil is the 17th verse, *Nos, qui sumus* opens the 19th, *Ipsam nobis unctionem* the 21st, *Quae sanavit* the 22nd: every count he gives. Explanation added to cruces-S2 BLIND FIXES |

### LOGGED (in the cruces already; no change)

| finding | where | crux |
|---|---|---|
| B#11, C §D, A neg table (neg) | 0000 II:34 eye-skip "no relics" | cruces-S1 NOTES II:34 (S1-1). **s262 read at the plate** (p808): prints *quod nullæ sacri illius corporis reliquiæ aut vestigia, in loco sepulturæ …*. The English's negation is s262's: stands. Read added to cruces-S1 BLIND FIXES |
| B#10, C §D, A §3 (neg) | 0006 XV:58 eye-skip "not of such great significance" | cruces-S2 XV:58 (S1-1). **s262 read at the plate** (p829, the word at 600 dpi): prints *… posset referri, non ta-\|men tantæ significantiæ*. Stands. Read added to cruces-S2 BLIND FIXES |
| C §D, A §C | 0002 VI:33 eye-skip (no negation) + *conformavit* | cruces-S1 VI:33 |
| B#26 | 0003 IX 5–6 passive | cruces-S1 IX 5–6 (every word on its row; the reader's active moves *Lux* two rows) |
| B#27 | 0002 ⟦p121–122⟧ VI rows swapped, lemma on the other row | cruces-S1 VI p121/p122; LS1 permits the swap, LS9 gives the lemma its own words, and the `[nt:]` stays at the Latin lemma line (positions sacred) |
| A-B12 | 0004 X:40 " " round the antiphon | ruling H1-6 (Pattern 6: " " for our own marking of an unmarked quotation) |
| C-B2 (migne) | 0004 XI 3 *Patri reverentia* | cruces-S2 XI 3 |
| C-B4 (migne) | 0003 VII:27 *(Isa. VI)*, VIII:59 *(Luc. II)* | cruces-S1 VULGATE |
| C-B5 (migne) | 0005 XIII:40 *(Exod. I)*, *(II Reg. II)* | cruces-S2 XIII:40 |
| C-B6 (migne) | 0008 XVIII:37 *(Rom. II)* | cruces-S2 XVIII:37 |
| C-B7 (migne) | 0008 XVII:57 key | cruces-S2 XVII:57 (S2-2) |
| C-B8 (migne) | 0008 XVII:17 *electionis* | cruces-S2 XVII:17 |
| A §C, B#37, C §C | 11328 ⟦p9⟧ *enerabili* "venerable" | 11328 cruces-S1 NOTES (one witness, W5: no marker) |
| B#19, A §C, C §D | 0004 XI:20-21 *Ergo* → "I" | cruces-S2 XI:20-21 (plate-only, s262 *Ego*) |
| B#20, A §C, C §D | 0004 XI:16 *pœnitentia* → "power" | cruces-S2 XI:16 (both printings; N1) |
| A §C, B table, C §D | silent repairs in notes: III:28 *arca*, III:45 *carum*, VII:16 *contendens*, VII:24 *sunt*, VII:27 *apte*, VII:30 *peuetral*, XI:38-39 *affectus*, XII:57 *induitu*, XVI:48 *aecrevit*, XVI:65 *tumultum*/*sanitis*, XVIII:31 *ducitur* | each in cruces-S1 or -S2 (plate-only, s262 corrects; R2 crux only). Checked one by one; all present |

### Not in range
A-B14 (English glosses after Virgil/Ovid/Horace/Martial lines): every instance listed is in 0009–0017 (F2). In 0000–0008 there is
no such gloss (searched every `[nt:]` for Virgil, Horace, Ovid, Claudian, Martial, Lucan).

## Counts

**FIXED 11** (10 English changes + 1 crux-only), **REJECTED 7**, **LOGGED 16 rows** (26 items counting each silent repair).
Negation class: V:25 FIXED (the ruled pleonastic *ne*); II:34 and XV:58 LOGGED after the s262 reads confirmed both printed
negatives. No negation added or dropped by any other edit.

## Negation counts of every chunk changed (English; regex not/no/nor/neither/never/nothing/none/unless/cannot/lest/nobody/nowhere/naught/without/n't)

| chunk | before → after (text) | incl. markers | note |
|---|---|---|---|
| 0001 | 29 → 29 | 29 → 29 | |
| 0002 | 14 → 13 | 14 → 13 | −1 = V:25 "not" for the pleonastic *ne*, by the brief's ruling; Latin unchanged |
| 0003 | 55 → 55 | 55 → 55 | |
| 0005 | 37 → 37 | 37 → 37 | |
| 0008 | 22 → 22 | 22 → 22 | |
| 0000, 0004, 0006, 0007, 11328 | unchanged (no edit) | | |

Word-diff of every chunk against its backup shows only the edits above.

## Plate reads (s262, the corrected printing; class only, never a plate letter)
Recorded in `BLIND-FIXES-F1-READS.json` (shape of `data/plate-reads.json`; that file not edited). s262 map cur + 73 held at all
three pages, corners read first.
- p808 (1429/1430): II:34, *nullæ … reliquiæ* present.
- p829 (1471/1472): XV:58, *non tamen* present (600 dpi on the word); XV verse openings (reconciles XV:27/XV:58 counts).
- p830 (1473/1474): XVI:19 *patentibus* in s262 too.

## Cruces added or updated
- cruces-S1: V:25 line (ruled rendering); VII 2–4 line; new `## BLIND FIXES` (III 10, III:25, III 54 kept, V:25, VI:1, IX 39–40,
  II:34 s262 read).
- cruces-S2: XII 29–64 line (*una*); XVII 37–38 line; XVIII 21–24 line (*pigmentum*); new `## BLIND FIXES` (XV:27/XV:58 counts,
  XV:58 s262 read, XVI:19 *patentibus* new crux, XVIII 38–39).

## Gates
- `node scripts/verify-english.mjs 11514` → verify OK, 18 chunks. `node scripts/verify-english.mjs 11328` → verify OK, 1 chunk.
- `node scripts/align-sentences.mjs 11514` (dry run): 2,422/2,423 sentence-level, as at integration; not re-stamped (no stamp moved).

## For a RULING
1. **0005 ⟦p16⟧ XII 14: the English line carries two ⟦s1⟧** ("What dowry, how great? ⟦s1⟧ A threefold power"); the Latin has one.
   It is the single paragraph `align-sentences` leaves at paragraph level. The brief forbids altering stamps: the coordinator may
   remove the second ⟦s1⟧ (or let `align-sentences --write` restamp).
2. **F2 coordination, *pigmentum***: 0008 now reads "spice" to match 0012 XXV 16/XXV:15. If F2 harmonises the other way, the two
   chunks part again.
3. **XII 35 "she being one"** keeps LS4 and LS5 but is stiff; the alternative is a point inside the row ("she, one,"), which LS5
   forbids. Flagged only.
