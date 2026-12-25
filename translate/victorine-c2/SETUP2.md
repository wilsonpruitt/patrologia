# SETUP2 - second setup pass, idno 11091 (Summa sententiarum), cols 81-174A

2026-12-25, Sonnet. Control: b54 (1854), PDF page = (odd col+1)/2, `raw/scans/victorine-c2/b54/`. Binding brief: `SETUP2-BRIEF.md`. Log: `PASS-LOG.md` ("SECOND PASS"), one entry per sheet.

## Coverage
Every sheet 81/82 through 173/174 (cols 0081A-0174A) was read whole at 300 dpi in three strips per sheet, every line compared with our Latin, including italic/guillemet bounds, stops and the foot of the page. No sheet was only skimmed. Doubtful words were zoomed (4x) and checked against the reprint OCR (g05, u176, u0176; one impression, not independent votes).

## Patches (14), through `tools/pass2-patches.json` and `tools/build_patch11091_p2.py` (TEI patch rows in `data/tei-patches/11091.json` plus one exact single replacement in the chunk; chunks 0024, 0033, 0034, 0037-0042, 0046, 0048, 0051)
| col | chunk | was | now |
|---|---|---|---|
| 0094D | 24 | `boni per scientiam et experientiam mali per scientiam / tantum` | `boni per scientiam et experientiam; mali per scientiam / tantum` |
| 0115B | 33 | `eos qui occïdunt corpus tantum` | `eos qui occidunt corpus tantum` |
| 0117C | 34 | `humiliationem quia cum rationalis creatura` | `humiliationem: quia cum rationalis creatura` |
| 0127C | 37 | `Joanne baptizante venit ad cum` | `Joanne baptizante venit ad eum` |
| 0129C | 38 | `Quod nobis / auctoritate non est certum` | `Quod nobis / de auctoritate non est certum` |
| 0130C | 39 | `In istis proptia fides` | `In istis propria fides` |
| 0130C | 39 | `soli immanes sunt` | `soli immunes sunt` |
| 0135B | 40 | `datam Christi baptismum` | `datum Christi baptismum` |
| 0136B | 41 | `marre causa necessitatis` | `matre causa necessitatis` |
| 0139B | 42 | `per excellentiam dicitur` / eucharistia` | `per excellentiam dicitur / eucharistia` |
| 0149D | 46 | `id est / de dolere et non tunc` | `id est / de praeteritis dolere et non tunc` |
| 0154D | 48 | `hanc retinguet homo` | `hanc relinquet homo` |
| 0162D | 51 | `et earam corruptores` | `et earum corruptores` |
| 0162D | 51 | `sunt rectae tamen` | `sunt tectae tamen` |

Reasons for each are in `tools/pass2-patches.json` (`why`). The first pass's two patches were re-looked and stand: 0157D *Aliae*->*filiae* (see PASS-LOG p157/158) and 0167B *angere*->*augere* (4x zoom: letter partly struck by a reader's pencil stroke, u-shaped; reprints 'au-gere'; sense).

## Flags added (flag only, plate prints the fault; FLAGS.tsv F708-F740 and the stint files)
Printed faults and run-ons not patched, e.g. 0110B 'iris qui oderunt me' (crux), 0118C 'intervella', 0122D 'testimoninm', 0128C 'institututum', 0155A 'propriam' (no uxorem), 0156B 'notris', 0167A 'nex', 0169D 'sea', the locators exchanged at 0119C, the 0147A locator '(Jacob. VIII)', 0135C 'considera ti'. Full list in the FLAGS files (rows marked "PASS2 NEW FLAG").

## Flags viewed
All 295 unviewed flags in cols 81-174A were viewed at the plate (all "plate = TEI" except F247 printed, F456 and F493 patched). 112 of the original 407 unviewed flags lie in cols 41-80 (first pass range) and were not in this brief; they stay OPEN-NOT-VIEWED.

## Foot notes, asterisks, al.
None additional. The two known (`*` 0073A, `2` 0141C) stand; the 0141C key and note were checked on the plate. Mid-page tractate heads (137/138, 153/154) checked: no note there.

## Not done
- No re-chunk, no translation, no stamping, no commit/push/deploy, no paid API.
- Cols 41-80 not re-read (first pass compared them line by line).
- 112 flags in cols 41-80 still unviewed.
- Where b54 and every reprint print the same fault (one impression) the fault is flagged, not patched (cruxes).
- Reader's pencil/ink marks in the b54 copy are not Migne's and were ignored.
