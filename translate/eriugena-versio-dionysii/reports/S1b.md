# Report, stint S1b: chunks 0004–0009 (PL 122.1039C–1059B, *Celestial Hierarchy* II–X)

Stint S1b, 2026-12-09. No sub-agents, no commits, no API calls. Scratch work in `/private/tmp/claude-501/s/958591025633/scratchpad/e8-S1b/`.

## Files written

- `src/english/9184/0004.md` … `0009.md`: English, frontmatter copied from the Latin twins, column anchors in the Latin's sequence.
- `src/english/9184/cruces-S1b.md`: plate/TEI table, apparatus calls, every `[gr:]`, translation cruces, TERMS.
- `translate/eriugena-versio-dionysii/reports/S1b-PLATE-NOTES.tsv`: 283 rows (vl 237, vl-prose 1, fn 45).
- `reports/S1b-PENDING-TEI-PATCHES.md`: 3 patches + the sites considered and not patched.
- `reports/S1b-PLATE-READS.json`: 11 reads, n558–n568.

**Checks run.** Every anchor is unique across all 49 Latin chunks: I checked this with the injector's own normalisation. Then the real `inject-plate-notes.mjs` was run on a scratch copy (TSV as `data/plate-notes/9184.tsv`, Latin copied): **283 injected, 0 skipped**. Three rows were placed on a narrower window because of italic asterisks (1052B b, 1053A a, 1057B c), and I checked each placement by eye. `verify-english.mjs 9184` on that scratch copy passes 0004–0009. In the real tree it fails 0004–0009 only on "note markers — Latin 0", which is expected until the integrator merges the TSV and re-injects.

## Leaves read (corners first, every one)

