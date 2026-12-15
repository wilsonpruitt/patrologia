# PENDING TEI PATCHES — 11514 (Sequentiae) and 11328 (Epitaphium)

Setup (Sonnet), 2026-12-15. **Nothing here is applied; `data/tei-patches/` was not touched.** A later session writes
`data/tei-patches/11514.json` and `11328.json` from this list, after the 600 dpi / second-witness reads marked below.

## Shape of a `data/tei-patches/<idno>.json` file

```json
{ "note": "Corrections to the Corpus Corporum TEI for <idno> ... These correct the DIGITIZATION, never Migne.",
  "patches": [ { "work": "...", "col": "1423A", "find": "<exact TEI string, matched EXACTLY ONCE>",
                 "replace": "<replacement>", "why": "plate read date, witnesses, what and why" } ] }
```
`chunk-work.mjs` applies them in order before the transform and **exits if a `find` matches 0 or 2+ times**, so every `find`
carries enough context to be unique (a refrain line occurs several times: include the neighbouring line). A defect that is
Migne's own PRINTING (not our digitisation) is never patched: the TEI keeps the printed word and it is a crux (LS10).
Rule from CLAUDE.md 8a: no `[sic:]` or `[var:]` is written on a column nobody has read at the plate.

## Reading state (what I have read, and what is still open)

Every plate difference below was seen on at least one scan; those marked **seen x3** were read at 200 dpi on all three
complete copies (ours = Google `patrologiaecurs104unkngoog`, cur196mign, u0196: one printing, same line breaks). **Nothing is
marked settled**: the brief asks 600 dpi + second witness for every letter, so **every row is "needs 600 dpi + second witness"**
and the 200 dpi readings are leads. Two classes are separated:

- **TEI differs from the plate and the plate print is sound** (our digitisation is wrong): patch.
- **Plate prints a misprint and the TEI sound or construing** (Migne's type): no patch, crux only.

## A. Banner and heads

| col | find (TEI) | replace | note |
|---|---|---|---|
| 1423A | `<div1>\n        <head>I. DE SANCTO STEPHANO.</head>` | prepend `<head type="book-title">ADAMI A SANCTO VICTORE SEQUENTIAE.</head>` and the plate's subtitle line `(Clichtoveus, Elucidarium ecclesiasticum, Basileae 1517, fol.)` as `<head type="book-title">` (second) | banner as printed (*Elucidarium*, not *Elucidatorium*): crux in the Latin; 9215 precedent. Exact title wording to be read at 600 dpi on p732 (u0 OCR: "ADAMI A SANCTO ... (Clichtoveus, Elucidarium ecclesiasticum, Basileae 1517. fol.)"). **RULING P1:** one head or two. |
| head XXXI | `<head>XXXI DE SANCTO MICHAELE</head>` | `<head>XXXI. DE SANCTO MICHAELE.</head>` | TEI lacks the stops of every other head; plate (p779) subtitle faded in cur: read ours/u0. |
| heads | all 36 | compare with the plate heads | the plate heads read "II. DE SANCTO JOANNE EVANGELISTA." etc.; TEI heads match except XXXI. **Seen** only in the census, not letter-collated: needs 600 dpi. |

## B. Stanza starts and second-level indents (LS11)

The TEI marks stanza starts three ways (`rend="indent"`, `indent="1"` on numbered lines, leading space) and not at all in
IV, VI, XXVI, XXIX, XXXIV (see PROSE-TABLE.tsv, "tei_verse_p_units"). **The patch is one per prose** (replace the prose's whole
verse block). It is only sensible after the plate stanza structure of each prose is read at the transcription visit (the TEI's
`<p>` units are the starting guess). The shapes:

| prose | TEI today | plate (seen) | patch |
|---|---|---|---|
| IV | 3 `<p>` (28 + 4 + 4), 6 `rend=indent` | 4 x 7 + 2 x 4 (my census), numerals 30/35 on lines 31/36 | split the 28-line `<p>` into 4 stanzas of 7 lines; read each start at 600 dpi |
| VI | one `<p>` of 40 lines, 17 `indent` | alternating-indent couplet structure | one `<p>` per plate stanza |
| XII | 16 x 4, 33 `indent` | 3 lines then a short close set deeper (second level) | `rend="indent2"` on the 4th line of every stanza; **needs a patch per stanza (16)** or a one-time block replace |
| XXVI | 6 `<p>` (24, 4 x 4, 20) | irregular | read |
| XXIX | 6 `<p>` (3 x 3, 5, 11, 23) | irregular | read |
| XXXIV | 10 `<p>` (4 x 8 + 2 x 10) | couplets with alternating indents | read |
| XXXV | 12 x 4, 12 `indent` | 4-line stanzas, the fourth deeper (p785) | `indent2` on the 4th line |
| all others | 3/4-line `<p>`, one `indent` attr per stanza | to be confirmed | normalise `indent="1"` to `rend="indent"` and keep `n=` |

Find-strings: the stanza's first line and the preceding line, with whatever whitespace the TEI has (`\n<l rend="indent"> Fremunt ergo`,
leading space). Do not rely on regex: the exact-once rule.

