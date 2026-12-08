# 9183 Eriugena E6, second-witness reads, Google Books Princeton YkVOAAAAYAAJ (2026-12-08)

Method: `books?id=YkVOAAAAYAAJ&pg=PA<col>&jscmd=click3` for the signed zoom=3 src, then the image fetch with cookie jar, UA and Referer, per PL122-WITNESSES.md. All four fetches succeeded (575 px wide, the known ceiling; no refusals). Corner numbers read on each page: 1193/1194, 1195/1196, 1197/1198, 1201/1202 (running heads VERSIO AMBIGUORUM S. MAXIMI / JOANNIS SCOTI). Crops (4x to 10x upsampled, so no extra information beyond 575 px) in `raw/eriugena-versio-ambiguorum/google/`.

| # | Site | Google prints | Confidence | Crop | Verdict |
|---|---|---|---|---|---|
| 1 | 1194C | *sanctissimo atque beatissimo archiepiscopo Cyzici* (-o) | high | PA1193.png (full page); PA1193-1194C-crop.png | CONFIRMED (both witnesses: archive + Google) |
| 2a | 1196A last καταφατικὴ | Greek set too small and soft at 575 px; the iota in the last form (line "…quod κατα?ατικὴ affirmat", col. 1196 first band) cannot be resolved. The three forms look alike. | none | PA1195-1196A-last-crop.png | UNSETTLED |
| 2b | n636 note c | *Ex more Graecorum: pro ?obis.* First letter is faint and broken; reads as v or n, slightly more v-like, not decidable. | low | PA1195-noteC-crop.png | UNSETTLED |
| 3 | 1198B | *eam quidem in caritatem, **eum** vero in gaudium* (clear u, v-shaped second word) | high | PA1197-1198B-crop.png | CONFIRMED (both witnesses: archive + Google) |
| 4 | 1201A | *minus Christus. Moyses quidem. Ne gustet ex ligno,* with a single baseline point after *quidem*, no upper dot, no colon | medium-high (one dot clearly; 575 px, but colon dots would show as two) | PA1201-1201A-crop.png | CONTRADICTED (Google prints the point; the archive plate's colon is not matched. Agrees with the TEI `quidem.`) |

Notes
- Site 4: the archive-plate colon is the reading the patch proposes (Find `quidem.` -> Replace `quidem:`). Google supports the TEI, and PG 91 prints a colon. So the three witnesses split; do NOT patch to colon on the archive alone. Suggest a re-look at the archive n-leaf (1-bit JBIG2 can fuse a point with a stray speck) before deciding; this is a punctuation point, so per PL122-WITNESSES.md Google is word-level, and a point is the sort of thing it can license only with care. Treat as a crux entry (press variant), not a `[sic:]`.
- Sites 1 and 3: letter-level, both clean at the line, consistent with the archive plate and the PG 91 printing; sound enough to patch.
- Site 2: the Google page cannot settle either; the 1196A iota stays on PG 91's *καταφατικὴ* (the crux's existing rule). Note c: keep as "pro ?obis" recorded, do not guess. The sibling Google copies (AXTYAAAAMAAJ, L77UAAAAMAAJ) were not tried, being outside the brief.
