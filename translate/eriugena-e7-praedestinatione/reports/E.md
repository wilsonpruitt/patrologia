# E7 stint E report: 9179 *De divina praedestinatione*, chunks 0020–0025 (PL 122.405B–423A)

2026-12-09, Opus. Brennan was not consulted, and no other translation was either. Nothing was committed, no sub-agents or API calls were used, and nothing outside my own files was written.

## Chunks written
`src/english/9179/0020.md`–`0025.md`. Each file's frontmatter is verbatim from its Latin twin.

Word ratios with notes stripped: 1.47, 1.42, 1.47, 1.41, 1.43, 1.39.

Contents of the range:
- end of Cap. XII (§ VI)
- Cap. XIII, XIV, XV
- Cap. XVI §§ I–V (to *creare voluit.*, 0423A)

## verify-english: the expected k per chunk until merge
"note markers — Latin 0, English k": 0020 12, 0021 6, 0022 11, 0023 8, 0024 21, 0025 15 (73 = 59 `fn` + 14 `vl-prose`).

In the real tree, 0024 also shows a ratio failure (1.96). That is the 21 `[nt:]` being counted against a Latin with no notes; it disappears once the notes are injected. The real tree also warns "0024 guillemet counts differ, Latin «5 »5 vs English «7 »7": the two extra pairs are quotations inside Prudentius's notes (n245 b, n246 d). They match once the notes are in the Latin, and the dry run does not show the warning.

Dry run in a scratch copy of the tree, with my TSV injected as `data/plate-notes/9179.tsv`:
- The injector placed 148 of 149 rows. The one skip is n239 VL 1, which is unplaced.
- verify-english then reported nothing for 0020–0025 except one warning: "0024 question marks 11 EN vs 10 LA". That is the plate's *essentiae? Quid* at 0417A; the patch is filed and the warning clears at merge.

The real tree was not injected.

## Leaves read (with corners)
`leaf = (odd col + 73)/2` held on every leaf. The second witness was Google Princeton YkVOAAAAYAAJ, PA405–PA423, used on every leaf.