## C. Plate-vs-TEI letter differences (every row: needs 600 dpi + second witness)

Seen x3 means ours + cur + u0 all print the plate form. Verse line = line number within the prose (index in the TEI).

### C1. The TEI is wrong and the plate is sound (patch)

| prose, line | TEI | plate | seen |
|---|---|---|---|
| III 31 (col 1432) | `Frondis, floris, nucis, roris,` | prints `Fondis` (all three copies: printing misprint) | x3: **NO patch, crux** (moved to C2) |
| V 80/81 (1440) | `Ad paschalem nos invita` | prints `pachalem` | x3: **no patch, crux** (C2) |
| VIII 23 (1449) | `Fide, duo populi.` | `Fide tuo populi.` | ours+cur+u0 print `tuo`: patch |
| VIII ~53 (1449) | `Non hoc musto vel liquore,` | `Non hoc multo vel liquore,` | x3: patch (and the next line `Non hoc sumus digni rore` agrees) |
| X ~14 (1455) | `Tu peccatum et peccati` | `Te peccatum et peccati` | x3: patch |
| XI 49 (1459) | `Insolerter regia.` | `Insolenter regia.` | x3: patch |
| XV ~28 (1471) | `Ad summa fastigia.` | `Ab summa fastigia.` | x3: patch |
| XVIII ~1 (1479) | `Triumphale pange melos` | `Triumphante pange melos` | x3: patch |
| XIX ~21 (1482) | `Nec virorem nocuit.` | `Nec virorum nocuit.` | x3: patch |
| XX 5 (1485) | `Hostem ferum superamus` | `Hostem rerum superamus` | x3: patch |
| XX 31-32 (1486) | `Non sunt nova sacramenta` | `Non sunt nova sacramento` | x3: patch |
| XXI ~64 (1491) | `Nec nos minus triumphale` | `Nec nos minus triomphale` | x3: the plate prints *triomphale*: crux, probably C2 |
| XXII ~14 (1492) | `Fugit rete, fugit ratem:` | `Figit rete, fugit ratem:` | x3: plate misprint? read: C2 candidate |
| XXIII 10 (1495) | `Iidem saga, qui cortinae:` | `Iidem, saga qui cortinae:` | x3: the comma moves: patch if sound |
| XXIII 84-85 (1498) | `Vincla nostrae pravitatis / Solvat vestrae potestatis` | `Vincla nostrae potestatis / Solvat vestrae pravitatis` | x3: two words exchanged: patch. **The most important line-level difference found.** |
| XXV 34 (1503) | `Vaporans dulcedinum.` | `Vaporans dulcedinem.` | x3: patch |
| XXVIII ~25 (1511) | `Vocans legis transgressores` | `Vocans legis trangressores` | x3: plate misprint: C2 |
| XXX ~66 (1516) | `Quem plasmavit, homine.` | `Quam plasmavit, homine.` | x3: patch |
| XXXVI 72 (1534) | `Nostra sanat vitia.` | `Nestra`/`Nostra`: ambiguous at 200 dpi | read at 600 dpi |

### C2. The plate prints a misprint (Migne's type): no patch, crux, no `[sic:]`

