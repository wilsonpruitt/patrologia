# E7 round-1 harmonisation (Opus harmoniser, 2026-12-09)

**Scope.** This pass makes the English of stints A (0000–0004), B (0005–0009) and C (0010–0014) one hand, Latin word by Latin word.
- The rulings are in **`GLOSSARY.md` § R1**, which binds round 2 (D–F).
- The coordinator's pre-rulings were applied as given.
- The rest is ruled from the three TERMS tables, the E3 GLOSSARY and E22. Counts were made by script over `src/latin/9179/0000–0014` plus the Latin of Floss's translated notes in `data/briefs/9179-PLATE-NOTES-{A,B,C}.tsv`.
- The English was changed by targeted string replacement only: **74 net replacements** in 13 chunks, each asserted to match exactly the expected number of times. The first pass made 88. After the coordinator's rulings (§ 4), the 15 *animus* sites were reverted and 1 site (*praeveniens*) was added.
- Nothing else was touched: no Latin, `data/*`, scripts or reports. Column anchors, `#` heads and the marker inventory are identical before and after in every chunk. In 0003 the Cap. I head line differs only inside Floss's `[nt:]`, "worketh by dilection".
- The other cruces files got only an appended «Harmonisation R1» section.

Backup of the pre-harmonisation English, the replacement script (`apply.py`) and the site log (`log.json`): `/private/tmp/claude-501/s/958591025633/scratchpad/e7-harm1/`.

## 1. The rulings in brief (full table, reasons and sites in GLOSSARY § R1)

