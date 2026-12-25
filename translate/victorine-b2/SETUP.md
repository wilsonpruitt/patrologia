# SETUP: Victorine tier B second run, B10 + B11 (2026-12-24)

B10 = Hugh, *De arca Noe mystica* (11073, PL 176 cols 681A-704A, 9,215 Latin words in 10 chunks, stint S7).
B11 = Hugh, *De institutione novitiorum* (11076, PL 176 cols 925A-952B, 10,961 words in 11 chunks, stints S8 + S9).
No translation, no stamping, no commit, no deploy, no paid API, no sub-agents.

## Figure of the Ark: NONE printed

Migne prints **no figure, diagram, plate or fold-out of the Ark** in either work. Every leaf of all four copies is consecutive (no inserted plate). The text only refers to the drawing ("in pictura" and the like); the drawing the book describes is the one the Libellus de formatione arche (Sicard, CCCM 176) tradition attaches to *mystica*. So there is no `data/plate-figures/11073.tsv` (nothing to size). See ATTRIBUTION.md.

## Scans (step 1)

Three Garnier-reprint copies of PL 176 in `raw/scans/pl176/` plus the ORIGINAL 1854 Petit-Montrouge printing, downloaded: `raw/scans/pl176-1854/bim1854v176.pdf` (archive.org `bim_early-english-books-1641-1700_1854_176`, microfilm scan, black borders, legible). Maps (all re-read from printed corners): u0176 p=(c+13)/2, u176 p=(c+17)/2, g05 p=(c+19)/2 to col 941 then (c+23)/2 from 943, 1854 p=(c+1)/2. **g05 prints leaves 939-942 twice** (PDF pp.479-482), both viewed, identical. `PAGE-MAP.tsv`; renders `raw/scans/victorine-b2/<copy>/c<odd>.png` (26 pages each, 300 dpi).

## Which printing the TEI follows (RULING 1)

Line-start match of TEI against OCR: 1854 0.68 / 0.57, the three reprint copies 0.19-0.24. **Our TEI follows the 1854 printing**; the three reprint copies are one Garnier printing. So a word where TEI and 1854 agree and the reprint differs is a *printing variant*, never patched when ours construes (listed in FLAGS.tsv class V). Only a non-word that the reprint repairs is patched.

## Notes (step 2)

All 26 pages (12 B10, 14 B11) viewed whole width. **One foot note in both works: p681, foot of left column, "(7) Ductoris error.", key (7) printed in the text of 681B after the second "Christi,"** (seen on u0176, g05 and the 1854 printing). Recorded in `data/plate-notes/11073.tsv` (layer cn, numbered, Latin-only) and injected: `[cn: 7 | Ductoris error.]` in chunk 11073/0000. B11 has none. No Forte, asterisk or letter notes, no marginalia (band letters sit in the gutter). `data/plate-notes/coverage.json`: both works "full". `FOOT-INVENTORY.tsv` has the 26 rows.

## Letter check (step 3): 276 flags, 276 viewed (4-row crops: u0176, g05, u176, 1854)

`FLAGS.tsv`: 242 noise (OCR, ae/e, line-break hyphen, page-header text, band letters), 29 printing variants (class V, ours kept), 1 plate misprint (B), 3 patched + 1 missing note key (N: the (7) key).
**Patches** (`data/tei-patches/11073.json`, `11076.json`; each find matches once, chunking applied 2 and 7):
- 11076 0928C `vanitoquio` -> `vaniloquio` (all four copies read vaniloquio).
- 11076 0928B `incessu et acte` -> `incessu et actu` (reprints actu; 1854 clipped/blurred, "ac.." only, so recorded as illegible, not as confirming).
- 11076 0949C `prae augustia` -> `prae angustia` (reprints angustia; 1854 prints augustia).
- 11076 0949B head Cap. XVIII `in habitu et gesta.` -> `gestu.` (1854 prints gesta; reprints and the capitula list on p925 read gestu).
- 11076 `CAP XII.` -> `CAP. XII.` (head).
- Head patches below.
**Plate misprint, not patched:** 11073 0703A `cuilibeat` (all four copies print it; read cuilibet). A crux for S7.
**Words ours has that no reprint copy prints:** `prius` at 692A (1854 and TEI have it, reprint omits); `mani-` of `manifesto` at 946B (reprint line reads "magis festo propalare" beside the gutter letter C; 1854 reads manifesto). **Words the copies print that we lack:** only the key "(7)" and its note (now supplied). Open and unlooked: nothing.

