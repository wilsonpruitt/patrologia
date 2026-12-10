# FIXES-PRINT — the blind read of the R8 print-only pieces, finding by finding

Opus fixer, 2026-12-10. Source: `BLIND-PRINT-REPORT.md` (23 findings). Every change to the English was checked at the Canart /
Devreesse page image first. Negatives recounted in each sentence touched: none flipped, added or dropped (the new note 15 reports the
manuscript's negative at l. 81; it does not put one in the text).

**Renumbering:** a new Thomas note 15 (finding 16) moves old notes 15–44 to 16–45. Note numbers below are the report's (old);
the new number follows in brackets where it differs.

| # | finding | done | what / why |
|---|---|---|---|
| 1 | Ep2 §15 brine / waves (must) | applied | "set free from the brine and, *as fishers*, to deliver from passions and temptations as from the waves of life" (image p. 441, ll. 195–196). n. 28 [29] last sentence matched. |
| 2 | Ep2 §13 αὐτουργικῶς (should) | applied | "by his own working", as the shipped *Ambigua ad Thomam* 5 (image p. 439, l. 174). |
| 3 | Ep2 §17 Rom 10:10 italics (should) | applied | only *with the heart* / *with the mouth* italic (image p. 445, ll. 251–253); n. 38 [39] → "cf. Rom 10:10". Negation μὴ μόνον … ἀλλὰ καί kept. |
| 4 | Ep2 n. 21, n. 40 workshop wording (should) | applied | rewritten in the source (no "page image", no "transcription"); n. 40 [41] drops "not a misprint of a verb of corrupting". The build's `NOTE_SUBS` for these two removed. |
| 5 | Ep2 n. 40 anchor (should) | applied | marker moved to "have pierced through[^41]". |
| 6 | Ep2 n. 12 Ταύτην (consider) | applied | softened: "may pick up … or a word lost with the leaf"; the μέν promising a second citation (presumably the Irenic of §4) added to n. 12 itself rather than n. 11, so the crux is in one place. |
| 7 | Ep2 n. 8 Gregory lemma (consider) | applied | adds Maximus's own lemma at *Ambigua ad Thomam* 1 (PG 91.1033D, checked in `src/greek/maximus-confessor-ambigua/0001.md`): the omission is this letter's manuscript's. PG 36.76 check of Gregory's text stays a PRINT-PROOF item (RUN.md), not in the note. |
| 8 | Ep2 self-quotations vs shipped Ambigua (consider) | **not touched** | house decision for Wilson (listed in RUN.md, "Blind fixes"). |
| 9 | Ep2 n. 36 "coinage" (consider) | applied | "The house rendering of Maximus's term, as in the *Ambigua*, held in both places." |
| 10 | Ep2 §15 "entrusted with the ministry of the word" italics (consider) | applied | "entrusted with *the ministry of the word*" (Acts 6:4 has only the noun phrase; image p. 441, l. 200). |
| 11 | Ep2 n. 28 [29] scripture (consider) | applied | "cf. 1 Cor 5:7–8 («the unleavened bread of sincerity»); cf. Matt 5:3; cf. Matt 4:19". |
| 12 | Ep2 n. 5, n. 43 [44] (consider) | applied | n. 5 "S. cf. 2 Cor 5:7"; n. 44 "cf. Col 2:11; 3:9–10". |
| 13 | Ep2 "unfalsifiable", "unfalsely" (consider) | applied | "the most truthful character of both"; "thou walkest without falsehood" (α-privative kept as "without"). |
| 14 | Ep2 §3 "God-imitating" (consider) | applied | "thy self-emptying to the utmost, imitating God" (glossary §IV; κατ᾽ ἄκραν stays with the self-emptying). |
| 15 | Ep2 §18 εὖγε (consider) | applied | "But well, head precious to me:" (approval / assent, not an exhortation; image p. 445, l. 255). |
| 16 | Ep2 l. 81 editor's corrections (consider) | applied (a); (b) left | (a) new T note 15 at "storing it away": the edition's text is the editor's correction; the manuscript has a different reading, with a negative (Canart p. 433, apparatus to l. 81). A reported fact, no Greek, per the 2026-12-08 ruling. (b) ll. 165–166: same sense, the report itself says not needed. |
| 17 | Ep2 n. 32 [33] manuscripts (consider) | applied | "Here the main manuscript breaks off; §§17–18 survive only in an excerpting manuscript." |
| 18 | Ep2 n. 23 anchor (consider) | applied | moved to "making deficiencies[^23]". |
| 19 | transcription query 5 (consider) | withdrawn | marked withdrawn in the queries list of `print/ep2-thomas.en.md`; greek.txt unchanged. |
| 20 | Ep8 n. 8 page (should) | applied | "pp. 34–35 n. 3" (the Easter dating is on p. 35, image pdf-12). |
| 21 | Ep8 n. 18 + the join (should) | applied | n. 18 now: "Devreesse's text stops with points after «all those with you»; Migne's continues the greeting as printed here, from «asking»." No file names, no typesetting instruction; the build's `NOTE_SUBS` for it removed. The build already splices: the new matter ends at "as great as never yet", the ending's own greeting is dropped, Migne's greeting prints once. **Checked in the rebuilt PDF text: the 14-word greeting prints once, whole, with n. 18 after «all those with you;».** |
| 22 | Ep8 n. 4 *Doctrina Jacobi* locator (consider) | declined | no text of the *Doctrina Jacobi* on disk to verify a section number; not hunted (finish-before-starting). The note already says the identification is an inference. Left for the proof list. |
| 23 | Ep8 "modes devised for righteousness" (consider) | applied | "the ways devised for righteousness": the ethical τρόπος (glossary: mode technical · manner ethical); "manners" in the plural reads as etiquette in English, so "ways". |

**Build:** `~/wroot-press/maximus-confessor/build/vol1rev.py` reads these files directly; only `NOTE_SUBS` changed (three entries
removed). Rebuilt revised Vol. I: 388 pp, spine 0.97 in (unchanged), all gates green, epubcheck 0/0.