| Latin | English | change made |
|---|---|---|
| *liberum arbitrium* · *libera voluntas* · *libertas arbitrii* · *libertas voluntatis* | free choice · free will · freedom of choice · freedom of the will | 3 phrase fixes (0378C, 0380A, 0388C); the three pre-ruled phrases were already conformed |
| *poena* · *supplicium* · *tormentum* · *cruciare/cruciatus* | punishment · torment · torture · torture | Monitum *tormentum*, *cruciandos*; 0381B *cruciatu* |
| *conditor* · *Creator* · *creatrix* | founder · Creator · creatrix | ***Creator* occurs (26× in 9179), so *conditor* stays "founder"** (E22). A's ⚑ was a mislabel (0362C is *Creatoris*). 0372D "creatress" → "creatrix" |
| *auctoritas* | authority; **authorship** at 0378A only | none (C's exception kept and justified) |
| *donum* · *munus* | gift · **boon** | 8 |
| *caritas* · *dilectio* · *amor* | charity · **dilection** · love | 4 |
| *diligere* · *amare* | **cherish** · love | 19 sites (a collision not on the coordinator's list: all three stints had "love" for both verbs, and 0368B–C sets them side by side; E8 § R3 precedent) |
| *animus* · *mens* · *ingenium* | **mind · mind** (logged E22 exception, E3 row 55) · **wit** | 1 *ingenium* (0357A). The *animus* sites were changed to "spirit" and then reverted (§ 4) |
| *conficitur* · *concluditur* | **is made out** · is concluded | 9 (B and C had "established" at four sites, which is E3's word for *substituere*) |
| *duplus* · *duplex* | double · **twofold** | 1 |
| *incommutabilis* · *immutabilis* · *mutabilis* · *commutabilitas* | **incommutable** · immutable · mutable · **commutability** | 7 (B) |
| *beatitudo* · *beatus* | **beatitude** · blessed | 9 (B) |
| *rationalis* · *rationabilis* | rational · **reasonable** | 2 (A). E22 over E3 row 109, because E7 has both words |
| *damnare* · *condemnare* | **damn** · condemn | 5 |
| *malefactum* · *recte factum* | **evil deed** · right deed | 3 |
| *species* · *forma* | species · form | 2 (C; E3 row 66 binds) |

**Floss's *Joan. IV, 16*** (0367B): the `[nt:]` keeps "John 4:16" as printed. The correct reference, 1 John 4:16, is in `cruces-B.md` § Harmonisation R1.

**B's `[cj:]` at 0371A** (*ab* → *ad*) is **kept**:
- Pattern 18 applies, because *ab* is a real word and the faithful English asserts the opposite of the author's claim.
- The control is internal: *aut ad male vivendum*, and *ab* cannot govern the accusative *vivendum*.
- E12 is for non-words.
- Rule 18a closes the 2026-08-18 census only, and this is a new site.

## 2. Counts per chunk (script, before → after)

Negations counted: not, no, nor, neither, never, nothing, none, nobody, no one, nowhere, cannot, n't. They are counted over the whole body, `[nt:]` and `[cj:]` included.

| chunk | stint | replacements (net) | negations | anchors + heads | markers |
|---|---|---|---|---|---|
| 0000 | A | 0 | 0 → 0 | same | same |
| 0001 | A | 5 | 49 → 49 | same | same |
| 0002 | A | 0 | 24 → 24 | same | same |
| 0003 | A | 7 | 40 → 40 | same (head line: `[nt:]` text only) | same |
| 0004 | A | 3 | 35 → 35 | same | same |
| 0005 | B | 2 | 41 → 41 | same | same |
| 0006 | B | 8 | 42 → 42 | same | same |
| 0007 | B | 16 | 32 → 32 | same | same |
| 0008 | B | 11 | 51 → 51 | same | same |
| 0009 | B | 5 | 80 → 80 | same | same |
| 0010 | C | 1 | 73 → 73 | same | same |
| 0011 | C | 4 | 40 → 40 | same | same |
| 0012 | C | 4 | 58 → 58 | same | same |
| 0013 | C | 1 | 33 → 33 | same | same |
| 0014 | C | 7 | 30 → 30 | same | same |

**No negation was added or dropped in any chunk.** No replacement string contains a negation word.

`node scripts/verify-english.mjs 9179` gives the same result as before:
- **Expected pre-merge messages:** only the "note markers: Latin 0, English k" errors for 0002–0014: A 7/6/9, B 4/5/1/2/6, C 3/3/4/2/2. These match the stints' reports.
- **Missing chunks:** the "MISSING English chunk" lines for the untranslated 0015–0030.
- **Older notes, unchanged:** the warning "0003 ratio 1.68" (the `[nt:]` twins, as A reported) and the em-dash note.
- **Nothing new.**

## 3. For the coordinator

1. **⚑ *animus* "spirit" collides with *spiritus*.** The pre-ruling asks for two English words for *animus*/*mens*.
   - *mens* (21 in 9179) keeps "mind".
   - *animus* takes "spirit", the only English that reads naturally at its sites. But *spiritus* is also "spirit": Monitum ×3, and 0388B *conditum nostrum spiritum*, one sentence after *motus animi nostri*.
   - Every other candidate collides too: "soul" is *anima*, "heart" *cor*, "intellect" *intellectus*, "intelligence" *intelligentia*.
   - This also departs from E3 row 55 ("mind · mind"), and the same question is still open in E6 (PILOT q5).
   - Options:
     - (a) keep "spirit" and accept the *spiritus* overlap, as applied;
     - (b) revert to E3's "mind · mind" as a logged exception;
     - (c) rule *spiritus* a separate word.
2. ***diligere* "cherish"** was ruled here although the pre-rulings named only the nouns. Confirm or overturn. Scripture is affected at 0387A ("those who cherish him").
3. ***munusculum*** (0357B, "little gifts") was left. It is a separate diminutive, but it sits beside *munus* "boon".
4. ***gratia praeveniens* "preventing"** (A only) was kept. Rule "prevenient" if preferred.
5. **Owed to round 2:**
   - *felicitas* (later chapters, *ad aeternam felicitatem*) needs a word apart from *beatitudo* "beatitude": "felicity" proposed.
   - *notitia* outside the idiom *ad notitiam* would collide with *notio* "notion".
   - *damnabilis* (*massa damnabilis*, Cap. XIV) "damnable" follows *damnare* "damn".

## 4. Coordinator rulings on § 3, applied (2026-12-09)

1. ***animus* → "mind" at all 15 sites, reverting the "spirit" of § 1.** This is E3 row 55's "mind · mind", now written into § R1 as a logged E22 exception. No English for either word is free of collision, and "spirit" set against *spiritus* would mislead in a theological text. No English-only note marks the sites.
   - Monitum (0001)
   - 0357A
   - Floss 0357B a
   - 0359A
   - 0362A
   - 0365A
   - 0369C
   - 0381B
   - 0382A
   - 0382C
   - 0383A ×3
   - 0383C
   - 0388A
2. ***diligere* "cherish"**: confirmed, Scripture at 0387A included. No change.
3. ***munusculum* "little gift(s)"**: confirmed. No change.
4. ***gratia praeveniens* "prevenient"**: one site, Floss n217 e (0362C, `[nt:]`), "the preventing grace of God" → "the prevenient grace of God". ⚑ The Monitum's verb *qua praevenimur* ("by which we are prevented") is not the ruled phrase and was left. Rule it if "prevented" should go too.
5. **Round 2, written into § R1:**
   - *felicitas* "felicity".
   - *notitia* "cognizance". The *ad notitiam* idioms are rendered naturally and listed in the stint's cruces. A–C has only the two idiom sites, 0362C and 0382C, and both are already "to the knowledge of".
   - *damnabilis* "damnable".

**Checks after § 4, by script against the pre-harmonisation backup:**
- Negations: unchanged in every chunk. In the touched chunks: 0001 49, 0003 40, 0004 35, 0005 41, 0007 32, 0011 40, 0012 58, 0014 30.
- Column anchors, heads and marker inventory: identical in all 15 chunks.
- `verify-english 9179`: unchanged. It gives only the expected "note markers: Latin 0, English k" for 0002–0014 (A 7/6/9, B 4/5/1/2/6, C 3/3/4/2/2), the MISSING lines for 0015 onward, the existing 0003 ratio warning and the em-dash note.
