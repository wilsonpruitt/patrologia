# RUN: Eriugena queue E9, *De divisione naturae* / *Periphyseon* (text 9177, work 4153), PL 122.441–1022D, 213,674 words
Opened 2026-12-23 (Opus coordinator). Wilson: "Let's do Periphyseon as well" = go for the SETUP on Opus, ≈1M tokens. **The translation run has NO go yet:**
it needs the setup's price and "which model, and go". Last work of the Eriugena web queue.
E9 is Eriugena's own Latin (class A, as E3/E5/E7). English exists (Sheldon-Williams rev. O'Meara; Uhlfelder in part), copyrighted:
never consulted, quoted or echoed. Badge "New English translation".
## Setup: Opus agent, brief `data/briefs/E9-SETUP-BRIEF.md`
## Setup DONE 2026-12-23 (Opus, 0.53M measured) — `SETUP.md`, GLOSSARY, CENSUS, PAGE-MAP (⚠ leaf offset shifts from col 473; 6 leaves missing from the archive scan, read on Google Princeton), CHUNKS, STINTS; stint brief `data/briefs/E9-STINT-BRIEF.md`
Price (estimate): 27M expected, 20–38M; Books I 3.9 · II 4.3 · III 5.8 · IV 5.6 · V 7.6M. ≈6,000 Floss notes to recover.
### Coordinator rulings (2026-12-23)
- GLOSSARY § F: 1, 2, 4, 5, 6, 7 as proposed. F3 *rationabilis/rationalis*: E7's pair provisionally; coordinator reads five sites before round 1 harmonise.
- Gale's text at 917–918, 931–933: translate the printed text; alternatives of a sentence or more = `vl-prose` with English `[nt:]`; say so in the About.
- Before Book I: make `chunk-work.mjs` break at Book heads (chunks 0030, 0152), re-chunk, regenerate CHUNKS/STINTS; every speaker turn its own paragraph if Wilson agrees.
- The six leaves seen only on the Google copy: no single-letter claims there.
### ✅ Wilson 2026-12-23, "Yes approve all": GO Opus Book I (≈3.9M), ends at a LOCAL build (deploy = own OK). One page per Book, shipped as done; every speaker
turn its own paragraph; "Master" / "Disciple"; title *Periphyseon: On the Division of Nature*; thou; "theophany"; the four divisions as plain clauses.
Books II–V: re-price from Book I's measured burn, then their own go.

## Scripts DONE (coordinator, 2026-12-23): the five Books are pieces 90011–90015 (`data/pl-pieces.json`, new `cut: "div"`; verbatim Book slice, `speakers` splits every turn; patches in `data/tei-patches/9001N.json`)
Book I = **90011** (31 chunks, 330 marks). ⚠ 9177 itself is no longer chunked (`src/latin/9177` removed); setup's CHUNKS/STINTS are superseded for chunk numbers. 90012–90015 chunk when their Book opens.
Turn counts equal the setup's (Book I 183 / 185, with M. 0494A, 0512B and D. 0494A). Title block in chunk 0000 is a PLACEHOLDER until the sweep reads n256.
## Book I letter sweep (Sonnet), brief `data/briefs/E9-SWEEP-BRIEF.md`: ✅ DONE (0.30M + readers not metered): 29 letter/punctuation patches + title block, all applied (33 in `90011.json`); 170 `?` rows (40 never looked at) go to the stints as `SETTLE-S0N.tsv`
## Book I round 1: stints S01–S03 (Opus) RUNNING; then harmonise, S04–S05, harmonise, merge, blind read, build