`I 38 Penetra` (TEI Penetrat), `I 69 pluvit` (TEI pluvia), `IV 21 imtepuit` (lemma Intepuit), `XII 37 Jordana` (TEI Jordanis),
`XII 38 Haec qui venit` (TEI quae), `III 31 Fondis`, `V 80 pachalem`, `XX 83 Eac` (TEI Fac), `XXI triomphale`, `XXII Figit`,
`XXVIII trangressores`, and in the commentary `De seplucro` (II 34 lemma). All **seen x3**: all three copies are one printing,
so these are printing misprints, not scan faults. The first five are the ones the brief names. A `[sic:]` on any of them
needs the 600 dpi read recorded in `data/plate-reads.json` (not done: that file is not mine to write).

### C3. Punctuation and spelling the brief names

| where | TEI | plate | state |
|---|---|---|---|
| XII 4 | `Haleulia` | `Halelu ia.` (a gap, one word) | seen; XIII 72 prints `halelu ia.` too: treat as typographical; settle **RULING P2** (carry `Haleluia` or `Halelu ia` as printed) |
| IV 9 | `volubilis` | `volubilis,` comma | seen at OCR level: **needs 600 dpi**; not re-confirmed visually in this setup |
| XXIII 10 | no comma after `Iidem` | comma | seen (C1) |
| IV 21 | lemma `intepuit` | verse `imtepuit` | seen x3 |

### C4. Numerals (TEI `n=`): patch only after the plate read

`I n=45` on line 44; `XI n=43` on line 45; `XXX n=10` on line 40 (TEI typo likely); `XVI` and `XXXV` lack `n=5`/`n=30`;
`XXXVI n=65 / n=70` on lines 64 / 71. The plate's own slips (IV 30/35, V, XIV, XVII) are kept as TEI has them.
**RULING P3:** where the plate prints a numeral on the Nth line and the TEI has it elsewhere, which wins? (Plate: yes, by LS11.)

### D. Epitaphium (11328)

Read in the `bim_early-english-books-1641-1700_1855_185` copy (the only complete PL 185 I found; map **leaf = (odd col - 5) / 2**:
leaf 281 = cols 567/568, leaf 282 = cols 569/570; corners read on both). **ONE witness only for this work: second witness not found
(see SETUP.md RULING W5).**

| where | TEI | plate | state |
|---|---|---|---|
| head | `<head>Epitaphium</head>` | `S. BERNARDI EPITAPHIUM,` / `Auctore Adamo de Sancto-Victore.` (the plate prints *Adamo*, not *Adam*) | patch head; 300 dpi read of the byline |
| lines 1-6 | `Clarae sunt Valles ... Clarior exsultat spiritus ante Deum.` | the six lines stand at the FOOT of the spread 567/568 (full-width, centred, below a rule, under Baptista Mantuanus's *Carmen*); pentameters indented one level; stops as TEI (`dedit,`, `honore,`, `magis.`, `sepulcrum ;`, `Deum,`); `Clarae`, `bis`/`his` and `relligione` to confirm at 600 dpi | no difference seen at 120 dpi except possibly `his`/`bis` |
| lines 7-8 | `<pb n="0569"/>` inside line 7 | the two lines `Martyrio Magni celebrato, magnus ad ipsum / Colligitur Martyr ; par sine morte pari.` open col 569 under the running head `DESCRIPTIO MONASTERII CLARAE-VALLIS.` | **the epitaph is split by the column turn after line 6** and `pb` falls between line 6 and 7 (plate), the TEI puts it inside line 7's `<l>`: harmless for anchors, but the stanza break (couplet 4) is on col 569: keep the pb before line 7 |
| after | `<p>In manuscripto codice Aquicinctensi legitur carmen sic inscriptum:  « enerabili abbati ...` | `In manuscripto codice Aquicinctensi legitur carmen sic inscriptum : « enerabili abbati Clarae-Vallensi Bernardo, Anselmus, in laudem Clarae-Vallis, » sub hoc initio :` then, italic, `Vallis devexa, quam mons devexus opacat.` | the plate prints `« enerabili` (V dropped): carry as printed; **crux**, no `[sic:]` until read at 600 dpi on a second witness |

*Also found in the same tome (not 11328, a note for the About text):* the epitaph is reprinted with variants at a later column
(Manrique's *Annales*, `Clarus et eloquio`, `Clare sunt valles`), found in the OCR text of the same copy. It is not the Migne text of 11328 and is not
translated; it is a witness for the About text only.