| Leaf | Corners | Note |
|---|---|---|
| n239 | 405/406 | Seam with D (NOTA a is D's) |
| n240 | 407/408 | |
| n241 | 409/410 | |
| n242 | 411/412 | Archive clips the right column; read on PA411 |
| n243 | 413/414 | *per-\|fidiae* across the column break |
| n244 | 415/416 | Archive clips about a third of col 416; read on PA415 |
| n245 | 417/418 | The doubled clause is on the plate |
| n246 | 419/420 | Archive clips col 420 and the foot's line ends |
| n247 | 421/422 | |
| n248 | 423/424 | Seam with F: only the six lines of 0423A |

Method on each leaf:
- both columns read in strips
- the foot cropped full width
- tesseract `lat` OCR of the foot diffed against the transcription

All leaf images have been deleted.

## VL / NOTAE against the inventory
Every leaf matches FOOT-INVENTORY.tsv.

| Leaf | VL | NOTAE | Note |
|---|---|---|---|
| n239 | 14 | a–l | a is D's. VL 1 is unplaced. b is prose. |
| n240 | 6 | a–c | VL 6 is `vl-prose`. |
| n241 | 7 | a–d | |
| n242 | 13 | a–f | VL 1 is `vl-prose`. |
| n243 | 5 | a–e | |
| n244 | 9 | a–i | g is prose. |
| n245 | 8 | a–f | VL 1 is `vl-prose`; a, b, c are prose; b is keyed on the Cap. XVI head. |
| n246 | 12 | a–f | VL 5–12 are `vl-prose` (the later hand). Key b is printed twice. d, e, f are prose. |
| n247 | 14 | a–g | VL 1 and 7 are `vl-prose`; a is prose. |
| n248 | 2 of 13 | a of a–d | Seam leaf. |

The TSV holds 149 rows: 76 `vl`, 14 `vl-prose` and 59 `fn`. There are no starred keys.

## Seam leaves
- **n239:** I left NOTA a (0405A, *non est (a)*) to D. VL 1 (*al. autem*) has no visible key, so it could fall in either stint's lines.
- **n248:** I took VL 1, VL 2 and NOTA a. I left to F VL 3–13 and NOTAE b–d.

## Negation counts (Latin tokens / English, by script, notes stripped)
| Chunk | Latin | English |
|---|---|---|
| 0020 | 52 | 55 |
| 0021 | 47 | 40 |
| 0022 | 58 | 57 |
| 0023 | 54 | 51 |
| 0024 | 67 | 68 |
| 0025 | 41 | 40 |

Every paragraph where the counts differ was checked token by token. The differences are lexical only:
- *nonne*, *nondum* and *nolentem* are uncounted on the Latin side.
- "cannot" and "lest" are uncounted on the English side.

One added "no" was found and removed: "So, no doubt," for *nimirum* at 0416C.

## TEI/plate differences: 3 filed in `data/briefs/9179-PENDING-TEI-PATCHES-E.md`
In all three, both copies agree, and each find string occurs exactly once.

1. **0413A:** a duplicated syllable. The TEI has *perfidiae [0413A] fidiae* where the plate has *per-|fidiae*. This is our artefact.
2. **0417A:** the plate prints *essentiae? Quid*, and the TEI has no "?".
3. **0416B:** the plate prints *Iesum* where the TEI has *Jesum*. This patch is optional.

Not filed, each with a crux:
- 0413B: no point after *electorum*.
- 0416D: *essentiae?* (the sweep's `?` row).
- 0417B: *miseraque esse.*
- 0421B: *sensibil  a bono*, with dropped sorts. The TEI stands under E11.
- 0422A: *eum ipsum factum*, printed so (= TEI).

## Markers fired
- `[var:]` ×1, at 0418C. The *Hoc est initium figmenti Domini …* quotation, which Floss locates at Ps 103:26, against the Clementine's *draco iste quem formasti ad illudendum ei*.
- `[sic:]`, `[cj:]`, `[d:]`: none.
- `[nt:]`: 73.

## TERMS ⚑ (full table in `src/english/9179/cruces-E.md` under `## TERMS`)
- ***eligere*** is "elect", including the Scripture *Nonne ego vos duodecim elegi* ("Have not I elected you twelve"), because the argument turns on *electus*.
- New words: ***filiolitas*** "sonship"; ***abdicatio*** "disinheritance"; ***aequamen justitiae*** "the balance of justice"; ***interitus*** "destruction"; ***plectere*** "smite"; ***libido*** "lust"; ***opificium*** "craftsmanship"; ***compensative*** "compensatively"; ***praeque destinator*** "fore-destiner".
- ***a/e contrario*** is "from the contrary". The glossary seed proposed "by contrast", which R1 never ruled; "from the contrary" follows C's enthymeme wording.
- ***auctoritas*** is "authorship" at 0420B (*nullius peccati auctoritas*), the same sense as C's ruled 0378A exception.
- ***vitium*** is "vice" everywhere, as F has it in 0027, including the logical *vitium non recipit*.
- ***torqueri*** is "be tortured", grouped with *cruciari*.
- ***traditor*** is "who handed over" at 0407C and "betrayer" at 0412D.
- ***delictum*** is "offence".
- ***Filii Dei*** is capitalised where the plate capitalises it.
- *Exemeron* is rendered *Hexaemeron*.
- The vl/vl-prose calls on *al.* whole-clause readings are mine to confirm: n240 VL 6, n242 VL 1 and n248 VL 1 are prose; n242 VL 8 and 9 are `vl`.

## Cruces that need a human
1. **0410A *a praedestinatis*:** there is no *non*, against 0409D's *a non praedestinatis*. Rendered as printed (7a).
2. **0411B *inquam*:** printed "I say" inside an Augustine quotation.
3. **0416D–0417A:** the doubled clause is on the plate and explained by n245 VL 1. Rendered twice, with no `[d:]`.
4. **0419A *Juste igitur punita misera*:** elliptical.
5. **0422A *eum*:** rendered with the *cum* sense, and no marker.
6. **n246 VL 8** *....cari* is illegible in Floss. Not guessed.

## Chunks found clean at the plate
- **0020 and 0021:** clean, word for word.
- **0022–0025:** the filed and recorded differences fall in these four chunks (0413A–B in 0022; 0416B in 0023; 0416D–0417B in 0024; 0421B and 0422A in 0025).

## Files
- `src/english/9179/0020.md`–`0025.md`
- `src/english/9179/cruces-E.md`
- `data/briefs/9179-PLATE-NOTES-E.tsv`
- `data/briefs/9179-PLATE-READS-E.json`
- `data/briefs/9179-PENDING-TEI-PATCHES-E.md`
- `translate/eriugena-e7-praedestinatione/reports/E.md`
