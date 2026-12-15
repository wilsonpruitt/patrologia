# PILOT — A7 Adam of St Victor: findings, and what the run owes (Fable, 2026-12-15)

Wilson: "In fable for a7 pilot." Output: rules LS1–LS12 in `translation-style.md`, `ANCHOR.en.md`, `GLOSSARY.md`,
this file. Nothing was chunked, patched or built. The pilot read 8 of the work's 56 plate pages.

## 1. The work is three tiers, and our TEI holds two

Migne reprints Clichtove's *Elucidatorium ecclesiasticum* (Basel 1517). Each of the 36 proses has:
1. **Clichtove's introduction** (prose: the rhyme scheme, the author, the subject). In the TEI for 18 of the 36;
   whether the other 18 lack one on the plate or only in the TEI is not yet known (IV and XII have one on the plate
   AND in the TEI; the census below counted TEI paragraphs without `<l>`, and the TEI folds some introductions into
   the first verse paragraph). Setup counts them at the plate.
2. **The prose itself** (verse): 2,373 lines in the TEI.
3. **Clichtove's commentary at the foot**, keyed *VERS. N. — lemma.* **Not in the TEI at all.** It fills between
   two fifths and three fifths of every page read (pp. 732–734, 738–739, 750–752). The introductions point to it
   (*ut adnotationes ostendent*). Estimate from the eight pages: **≈ 25–35K words**, against 11.2K in the TEI. Setup
   measures it.

Under the project's exhaustiveness rule a layer found is recovered whole before the work ships, so the run is planned
WITH the commentary: a plate transcription of 56 pages (two witnesses, LS10), then translation under LS7–LS9.

## 2. Estimate for the run (Opus stints, the Victorine A pipeline)

| Part | Words | Tokens |
|---|---|---|
| Setup: second witness, page census, stanza and indent patches, verse-mode listing, builder (two indent levels, marginal numerals, VERS. links) | | ≈ 0.5M |
| Verse and introductions, every page read at the plate | 11.2K | ≈ 1.5–2M |
| Commentary: transcription from the plate (56 pages, two copies) | 25–35K | ≈ 1–1.5M |
| Commentary: translation | 25–35K | ≈ 3–4.5M |
| Harmonise, three blind reads, fixers, build | | ≈ 1M |
| **Total** | **≈ 36–46K** | **≈ 7–9.5M** |

## 3. What setup must do before the first stint (LS10, LS11)

1. Find a second copy of PL 196 cols 1423–1534 (`data/volumes.json`; our Google copy is a limited preview). Our scan
   clips the right column of rectos at the gutter, and it carries five misprints the TEI does not.
2. Fetch a plate for PL 185 col. 569 (the *Epitaphium*, 11328); no PL 185 scan is on disk.
3. Census every page: stanza starts (indent), second-level indents, marginal numerals, introductions, commentary notes
   (the *VERS.* keys form a rising sequence per prose: a gap is a detector).
4. Patches: the banner; stanza division; indents; XII 4 *Haleluia*; IV 9 comma; whatever the collation finds.
5. `data/pl-verse.json` entries for 11514 and 11328 BEFORE chunking.
6. Builder: second indent level; marginal numerals shown; a home for the commentary tier (a per-prose block under the
   verse, each note linked to its line). Spec it against `data/briefs/PL-VERSE-MODE-BRIEF.md`.
7. Settle the OPEN glossary rows.
8. Decide how the commentary enters the Latin: as recovered text of the work (it is Clichtove's edition, the base of
   Migne's text), not as `[fn:]` notes. It needs its own column anchors, which the plate supplies (the band letters
   run beside the foot tier too).

## 4. Points for Wilson

- **Rhyme.** The English is unrhymed and line for line (LS2). Wrangham (1881) rhymes; ours is the literal one.
- **The plate's punctuation is not followed in the English** (LS5). It is chant pointing and breaks sentences in two.
  The Latin column keeps it exactly.
- **"Verse" means stanza in Clichtove's prose and line in his note keys** (LS8). Kept as one word, explained once in
  the About text.
- **Badge**: "New English translation" (rule 8; Wrangham exists).