| leaf | cols | witness | chunks |
|---|---|---|---|
| n558 | 1039/1040 | archive | 0004 (S1b's share: keys 11–29, NOTAE a–b) |
| n559 | 1041/1042 | archive (left clipped) + PA1041 | 0004 |
| n560 | 1043/1044 | archive | 0004, 0005 |
| n561 | 1045/1046 | archive (left clipped) + PA1045 | 0005, 0006 |
| n562 | 1047/1048 | archive | 0006 |
| n563 | 1049/1050 | archive | 0006, 0007 |
| n564 | 1051/1052 | archive | 0007 |
| n565 | 1053/1054 | archive (+ PA1053, one line) | 0007, 0008 |
| n566 | 1055/1056 | archive + PA1055 | 0008, 0009 |
| n567 | 1057/1058 | archive (left clipped) + PA1057 | 0009 |
| n568 | 1059/1060 | archive + PA1059 | 0009 (to 1059B); rest is S2's 0010 |

Text collated letter by letter against the chunks on every leaf.

## VL and NOTAE per leaf, against `FOOT-INVENTORY.tsv`

| leaf | inventory | found | match |
|---|---|---|---|
| n558 | 29 / 2 | keys 11–29 (19, S1b) + a, b; S1a holds 1–10 | yes |
| n559 | 38 / 3 | 38 / a–c | yes |
| n560 | 35 (+25*) / 5 | 36 entries / a–e | yes |
| n561 | 44 / 1 | 44 (43 = vl-prose) / a | yes |
| n562 | 21 / 10 | 21 / a–j | yes |
| n563 | 21 / 4 | 21 / a–d | yes |
| n564 | 17 ("10*") / 2 | 17 + 10* / a, b | yes |
| n565 | 14 / 2 | 14 / a, b | yes |
| n566 | 13 (+7*) / 7 | 13 + 7* / a–g | yes |
| n567 | 10 (+1*) / 8 | 10 + 1* / a–h | yes |
| n568 | 8 (+1*) / 2 | S1b: 1, 1*, a. S2: 2–8, b (below) | yes |

**For S2 (chunk 0010, n568), read at the plate, not in my TSV:**
VL 2 *E angeli virtutes.* at "communiter Virtutes (2) caelestes vocentur"; VL 3 *E vocantur.* at "Virtutes caelestes vocentur (3)."; VL 4 *BH prima.* at "illuminationibus, per primas (4) proportionaliter"; VL 5 *E vocantur.* at "Ierarchae angeli vocentur (5)."; NOTA b *Malach. II, 7; Apoc. II.* at "ab eloquiis nominatur (b)?"; VL 6 *esse om. A.* at "participatione sapientiae esse (6), et scientiae"; VL 7 *A intellectibus.* at "deiformibus intellectualibus (7): attente"; VL 8 *E incessanter.* at "quantum possibile, incessabiliter (8) extenditur". ⚠ VL 2 and VL 3 sit in the chapter XI head, which the capitula list in 0003 repeats. As drafted, VL 2 matches twice and VL 3 matches only 0003, so S2 must anchor both on 0010's own head line.

## `[gr:]` per chunk

0004: 7 · 0005: 2 (one is the CH first-use note for *interpretatio*/σκοπός at 1044C) · 0006: 3 · 0007: 1 · 0008: 0 · 0009: 2. Total 15, each with a line in `cruces-S1b.md` § C. Four of them are Eriugena reading Οὐκοῦν as *Non ergo* (1046A, 1049C, 1052B) or adding a negation (1049C *non cognoscere*). All are kept, and the English carries the negation. At 1040B the negation agrees with the codex M that Migne's apparatus names.

First-use notes still owed for CH: *adunare* (no *adunare* for ἑνόω in II–X; 1049D has *uniri* for ἡνῶσθαι, a different word) and *discretio* (none in II–X).

## TERMS: words chosen that are not in the GLOSSARY

Full table in `cruces-S1b.md` § E. The ones that need the harmoniser:
- *rationalitas* "rationalness" (λογιότης, 1041B), kept apart from *rationabilitas* "rationality" (E22).
- *speculatio* for σκοπός at 1039C, "speculation" with a `[gr:]`. It is the one CH site where σκοπός is not *interpretatio*.
- Transliterations kept as such: *kyriarchia/kyriarchicus* kyriarchy/kyriarchic, *exusiarchia* exusiarchy, *ypofetico* "*ypofetic*" (S2 has *hypofetica* at 1060C: one English is wanted), *archas*, *metalepsis*, *poderis*.
- Calques: *potentificus* power-making (δυναμοποιός), *princificus* prince-making (ἀρχοποιός), *formificus* formific (καλλοποιός), *terlucens* thrice-shining (τριφανής).
- *uniri* "be united" (ἡνῶσθαι), *adunatio* "unification", *selectim* "selectly", *recaleficans* "rekindling" (ἀναζωπυροῦν).
- *Potestates* Powers / *potestas* authority / *potestativus* authoritative; *Virtutes* Virtues / *virtus* power; *Principes* Princes / *principatus* principalities.

## TEI and plate differences

Patches proposed (3): 1039C *lerarchiae* → *Ierarchiae*; 1045D *omnimo* → *omnino* (both copies); 1056D *Secundum vero* → *Secundam vero* (both copies).
Not patched: *quodomnium* 1043C and *sicsic* 1050C (both the plate's own), *paticipatam* 1057B (Migne's misprint), the stop after *circumligans* 1053C (punctuation, the coordinator's call), *est,/est.* 1056C (the two copies disagree), *anieperfectae* 1059B (t/i undecidable on both copies; English "before-perfect" by sense).

## What did not fit the card

1. **Floss's square brackets inside the text** (1046D, *[omnem vitam … innumerabiliter]*). I carried them into the English as printed, with spaced brackets as in the E6 precedent. VL 43's key stands *inside* the closing bracket in the Latin. In the English I set its `[nt:]` just after the bracket so that no marker sits inside a printed bracket.
2. **A key inside a chapter head** (n567 VL 7, n568 VL 2/3/5). The capitula list in 0003 repeats the heads, so a head anchor needs the `## CAPITULUM` line to be unique. The injector accepts this (frontmatter is skipped, the body head is not).
3. **`A∗` sigla.** These are Floss's raised-mark A, recorded with the 9180 `∗` convention. The card does not name the convention.
4. **Non-matching VL** (n563 VL 12, *de om. EH* at a key with no *de*) and **VL 10 *es:***. Both are carried as printed. The card has no slot for a Floss note that does not fit its word.
5. **Head numerals.** Floss prints *CAPITULUM II.* … *X.* with numerals. The English keeps numerals ("CHAPTER II."), whereas S1a's "CHAPTER ONE" follows *CAPITULUM PRIMUM* spelled out. Both are literal, and the harmoniser may want one form.
