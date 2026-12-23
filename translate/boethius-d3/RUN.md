# D3 7748 *De musica* (PL 63.1167C–1300B, 34,158 words): run record. THE LAST BOETHIUS WORK
Wilson 2026-12-23: "yes on all" (≈6M, Opus; rulings A inline signs as tracings, B the two sign tables as tracings with names as text). Brief `data/briefs/BOETHIUS-D3-BRIEF.md`. One stint at a time; the orchestrator
commits. Ends at a LOCAL build with a DRAFT About; deploy gets its own OK. ⛔ If setup (1a + 1b) passes 2M, stop and tell Wilson.

## Machinery (orchestrator, 2026-12-23; pages and verify results of 7746, 7764, 9180, 9185, 11514 identical before and after; trial on 7748 end to end, then deleted)
- **`[sg: s01]`**: a musical sign printed in a sentence. `data/plate-figures/7748.signs.tsv` (same eight columns as a figure tsv; bbox in pixels at **1200 dpi**; `caption_la` = what the text calls the sign, used as its tooltip) →
  `python3 scripts/trace-figure.py 7748 --all --signs --scan <pdf>` → `7748/s01.svg`. **It enters the Latin by TEI patch**, replacing our blank (`tau jacens  . Hypate` → `tau jacens [sg: s01]. Hypate`). The English carries the same ids in the same order
  (verify 9d). Preflight 6b checks every row is in the Latin, traced and beside the page.
- **Lettered notes:** layer `vl`, key a letter or `†`, written parenthesised in `anchor_words` (`incohaerentes (c) feriant`), rendered "Glareanus". A bare reading (*Ferient. Est non legitur.*) is **Latin-only** (Wilson's 2026-09-17 ruling for Floss: readings
  stay in the Latin column); a note that is a SENTENCE takes layer `vl-prose` and an English `[nt:]`. A reading that changes the sense gets a crux.
- Order: patches → `chunk-work.mjs` (injects notes, then figures) → `mark-sentences.mjs`, ONCE.
- ⚠ The chunker turns the TEI's `<note>(Pinxissem …)</note>` (1220B) into an `[n:]`: it is Glareanus's added text, keyed *f*. Patch the tag away so it stands as text and note *f* can attach.