## Heads (step 4) (RULING 2)

Plain main head so the page builder keeps the text: B10 `DE ARCA NOE MYSTICA.` then `CAPITULA.`; B11 `DE INSTITUTIONE NOVITIORUM LIBER` then `CUJUS HAEC SUNT CAPITULA:` (the plate sets *De institutione novitiorum* and *Liber* on two lines; merged into one plain head). The capitula lists were run on as one paragraph with CAP. I. as the first entry instead of a false section head, so each list comes out once, and the real `CAP. I.` (B10: "De arcae igitur descriptione ut supra.") opens the text; B11 text has `PROLOGUS.` then CAP. I-XXI with rubrics. Words changed: +4 (title B10), +4 (title B11), +2 in the [cn:] note.

## Chunks (step 5)

`CHUNKS.tsv`, `STINTS.tsv` (S7 B10 9,215 words; S8 B11 chunks 0000-0005, Prologus + Cap. I-XI, 5,307 words, to 938A; S9 chunks 0006-0010, Cap. XII-XXI, 5,654 words, from 938B), `FLAGS-S7/S8/S9.tsv` (only still-open rows: the variants and the misprint, with readings per copy). `data/volumes.json` md5 unchanged (7507b16e98475490864d7f2f2ae7e671), chunks not stamped.

## Census (step 6) and attribution (step 7)

`CENSUS.md` (+ `CENSUS-SHARED.tsv`): negatives per chunk, love words by column, Scripture quotations vs the Clementine Vulgate, shared runs of 8+ words (longest with 11072 *De arca Noe morali*: 14 words at 698C/637D; with the nine first-run works only 11077 "Beati immaculati in via..." 9 words), B10 colours/measures/numbers/names, B11 technical words. `ATTRIBUTION.md`: no doubt of authorship found; two Bodleian pages gave 403, so those points rest on search snippets.

## RULINGs (need a decision, or record one)

- **RULING 1**: the TEI follows the 1854 printing; the reprint is the second witness. Printing variants are not patched (only non-words repaired). Consequence: a `[var:]` against Migne must name the printing (1854 vs the 1879-80 reprint). Wilson/stint to confirm.
- **RULING 2**: main-head wording for B11 (`DE INSTITUTIONE NOVITIORUM LIBER`, merged) and the capitula-list treatment.
- **RULING 3**: byline "Hugh of St Victor" for both.
- **RULING 4**: two toward-the-reprint patches where 1854/TEI print a non-word or a head slip (acte, augustia, gesta); recorded in FLAGS.tsv with the 1854 reading.
- **RULING 5**: 11073 `cuilibeat` stays, to be rendered *cuilibet* with a `[sic:]` only after the stint's own plate read (all four copies print it, so the marker is licensed once read).
- B10 contains Greek (alpha, omega, chi at 681B; anatole, dysis, arktos, mesembria, eikonas at 686); the TEI has them as `<foreign xml:lang="greek">` and the chunker strips the tag with a log line.

## Not done

No English opened. Two Google Books 1854 volumes (`bub_gb_PlZ_Dz0KvCkC`, `bub_gb_1KasbjUZEiAC`) were identified as PL 177 and 175, not used. F065 `nascimur` is a variant (1854 breaks nasci-|mur). No figure tracing (no figure).
