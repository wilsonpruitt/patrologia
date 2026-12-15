# Victorine tier A: harmonisation of the LETTERS (A1–A6), harmoniser H1 (Opus), 2026-12-14

## Scope

- **Works:** 11517 (A2), 11513 (A1), 10826 (A3), 11516 (A4), 11518 (A5), 11525 (A6): 15 English chunks by stints S1 (A1–A4), S2 (A5, A6 I–II) and S3 (A6 III–VII).
- **Rulings:** written into `GLOSSARY.md` § LETTERS (L1–L7), which binds these six works. They govern under RUN.md R1–R4.
- **Not touched:** A8 / 11577; any Latin; `data/plate-reads.json`, `data/tei-patches`, `data/plate-notes`; the stints' cruces, plate-read and patch files; any script.
- **Method:** the English was changed by exact string replacement only, body only (frontmatter excluded). Each edit was asserted to match its expected count before it was applied.
- **Total: 52 edits = 76 replacements in 13 chunks.**
- **Scratch files** (`/private/tmp/claude-501/s/143311969742/scratchpad/vicA-H1/`):
  - pre-harmonisation backup: `backup/`
  - script: `apply.py`
  - site log: `log.json`

## 1. Terms: replacements by term (counts)

| term | ruled | replacements | where |
|---|---|---|---|
| Guarinus / GUARINUS | **Guarin / GUARIN** (persons in English usage, as S1's Gilduin and Achard) | 26 (15 + 11) | 11518/0000 15, 0001 7, 0002 4: heads, salutations, note (33) |
| Gilduinus / GILDUINUS (abbot of Fontaine-Jean) | **Gilduin / GILDUIN** (one name, one form) | 2 | 11518/0000 VI head and salutation |
| *Fons Joannis* | **Fontaine-Jean** (identified place, modern form) | 3 | 11518/0000 head VI, salutation, note (34) |
| *Arwasia / Arowasia / Aroasia* | **Arrouaise** (the A5 VII head already had it) | 5 | 11518/0000 VII text ×3, note (36) ×2 |
| "Saint" | **St** | 7 | 11518: St Lawrence ×2, St Victor ×3, Hugh of St Germain, St Angelo (was "S. Angelo") |
| "Blessed Victor" | **blessed Victor** | 2 | 11518/0000 IV, 0001 X |
| "S. and A. B." | **greeting and apostolic blessing** (expanded, as S2) | 1 | 11516/0000 VI |
| "of the S. R. E." | **of the Holy Roman Church** (expanded, as S2) | 2 | 11516/0000 V, 0001 XII |
| *animus* rendered "mind" | **spirit** (11535; all three TERMS) | 3 | 11516/0000 V ×2; 11518/0000 I. *bono animo* "with good will" kept as an idiom |
| *beatitudo* rendered "blessedness" | **beatitude** | 2 | 11516/0000 VIII salutation; 11525/0004 V |
| *qualiscunque dictus abbas* "abbot so called, such as he is" | **such as he is, called abbot** | 1 | 11513/0000 I |
| particular church "Church" | **church** | 4 | 11516/0000 IV head + body ×2 (Worcester); 11525/0004 V *nostra Ecclesia* |
| *Regulares canonici*, *Regularem Canonicum* | **canons Regular**, **Canon Regular** | 2 | 11525/0003 IV |
| *domni Lucae* "Dom Luc" | **dom Luc** (the plate prints lower case) | 1 | 11525/0000 title line |
| *frater ODO* (lower case on the plate) "Brother ODO" | **brother ODO** | 2 | 11525/0004 V, 0006 VII salutations |

**Checked and already uniform (no change):**
- *salutem* "greeting". S3's flag was a false alarm: S2's "happiness" renders *felicitatem* in A6 II.
  - Logged exception: A4 XIII Jonas *quam non habet ipse, salutem*, "the health which he himself has not".
- *dominus papa* "the lord pope".
- *dictus abbas* "called abbot".
- *Vale* "Farewell".
- The *Vide in Alexandro III* stubs ("*See under* …").
- *communio* "communion".
- *obedientia* "obedience / an obedience".
- *mens* "mind".
- *religio vestra* and the other honorific abstracts.
- *conversi* "lay brothers".
- thou/you by number (Pattern 17) in all six works.
- Ervisius kept by S1 and S2 alike.

## 2. Heads (R3)

One form per work, each translated 1:1 with the plate's punctuation (GLOSSARY L6). **One head changed:**
- **11516 III:** "Pe., of St Chrysogonus, chaplain of the pope, to Ervisius …" → "**Of Pe. of St Chrysogonus**, chaplain of the pope, to Ervisius …".
- Why: *Pe. S. Chrysogoni, papae capellani, ad Ervisium* is a genitive with no *Epistola*, as in A5's heads, and the plate has no comma after *Pe.*

The A5 heads changed only by the name rulings (Guarin, Gilduin, Fontaine-Jean). The 11516 IV head changed only by "church".

A6 already matched R3:
- "FIRST LETTER." and "LETTER II.", then IV–VII as "LETTER N.";
- "LETTER III" without a stop, as the plate prints it (S3's patch is pending).

Head count and order are unchanged in every chunk.

## 3. Markers: R1 re-score of S2, and R4 on-disk re-check of all six works

**Standard applied** (GLOSSARY L7, applied alike in all six works so that S2's re-score under R1 does not leave S1 and S3 on another footing):
- **A `[var:]` stands when all four hold:**
  - the passage is a quotation;
  - the column has been plate-read, and the plate agrees with the TEI;
  - the divergence from the Clementine is a whole word or clause, so that the English of the Clementine would differ in words;
  - the divergent words are not in a clip.
- **No marker for:** excerpt-boundary connectives and speaker tags; word order or orthography; single-letter differences on the PL 196 single witness; adapted allusions; declared paraphrase; a different version throughout; a locator naming a verse that lacks the text.

**Checked on disk** against `sources/vulgate/clementine-flat.txt`, every item, by verse lookup: S1 16 (10826 8, 11516 8, plus the 11517/11513 allusions), S2 21 (11518 15, 11525 6), S3 42.

**I opened three plates myself** (200 dpi) because new markers stood near clipping:
- p712 top-left (1383A): *Benedictus Deus Israel* is mid-line and clean.
- p722 right column (1404D): *Non veni facere volu-* is clean; *-ntatem* is lost at the line-end clip, after the divergent words.
- p727, both columns:
  - 1413D: the line start that would hold *filium* is clipped. **Heb 12:6 is therefore withheld.**
  - 1414A: *si forte reddat mihi Dominus benedictionem* is mid-line.
  - 1414C–D: *secundum Psalmi sententiam … nec in fi-|liis*.

### 3a. `[var:]` markers that stand (5, all confirmed on disk), and withdrawals (0)

| work @col | marker | Clementine |
|---|---|---|
| 10826 @1338A (S1) | *amabant* → `[var: Vulg. *amabat*]` | Jo 11:36 *Ecce quomodo amabat eum* ✓ |
| 11525 @1410A (S3) | *dolorem* → `[var: Vulg. *laborem*]` | Ecl 1:18 *addit et laborem* ✓ |
| 11525 @1413B (S3) | *peribit* → `[var: Vulg. *transit*]` | 1Jo 2:17 *Et mundus transit* ✓ |
| 11525 @1415C (S3) | *Tentatio* → `[var: Vulg. *Militia*]` | Job 7:1 ✓ |
| 11525 @1415C (S3) | *cor* → `[var: Vulg. *animam*]` | Sir 2:1 *praepara animam tuam* ✓ |

S3's `[sic: in]` at 1416C was untouched. It is not a Vulgate marker, and it stands under R1.

### 3b. `[var:]` added (12)

| work/chunk @col | plate read (stint, page) | quotation as printed | marker added |
|---|---|---|---|
| 11518/0002 @1395D | S2 p718 L (clean; R bar only) | Job 38:11 *Huc usque venies, et hic infringes tumentes fluctus tuos* | `[var: Vulg. *Usque huc venies, et non procedes amplius, et hic confringes*]`. **R1's named case:** it omits a clause and has *infringes* for *confringes*. |
| 11525/0000 @1401D | S2 p721 (corners both read, no clip) | Mt 5:28 *Qui viderit … moechatus est* | `[var: Vulg. *omnis qui viderit … jam moechatus est*, "everyone who … has already committed adultery"]`. **R1's named case.** |
| 11525/0000 @1402A | S2 p721 R | Acts 4:32 *Erat illorum cor unum* | `[var: Vulg. *Multitudinis autem credentium erat*, "the multitude of believers had"]` |
| 11525/0002 @1404D | S3 p722 R (my 200-dpi check: clean) | Jo 5:30 *Non veni facere voluntatem meam* | `[var: Vulg. *quaero* for *veni facere*, "I seek" for "I came to do"]`. The verse has *non quaero voluntatem meam*. |
| 11525/0002 @1406A | S3 p723 R (the clip is on the left column) | Lc 18:11 *caeteri hominum: velut* | `[var: Vulg. *hominum, raptores, injusti, adulteri: velut*, "of men, extortioners, unjust, adulterers: as"]` |
| 11525/0003 @1407A | S3 p724 L (the clip is on the right edge) | Jac 3:2 *in lingua* | `[var: Vulg. *verbo*, "word"]`. Odo builds on *lingua*; S3 listed it but did not mark it. |
| 11525/0003 @1407B | S3 p724 L | Mt 5:22 *Qui dixerit fratri suo fatue* | `[var: Vulg. *Qui autem dixerit, fatue*, "whoever shall say, Thou fool"]` |
| 11525/0003 @1407C | S3 p724 L | Ps 14:3 *adversus proximum suum* | `[var: Vulg. *proximos suos*, "his neighbours"]`, placed before "(ibid)" |
| 11525/0003 @1407D | S3 p724 L | Pr 18:21 *in manibus linguae* | `[var: Vulg. *in manu*, "in the hand"]` |
| 11525/0005 @1413D–1414A | S3 p727 (my check: the divergent words are mid-line on the right column) | 2 Sam 16:10–12 *Dimitte ut maledicat … si forte reddat mihi Dominus benedictionem* | `[var: Vulg. *Dimittite eum ut maledicat: Dominus enim praecepit ei ut malediceret David … si forte respiciat Dominus afflictionem meam, et reddat mihi Dominus bonum*, "if perhaps the Lord may look upon my affliction … render me good"]`. Odo builds on *benedictio / maledictio*. |
| 10826/0000 @1338A | S1 p676 (PL 166, clean) | Mt 15:8 *Isti labiis me honorant* (*Et alibi*) | `[var: Vulg. *Populus hic labiis me honorat*, "This people honours me with their lips"]` |
| 11516/0000 @1383A | S1 p712 (my check: the top of the left column is clean; the blow-out is lower) | Lc 1:68 *Benedictus Deus Israel* | `[var: Vulg. *Benedictus Dominus Deus Israel*, "Blessed be the Lord God of Israel"]` |

**[var:] totals: 5 → 17.** By work: 10826 1 → 2, 11516 0 → 1, 11518 0 → 1, 11525 4 → 13. `[sic:]` (1) and `[cj:]` (1) are unchanged.

### 3c. Divergences checked and left without a marker (crux only), with the reason

- **S2, A5 item 1** (1389A–B, the Gospel saying, Mc 13:2 conflated). There is no single text, and the quotation sits in the p715 left-column line-start clip, where the TEI is followed and the plate was not read.
- **S2, A5 items 2–7 and 9–15.** Allusions or adaptations in the writer's syntax, or (Mt 22:29) differing only by a boundary word.
- **S2, A6 items 4–6.** Echoes, or not Scripture.
- **S3 items 1, 19, 23, 27 and 28.** A dropped *enim / nam / ergo / autem*.
- **S3 item 2.** *loquitur / victorias*: single letters on one witness.
- **S3 item 3.** *vir* added; the English is the same.
- **S3 item 4.** Heb 13:17 is an infinitive paraphrase. On p722 *per* is also lost in the clip ("Obe-|omnia").
- **S3 items 6, 8, 14, 16–18, 22, 34 and 40–41.** These match the Clementine.
- **S3 item 9.** Gen 4:7 is the Old Latin version throughout.
- **S3 item 11.** Word order only.
- **S3 item 20.** 1 Sam 16:7 is a different version throughout; Migne's roman type already marks Odo's words.
- **S3 item 24.** The speaker tag *dixit Ecclesiastes* is dropped.
- **S3 item 29.** Gal 5:21 does not contain the text.
- **S3 item 30.** Mt 16:26: *autem* is a boundary word, and *totum mundum* gives the same English.
- **S3 item 31.** Heb 12:6, which omits *filium*: **withheld.** The omission sits at the clipped line start of p727 L (*[om]nem quem recipit*). The divergence is probable, but R1 bars a marker on a clipped zone.
- **S3 item 36.** Heb 10:31: *enim* is a boundary word, and *manu* is a single letter.
- **S3 item 37.** Ps 145: Odo declares a paraphrase (*secundum Psalmi sententiam*).
- **S3 items 25, 32, 35 and 42.** Narrative or echo.
- **S1, 11516 items 2–8.** Allusions or adaptations; item 6, Jac 5:16, drops only *enim*.
- **S1, 10826 items 1 and 4–7.** Identical, adaptations, or (Ex 32:26) word order only.

### 3d. Corrections to the stints' VULGATE lists (found on disk; the English is unaffected)

- **S2, 11518 item 2.** *in justificationibus tuis exercebor* is not Ps 118:15, which reads *In mandatis tuis exercebor*. The phrase is v. 48, *exercebar in justificationibus tuis*.
- **S2, 11518 item 3.** Phil 2:12 in the Clementine reads ***cum metu et tremore***, so "identical" is wrong. *cum timore et tremore* is verbatim 2 Cor 7:15 and Eph 6:5.
- **S2, 11525 item 5.** Phil 2:2 reads *idem sapiatis … idipsum sentientes*. The form *idipsum sapere* is Phil 4:2.
- **S3 item 21.** The TEI and the English read ***addit … addit*** (= Clementine), not *apponit*. The crux's "*apponit* for *addit*" is an error. The `[var: laborem]` stands.
- **S3 item 37.** In the Clementine's verse division *Nolite confidere in principibus* ends Ps 145:2, and v. 3 begins *in filiis hominum*.
- **Minor, no consequence.** The Clementine's spellings differ from the stints' citations: Is 42:14 *Tacui semper, silui*; Lam 1:2 *lacrimae*; 1 Sam 2:1 *Exultavit*; Ps 93:17 *paulominus*; Phil 1:8 *Jesu Christi*; Lc 18:11 *ceteri*; Jac 4:4 *quicumque*.

**No `[var:]` was withdrawn.** All five existing markers are supported by the Clementine on disk.

## 4. Negations

**No negation was added or dropped.** None of the replacement strings adds an English negation word, and no marker gloss contains one.
- The English negation count per chunk (not/no/nor/neither/never/nothing/none/nobody/no one/nowhere/cannot/unless/lest/n't) is identical before and after in every chunk:
  - 11513/0000: 6
  - 10826/0000: 23
  - 11516: 12 / 18
  - 11518: 17 / 17 / 13
  - 11525/0000: 33; 0002: 22; 0003: 24; 0004: 49; 0005: 28; 0006: 24
  - the untouched chunks are byte-identical.
- **One Latin *non* entered the English apparatus,** inside the Job 38:11 `[var:]` (*et non procedes amplius*). It quotes the Vulgate's clause; it is not a negation of the English text.

**Negation-bearing sentences touched** (the negation itself was not edited in any of them):
- **11518/0000:**
  - head I ("urge him not to devote …"): name;
  - I s5 (*lest … not*): note (33) name;
  - head IV ("he cannot send"): name;
  - I s4 ("will not easily be given … in your spirit"): *animus*.
- **11518/0002:**
  - XIII salutation (*nt* "not"): St Lawrence;
  - XIII s5 ("Do not believe …"): Job `[var:]` with the Vulgate's *non*.
- **11516/0000:**
  - V s2 ("did not stand in the way"): *animus*;
  - V s3 ("nor did he hide"): *animus*;
  - IV s2 ("nor will the tears"): church.
- **11525/0002:**
  - III s12 ("I came not to do my will"): `[var:]`;
  - III p4 s8 ("I am not as the rest of men"): `[var:]`.
- **11525/0003:**
  - IV p3 s2 ("offends not in tongue"): `[var:]`;
  - IV p4 s3 ("Nor has done evil … has not taken up"): `[var:]`;
  - IV p6 s2 ("it does not well befit … a Canon Regular"): canon regular.
- **11525/0004:** V p7 s10 ("he does not know … their beatitude"): *beatitudo*.

## 5. Invariants and verify

Checked by script against the backup, for every chunk of the six works:
- **Unchanged and identical:**
  - frontmatter (byte-identical);
  - column anchors (sequence);
  - ⟦p⟧/⟦s⟧ ids (sequence);
  - `[n:]` (content and order);
  - `[nt:]` and `[fn:]` (count and order);
  - `[cj:]` and `[sic:]`;
  - the number of heads.
- **Changed:** only the `[var:]` count, as listed in § 3b.
- **Untouched chunks are byte-identical:** 11517/0000 and 11525/0001.

`node scripts/verify-english.mjs` (identical before and after):

```
11517  verify OK: 1 chunks, columns/notes/sections aligned, no duplicate paragraphs
11513  verify OK: 1 chunks, columns/notes/sections aligned, no duplicate paragraphs
10826  verify OK: 1 chunks, columns/notes/sections aligned, no duplicate paragraphs
11516  verify OK: 2 chunks, columns/notes/sections aligned, no duplicate paragraphs
11518  verify OK: 3 chunks, columns/notes/sections aligned, no duplicate paragraphs
11525  verify OK: 7 chunks, columns/notes/sections aligned, no duplicate paragraphs
```

## 6. For the coordinator

1. **The L7 standard extends R1 to S1 and S3.** It adds 10 `[var:]` beyond R1's two named cases. If R1 was meant for S2's list alone, these markers can be dropped (each is one string in `log.json`), and the standard narrows back to Pattern 14's sense test:
   - S1: Mt 15:8 and Lc 1:68;
   - S2: Acts 4:32;
   - S3: Jo 5:30, Lc 18:11, Jac 3:2, Mt 5:22, Ps 14:3, Pr 18:21 and 2 Sam 16:12.
2. **Heb 12:6 is withheld** because of the p727 clip. If a second PL 196 copy for col. 1413 is ever found, it adds `[var: Vulg. *omnem filium*, "every son"]`.
3. **Guarin and Fontaine-Jean / Arrouaise are rulings on English usage.** The bylines stay *Guarinus*, *Gilduinus*. Confirm or revert. Reverting is mechanical; the sites are in `log.json`.
4. **The `[nt:]` number question** (S1/S2: positional pairing, no printed number) was not touched. It is still the coordinator's open item from the round 1 log.
5. **The plate-read files (RUN R2/E11 analogy) and the stints' cruces are unchanged.** The integrator merges the stints' JSON as filed. The new markers stand on pages already recorded as read: p676, p712, p718, p721, p722, p723, p724, p727.
