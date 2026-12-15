# INTEGRATION: Victorine tier A (11517, 11513, 10826, 11516, 11518, 11525, 11577), 2026-12-14

Integrator (Sonnet). No sub-agents, no commits, no deploys, no API calls. `chunk-work.mjs`, `inject-plate-notes.mjs`, `mark-sentences.mjs` were NOT run (stamps intact). `data/volumes.json` md5 before and after = `788a2ae8186d166d71fc58701af403e2`. Backups of everything touched: `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-integ/bak/` (`latin/`, `english/`, `misc/` = tei-patches, plate-notes TSV, plate-reads.json, coverage.json, volumes.json). Scripts used: `patches.py` (the patch table, with the TEI finds/replaces and the `why`), `apply.py`, `merge_reads.py` in the same folder.

## 1. TEI patches (data/tei-patches/<idno>.json, text insertion before the closing `]`; every find checked unique in the XML after the earlier patches were applied, in order)

| work | before | added | now |
|---|---|---|---|
| 11513 | 1 | 1 | 2 |
| 10826 | 1 | 6 | 7 |
| 11516 | 1 | 3 | 4 |
| 11517 | 1 | 0 | 1 |
| 11518 | 1 | 6 | 7 |
| 11525 | 1 | 14 (+ the existing title patch edited, see 2) | 15 |
| 11577 | 10 | 16 | 26 |

Total 46 rows added. Each was hand-applied to the stamped Latin chunk (token-level replace, ⟦p⟧/⟦s⟧/column markers untouched). All briefs' rows were accepted except those that were never patches:

- **Merged (46):** 10826 1337A *crudeli*, 1337B *coram*, four lacuna-dot counts (1337B, 1337C x2, 1338A); 11513 1382D *impendatis*; 11516 1385C *arbitrabimur*, 1384A *E. S.*, 1386C *decanum.*; 11518 1391B *canonicos*, 1395D x2 (two commas out), 1396C *negotia.* (stop after the key), 1397A (comma out), 1397B *debuerunt*; 11525 S2 rows 1-5 (1401D *violentia*, 1402A stop out, 1403C semicolon out, 1404A *Quis, quaeso, docuit*, 1404B *Antonius. Habes*), S3 rows 1-9 (head *EPISTOLA III* no stop, 1404C *aliud*, 1406A *Matth. VI*, 1408D *admonerem*, 1409C *quia*, 1412B *suis*, 1412C *cognosces.*, 1415D no *bonas*, 1416C *inserit*); 11577 S4 6 (1135D *suo*, 1138A *commistione*, 1138B *esse*, 1142D *caedi*, 1143C comma out, 1132D colon), S5 2 (1145B *quoquo*, 1157C *adscribimus*), S6 8 (1160D anchor, 1161A stray `?`, 1161D *cum*, 1163A *et*, 1164C *cum*, 1165A *in corpore*, 1170B *minutissimorum*, 1170D *subtilius*).
- **Dropped / not patches (as the stints and harmonisers filed them):** S5 1150D *vet* (withdrawn: press variant of copy a, crux only); S5 1147D *pariet*, 1150A *Filius* (plate defects where the TEI is clean); S4 1142D *vosse/ver vartes* (plate defect), S4 press variants a/b (1129A QUARTUOR etc.: no move of the TEI to copy b, S4 proposed none); S6 press variants list; 11525 S3 single-letter and clipped-zone items and the two "plate does not construe" items (1412B *Debeo*, 1416A *desiderare*); 11516 S1 not-patched (*de Patris*, *Wirgoniensis*, *delegantur*, *Latorum*); 10826 *lacui*/*tacui*, 1338A point; 11518 S2 plate-defect list; 11525 S2 *promissimus*, *ceterior*, etc.; S3 `quidam` (*quiddam* taken, the plate's *quidam* is a single-letter misprint).
- **Sentence-boundary effects (applied, NOT renumbered, reported):** the Latin was stamped before these stops existed, so no ⟦s⟧ marker was added at any of them. (a) 11516 0000 1386C *decanum, Valete* -> *decanum. Valete.* (Latin s8 now holds two sentences; the English, as harmonised, already splits it with a repeated `⟦s8⟧ Farewell`, a pre-existing duplicate id). (b) 11518 0002 1396C *negotia* -> *negotia [fn: 41 …]. Ecclesiae vestrae, etc.* (stop after the injected key, as the plate; inside s1). (c) 11525 0001 1404B *Antonius, Habes* -> *Antonius. Habes* (inside one stamped sentence). (d) 11525 0005 1412C *cognosces. Recole* (same). (e) 11577 0001 1132D *bulla.* -> *bulla:* (removes a stop, no boundary was marked). Removals of stops (11525 1402A, 1403C) likewise sat inside single stamped sentences. `align-sentences` still reports 100% on every one of these paragraphs. Wilson/coordinator may want ⟦s⟧ ids added at (a)-(d) at the next stamping decision; nothing was renumbered.
- **Word counts:** frontmatter `words` (Latin AND the English twin) and `manifest.json` / `CHUNKS.tsv` changed by the net word delta: 10826 0000 1027->1022 (dots; manifest sourceWords 1026->1021), 11525 0003 1021->1020, 11525 0006 1055->1054 (manifest sourceWords 7090->7088), 11577 0010 1553->1552 (the stray `?`), 11577 0011 1540->1541 (*in corpore*). The (41) key stop did not change a count.

## 2. A6 title (RUN ⬜ ruling)

`data/tei-patches/11525.json` title patch: `<hi>Spicilegio,</hi>` -> `<hi>Spteilegio,</hi>` and `p. 529.)` -> `p. 529).` (the plate's stop outside the parenthesis, S2 row 6); `why` extended with the ruling. Latin chunk 11525/0000: `(Ex domni Lucae d'ACHERY *Spteilegio,* edit. nov. tom. III, p. 529).` English untouched: "*Spicilegium,*" with S2's existing crux.

## 3. Notes (data/plate-notes/11518.tsv rows + the injected `[fn:]` in src/latin/11518)

- (34) *Guillelmus* -> **Guillemus** (plate).
- (36) *caput seu congregationis* -> **caput … seu congregationis** (a word lost at the clip after *caput*). English `[nt:]` edited to match: "the head … or of the congregation of Arrouaise" (the only English wording edit besides the 1160D anchor; the `…` mirrors the Latin).
- (38) *creatus …ugenio III* -> **creatus … Eugenio III** (English already read "created by … Eugenius III").
- (44) *Robertum* -> **Robertam**; *videntur* -> **videntnr** (plate). English "Robert", "seem not to have" unchanged (matches).
- (41): the TSV row is unchanged (anchor words as before); the TEI patch puts the stop after the key as the plate prints.
- Not changed: (33), (35), (37) as PREP/S2 (illegible stays illegible), (28)-(32), (39), (40), (42), (43). *Innocentii* kept (the plate is blotted, `Innocenıis`). Note (1) of 10826 was already fixed by S1 (*se reclusit*). 18/18 `[fn:]` still match 18 TSV rows.

## 4. Anchor 1160D

11577 0010: the second `[1160C]` (in *Et Christus et Petrus est [1160C] homo*) -> **`[1160D]`** in the Latin chunk AND the English chunk; TEI patch row (find `Petrus est\n<pb n="1160C"/>\nhomo; vel,`) added. Column sequence now, Latin = English: 1159B, 1159C, 1159D, 1160B (capitula, as printed), 1160C ([p29] *Jam quae sunt*), **1160D**, 1161A, 1161B, 1161C ... continuous; the earlier 1160A/1160B (0009) lead into 1159B (capitula of Lib. IV) as printed, unchanged. verify-english 11577 OK.

## 5. Plate reads (data/plate-reads.json, pure text insertion of seven blocks before `"9185"`; diff = additions only; no key of any existing work touched; blocks written with the stint's own key order)

| work | stint reads | harmoniser re-reads | total reads | notes |
|---|---|---|---|---|
| 11517 | 2 (S1) | 0 | 2 | |
| 11513 | 1 (S1) | 0 | 1 | |
| 10826 | 2 (S1) | 0 | 2 | |
| 11516 | 4 (S1) | 1 (H1 p712) | 5 | |
| 11518 | 6 (S2) | 0 | 6 | |
| 11525 | 11 (S2 3 + S3 8) | 2 (H1 p722, p727) | 13 | `page_map`, `second_witness`, `scan` joined `[S2] … | [S3] …` |
| 11577 | 24 (S4 8, S5 9, S6 7) | 14 (H2, copy a) | 38 | `second_witness` kept as an object {scan, page_map, reads}: 24 stint reads + 14 H2 re-reads of copy b = 38 |

Harmoniser reads are depth `spot`, source "(H1/H2 re-read)", each inside the stint's own full read of the same page (no range widened). H1 pages: 11516 p712; 11525 p722, p727. H2 pages: copy a (145unk) pp 584, 586-589, 593-595, 598-602, 604; copy b (10unk) pp 582, 584-587, 591-593, 596-600, 602. Overlapping stint entries (11525 p722; 11577 p591, p599) are kept as separate rows, as in E7.

## 6. Gates (final state)

- `verify-english` x7: **OK** (11517 1 chunk, 11513 1, 10826 1, 11516 2, 11518 3, 11525 7, 11577 14). 11577 prints the corpus-style em-dash note (2 supplied, 0.1/chunk), not an error.
- `plate-gate` x7: **exit 0** (markers: 11517 0, 11513 0, 10826 2, 11516 1, 11518 1, 11525 14, 11577 14; recorded reads 2/1/2/5/6/13/38). Before the merge 11577 listed unread columns (1164A, 1166C ...): all covered by the S4-S6 reads now merged. Nothing widened.
- `align-sentences --write` x7 (also rewrote `data/sentence-align/<idno>.tsv` and normalised some English ⟦s⟧ ids, e.g. `⟦s1+2⟧`, no text changed; checked by a marker-stripped diff against the backup: only the intended edits differ):

| work | paragraphs | sentence-level | fallback to paragraph | ragged | ratio |
|---|---|---|---|---|---|
| 11517 | 6 | 6 (100.0%) | 0 | 0 | 1.10 |
| 11513 | 8 | 8 (100.0%) | 0 | 0 | 1.10 |
| 10826 | 8 | 8 (100.0%) | 0 | 0 | 1.13 |
| 11516 | 43 | 42 (97.7%) | 1 (11516.0.7, the salutation `Fr. PE. S. Chrysogoni`, 3 Latin sentences vs 1 English `⟦s1+s2+s3⟧`, S1's choice, pre-existing) | 0 | 1.13 |
| 11518 | 37 | 37 (100.0%) | 0 | 0 | 1.11 |
| 11525 | 53 | 53 (100.0%) | 0 | 0 | 1.11 |
| 11577 | 177 | 177 (100.0%) | 0 | 0 | 1.13 |

Side effect to know: the aligner mirrored the Latin's split at *vol. | II* in 11577 0000 p5 into the English (`vol. ⟦s1⟧ II`), as 10826 p6 already does (`t. ⟦s3⟧ I`): citation abbreviations, harmless.

## 7. coverage.json

Not touched: no fact changed (notes_recovered, coverage depth, method text all still true).

## 8. Files touched

- `data/tei-patches/{10826,11513,11516,11518,11525,11577}.json` (11517 unchanged)
- `data/plate-notes/11518.tsv` (4 rows' note text)
- `data/plate-reads.json` (7 blocks inserted before `"9185"`)
- `src/latin/{10826,11513,11516,11518,11525,11577}/NNNN.md` (hand edits above; 11517 untouched) and `src/latin/{10826,11525,11577}/manifest.json` (word counts; 11525 `heads` "EPISTOLA III")
- `src/english/11518/{0000,0002}`, `11525/{0002,0003,0006}`, `11577/{0010,0011}` (note `…`, head frontmatter, words, 1160D anchor) plus aligner id normalisation in 11513 0000, 10826 0000, 11518 0000/0002, 11525 0002-0006, 11577 0000-0002, 0006, 0007
- `data/sentence-align/{11517,11513,10826,11516,11518,11525,11577}.tsv`
- `translate/victorine-a/CHUNKS.tsv` (4 word counts), this file.
- Not touched: TEI XML, `data/volumes.json`, coverage.json, scripts, any commit/deploy.

## 9. Open (not mine to decide)

1. Sentence boundaries at (a)-(d) in section 1 (Latin has no ⟦s⟧ at the new stops).
2. `build-work-page.mjs` `[fn:]` label/regex (PREP § 6) is still open before ship.
3. A re-chunk would now reproduce these Latin edits from the patches, except hand-only changes: the 11518 notes (TSV edited too, so a re-inject reproduces them), the English-side edits, and the `…` and heads which come from the patches/TSV.
