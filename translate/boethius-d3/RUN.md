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

## Orchestrator rulings
- 2026-12-23 D2's rulings (`translate/boethius-d2/RUN.md`) carry over entire: *thou*; crux-only for a real word that reads oddly; `[cj:]` when the sentence does not construe, when the sense is reversed by effect, or when the text's own sum disproves a number; a sentence cut by a
  printed stop reads as one in English; `(read N)` in captions, `[read N]` marks in tables.
- 2026-12-23 **Spartan decree** (1169D–1170A): the Greek stands verbatim in both columns; in the English it is followed by our own English of it in `[ed: …]`, opening "In English:", since Boethius gives no Latin version. Literal, from the Greek as printed (its *-ρ* for *-ς* explained in a crux).
- 2026-12-23 `[cj:]` GRANTED, for the stints to fire after seeing the page: 1207A *inaequalitate*→*in aequalitate* and 1214D *incontinua*→*in continua* (sense reversed); 1211A *unibinarius*→*uni binarius*, 1193D *generis*, 1178D missing *cum* (do not construe).
- 2026-12-23 1220B *f* is `vl-prose`: CONFIRMED. Column marks printed only in pl063 (1189D, 1190D, 1197C, 1198C): supplied, CONFIRMED.
- 2026-12-23 Wrong WORDS in diagrams (f02 *epitrita*, f31 *tonus*, f69 *secupla*, f14 *Ortochordum*): caption as printed, crux only; the English translates what is printed.
