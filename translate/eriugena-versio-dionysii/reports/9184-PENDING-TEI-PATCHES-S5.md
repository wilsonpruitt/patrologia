# 9184: TEI patches proposed by stint S5 (cols 1111–1128D), E11

Proposed only. S5 did not touch `data/*` or the TEI. The English follows the plate in every case below. Each case has a line in `src/english/9184/cruces-S5.md`.

| col | our TEI (chunk) | plate (archive n-leaf) | second witness | proposal |
|---|---|---|---|---|
| 1111C | *In animum splendor …* (0025, epigram, first word) | **An** animum (n594) | Google PA1111: **An** animum (word-level, 575 px) | patch In → An. One letter; the coordinator may HOLD under the PL 122 single-letter caution. Both copies agree. |
| 1124D | *partes universati consonas* (0028, Hierotheus) | *partes uni-\|versali consonas* (n600, hyphen at the line end) | not fetched | patch universati → universali. Our TEI's *universati* is a non-word. The plate's *universali* construes ("consonant with the universal"). |
| 1111–1112C | capitula table (0025): IX stands at the head of the right column before IV, and its tail (*statu, motu, aequalitate*) is cut off into the X–XIII paragraph after a stray `[1111]` | n594: left column I, II, III; right column IV, V, VI, VII, VIII, IX (*De magno, parvo, eodem, altero, simili, dissimili, statu, motu, aequalitate.*), X, XI, XII, XIII | n/a | Reorder the list to the plate order and close up IX. The English already follows the plate order. Column anchors are kept in the chunk's order (1111, 1111C, 1112C, 1111, 1113) by putting the second `[1111]` inside the IX line. Re-chunking from a patched TEI will move that anchor. Coordinator's call. |

Not patches (recorded so nobody "fixes" them):
- 1118B *continens custos. et pascens*: the point is printed. Carried as printed (Pattern 8).
- 1119A *per omnem nobis. Theologiam*: the point and the capital are printed. Carried as printed.
- 1121B *introducta Est autem*: no point is printed. Carried as printed.
- Floss's NOTAE locator slips (*Math. XXVII* at 1115C for the Transfiguration, read XVII; *I Cor. XIX* at 1118A, read X; *III Reg. X* at 1118A, presumably XIX, Elijah's breeze): these are printed. They are carried as printed in `[fn:]` and in the English `[nt:]`, with cruces. They are not TEI matters (the TEI has no NOTAE).

Also noted, not ours to patch (`src/greek/dionysius-de-divinis-nominibus/`, outside the stint):
- 0005 (PG 3.684A): src has `παρἔργου`. The plate prints `παρ-|έργου` across a line break. This is the hyphen class, and the src form is a Kraken artefact.
- 0004 (PG 3.648A): src has `Θεολογικὰς` (capital). The plate prints `θεολογικὰς`, lower case.
