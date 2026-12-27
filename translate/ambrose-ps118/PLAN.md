# PLAN: 6966, Ambrose, *Expositio in psalmum David CXVIII* (PL 15.1197A-1526A), work 411
**Ruling (Wilson, 2026-12-27): one translation serves the printed book and Migne.** The English is DERIVED from the Wroot Press edition of CSEL 62 (`~/wroot-press-backups/press/ambrose-psalm-118/vol1/*.md`, corrected December 2026), adjusted wherever Migne's Latin differs. It is not translated afresh. ⏸ QUEUED by Wilson 2026-12-27 (`translate/AMBROSE-QUEUE.md`); model + go not yet given.

## Measured 2026-12-27
- Same structure: prologue + 22 sermons, the same section numbers throughout. (A few TEI section heads are fused or lost: sermons 5, 6, 17, 19, 20; prologue 2.)
- 116,151 words in PL. `variants.json`: 3,157 places differ after most spelling is folded (some spelling is still in it), against Petschenig. Nearly all are one word; 24 run to five words or more. Many are scan or typing faults on one side or the other: the plate decides.
- Trial chunking: 112 chunks, validation OK, 1,290 column marks, 1,801 scripture notes. Removed again; chunk after the patches and notes are in.
- **Foot-of-page notes: a full layer (the Maurists' letter-keyed notes on manuscripts, Greek, sense), absent from our TEI.** 508 counted in the 1866 OCR numbering by script, which is a floor; five on the page viewed (1299/1300). Prose, so each takes Latin + English.

## Witnesses (`raw/scans/`)
- **`pl015-1845.pdf`** (archive `patrologiaecurs136migngoog`) = the printing our TEI and column numbers follow. Corner numbers read on pp. 9-60 and 173. **PDF page = (left column - 1175)/2 for cols 1193-1238; (left column - 1179)/2 from col. 1243** (checked to 1300, and at 1525 = p. 173).
- ⚠ **Cols 1239-1242 are missing from that scan** (p. 31 = 1237/38, p. 32 = 1243/44). Use the 1866 printing, or Google Books `lTERAAAAYAAJ`.
- **`pl015-1866.pdf` + `.txt`** (`patrologiaecurs14unkngoog`): a RESET printing, columns 1261-1604, notes numbered (1)-(99). A second witness and an OCR base for the notes; never cite its columns.
- The Admonitio (Maurist preface, cols 1193-1196) is not in the TEI.

## Rules special to this work
1. The English follows MIGNE's Latin. Where PL and CSEL agree, keep the book's English word for word. Where they differ, translate PL.
2. A place where the sense changes gets a crux naming the critical reading (Petschenig 1913). Zelzer 1999 is in copyright: never quoted or named as the source of a reading we did not find elsewhere.
3. The book's footnotes do not come over. Scripture references are Migne's inline ones; notes are the Maurists'.
4. An error found in the shared English is fixed in BOTH homes: log it in `BACKPORT.md` here.
5. Both pages say which Latin they follow, and link to each other. ⚠ `reference_one-translation-one-home` normally forbids a second copy: this is allowed only as a text following a different Latin.
6. Badge "New English translation". The triage note on 411 (NPNF2-10 contains it) is wrong: that volume does not include the work.

## Run (every page, every note, once)
| step | basis | estimate |
|---|---|---|
| Setup: 165 sheets against the TEI, patches, all notes recovered | C3: 70 sheets, 0.84M | 2.2M |
| Derive 112 chunks: book English placed, columns set, variants worked, notes translated | about half C3's rate per chunk | 3.9M |
| Harmonise | C3 0.59M for 49 chunks; vocabulary already settled | 0.5M |
| Two blind reads against the Latin | C3 0.61M for 55,686 words | 1.2M |
| **Total** | | **about 8M; stop line 9M** |

A fresh translation at C3's rate would be about 10M before the notes. First derive the prologue and Sermon I alone: they set the true rate; report if it breaks the estimate.
Ends at a local build, then one ask: About text, deploy, push, "ours".