## Stints
| stint | chunks | words | markers | notes |
|---|---|---|---|---|
| 1a | setup, 1167C–1222 (Bks I–II) | – | – | 28 pages, both printings: 183 notes (182 `vl`, 1 `vl-prose`; the orchestrator's own count agrees on every page), f01–f72 (27 tables, 45 diagrams), 238 table numbers checked, misprints marked 1200D ×2, 1203A, 1203B, 1208C (tables), 1222D, 1214B (diagrams); 87 patches (P1–P36, Split 1–51); base = 208 confirmed; Spartan decree = our TEI but one comma; §0 for all five books; ≈545K |
| 1b | setup, 1223–1300 (Bks III–V) + chunk, stamp | – | – | 39 pages, both printings: 204 more notes (one, 1223C *c*, found by the orchestrator's count and placed by hand; 387 in all, 383 `vl` + 4 `vl-prose`, + 5 keyed inside diagrams), f73–f151 (13 tables, 66 diagrams; 151 in all), s01–s33; 533 table numbers checked, 30 marked misprints; 202 patches; 35 chunks, 35,058 words, stamped once; regeneration 35/35 identical; sign list 1253 a tracing with names as text; page-wide monochord tables turned (strings in rows); ≈638K |
| 2 | 0000–0002 (1167C–1174C, I.1–4) | 2,677 | none (ruled `[ed:]` after the Spartan decree) | 4 pages on 208 + witness; 23 notes re-read; decree read and Englished, *ἔνδεκα* for *ἔνδικα* crux; I.4's ratios all right, two turned about in both printings; no patch (next P122); 15 glossary rows; ≈319K |
| 3 | 0003–0004 (1174D–1183A, I.5–18) | 2,412 | cj 1177C *Hunc*→*Nunc*; 1178D *sed*→*cum*; 1182D *contineri*→*continere*; 1182D *dubium*→*dudum* (Glareanus's margin); all both printings | 6 pages on 208 + witness; 19 notes; every hammer pair and sum worked; f01–f11 right; no patch (next P122); 17 glossary rows; ≈337K |
| 4 | 0005–0007 (1183A–1196D, I.19–II.2) | 3,388 | cj 1183B *credulitatis*→*credulitas*, 1188D *diatonum*→*ditonum*, 1192D *sui*→*qui*, 1195A *proportiones*→*proportionem* (all four Glareanus's margin), 1193D *generis*→*generibus*; 1185D *parhypate*→*hyperhypate* ×2 (orchestrator: the text's own account) ; all both printings | 7 pages on 208 + witness; 39 notes; f12–f25 right, f19's inner order and f13's Mercury strings wrong as printed: crux; the two planet orders consistent; 28 strings right; P122 comma 1190B pending; 17 glossary rows; ≈387K |
| 5 | 0008–0010 (1196D–1206C, II.3–14) | 3,003 | cj 1199B *Continuum*→*Continui* (both printings; does not construe) | 6 pages on 208 + witness; 31 notes; every number of the prose right in the base; II.9 worked pair by pair; f26–f44 right; no patch (next P123); 13 glossary rows; ≈410K |
| 6 | 0011–0013 (1206D–1218B, II.15–26) | 3,380 | cj 1207A *in aequalitate*, 1211A *uni binarius*, 1214D *in continua* (granted); 1207B *primo*→*primus*, 1208A *Tertio*→*Tertius* (Glareanus's margin); all both printings | 7 pages on 208 + witness; 60 notes; every precept worked; each *per impossibile* worked to its end; f45–f62 right; no patch (next P123); 14 glossary rows; ≈314K |
| 7 | 0014–0016 (1218B–1232D, II.27–III.8, end of Book II) | 3,337 | cj 1223D *insuperparticulari*→*in superparticulari*; 1224C *tonum*→*totum*; 1228D *C atque B*→*C atque D*; all both printings | 8 pages on 208 + witness; 28 notes; every number to six figures right in the base, seven wrong in pl063; order apotome > 17:16 > half > 18:17 > 19:18 > semitone checked; f63–f84 right; P123 head III.4 *á* pending; 14 glossary rows |

Setup 1a + 1b ≈ 1.18M, under the 2M stop. Stint table: 2 = 0000–0002 · 3 = 0003–0004 · 4 = 0005–0007 · 5 = 0008–0010 · 6 = 0011–0013 · 7 = 0014–0016 · 8 = 0017–0019 · 9 = 0020–0022 · 10 = 0023–0025 · 11 = 0026–0028 · 12 = 0029–0031 · 13 = 0032–0034.

## Orchestrator rulings
- 2026-12-23 D2's rulings (`translate/boethius-d2/RUN.md`) carry over entire: *thou*; crux-only for a real word that reads oddly; `[cj:]` when the sentence does not construe, when the sense is reversed by effect, or when the text's own sum disproves a number; a sentence cut by a
  printed stop reads as one in English; `(read N)` in captions, `[read N]` marks in tables.
- 2026-12-23 **Spartan decree** (1169D–1170A): the Greek stands verbatim in both columns; in the English it is followed by our own English of it in `[ed: …]`, opening "In English:", since Boethius gives no Latin version. Literal, from the Greek as printed (its *-ρ* for *-ς* explained in a crux).
- 2026-12-23 `[cj:]` GRANTED, for the stints to fire after seeing the page: 1207A *inaequalitate*→*in aequalitate* and 1214D *incontinua*→*in continua* (sense reversed); 1211A *unibinarius*→*uni binarius*, 1193D *generis*, 1178D missing *cum* (do not construe).
- 2026-12-23 1220B *f* is `vl-prose`: CONFIRMED. Column marks printed only in pl063 (1189D, 1190D, 1197C, 1198C): supplied, CONFIRMED.
- 2026-12-23 Wrong WORDS in diagrams (f02 *epitrita*, f31 *tonus*, f69 *secupla*, f14 *Ortochordum*): caption as printed, crux only; the English translates what is printed.
- 2026-12-23 **1255D / 1256D, two lines set in the wrong column** (*totius chordae modus … dupla ab* belongs after *Sitque*, both printings): translated in the printed order, with an `[ed:]` at each place saying where the words belong, and a crux.
- 2026-12-23 `[cj:]` GRANTED for numbers the text disproves in both printings, each to be re-worked and seen by its stint: 1240D 249½→240½; 1244A 531451→531441, 590049→59049; 1244B 900→9; 1245A 70153→7153; 1248C 6 ad 6→4 ad 6; 1264B 414→4104; 1266A 6164→6144; 1267A 5888→5988; 1267B
  6154→6144; 1274B 2829→2916 and 2916→2994; 1296C 32→30; 1298B 1762→1792, 257→256. And for letters and divisions: 1236A I D→L D, 1243B F→E, 1276C A B→A H, 1284C *r*→Γ, 1285B C K→E K, 1294B H K→H R, 1283D *gravioris*→*gravior is*, 1289C and 1292D *insuper particulari(bus)*→*in superparticulari(bus)*.
- 2026-12-23 CONFIRMED: the three notes found only in pl063; 1229D and 1230D placed by position; `vl-prose` for 1248B *e*, 1250D *c*.
- 2026-12-23 *Hunc*, *contineri*, *dubium* `[cj:]` STAND. 1178A *haec sonorum chorda* (*concordia* wanted): crux only, it construes. 1181D *Quod … integrum sit*: read as a question, crux, no marker.
- 2026-12-23 British spelling (-our, -ize) throughout.
- 2026-12-23 A STRING NAME (or interval, or letter) that the text's own account disproves in both printings is treated as a disproved number: `[cj:]` (1185D). 1188D *ditonum* STANDS.
- 2026-12-23 Reading list of STINT.md cut from stint 7 on (each stint was reading both cruces files whole, ≈345K characters): glossary, conventions and own range only. The collation and checking are unchanged.
- 2026-12-23 1207B *primus*, 1208A *Tertius*: STAND. 1211B *ei simplicitate* (*et*): crux only.
- 2026-12-23 1223D, 1224C, 1228D: STAND. 1228C *besse … intendo*: crux only (no clear word to read instead).
