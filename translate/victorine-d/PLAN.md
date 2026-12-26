# PLAN: tier D, the works Migne prints as doubtful Hugh (11068, 11052, 11093)
Written 2026-12-26 (Opus). **Not a go.** Counts are from `survey.py` in this folder (Latin words without notes, so slightly below the catalogue's). Costs are projections from C1-C5: 88-115K tokens per 1,000 words.

## 1. What they are
| | Piece | PL | words | whose | est. tokens |
|---|---|---|---|---|---|
| D1 | 11068 *De modo dicendi et meditandi* | 176.877-880D | 1,428 | an unknown compiler, from Hugh | 0.2-0.3M |
| D2a | 11052, *Allegories on the Old Testament* I-IX and *on the New* I-IV (John, Matthew, Mark, Luke) | 175.635-828 | 73,200 | **Richard of St Victor**: *Liber exceptionum*, part two | 6.4-8.4M |
| D2b | 11052, New Testament V-VIII (John again, Romans, 1-2 Corinthians) | 175.828-924A | 39,600 | unknown; Migne himself heads the John "not Hugh's, nor even the compiler's" | 3.5-4.6M |
| D3a | 11093 *Miscellanea* I-II | 177.469C-634 | 64,500 | largely **Hugh** | 5.7-7.4M |
| D3b | 11093 *Miscellanea* III-VII | 177.634-900C | 100,300 | many hands | 8.8-11.5M |
| **D** | | | **279,000** | | **24.6-32.2M** |
| D0 | 11101 *Excerptiones*, printed among the uncertain, **not in the queue until now** | 177.191-285 | 32,200 | **Richard**: *Liber exceptionum*, part one | 2.8-3.7M |

## 2. What the survey found (every piece against all 5,276 PL files, runs of 8 or more words)
1. **Very little is already ours.** Word for word in a live work: D1 716 of 1,428; D2 7,497 of 112,815 (7%); D3 7,666 of 164,821 (5%). The two collections share almost nothing with each other. So the shared text saves little: about 5% of the reading, none of the checking. My guess before the survey, that it would cut the cost a good deal, was wrong.
2. **D1 is a mosaic:** at least half is from the *Didascalicon* (11087, 506 words) and the *Homilies on Ecclesiastes* (11065, 210); its last chapter rests on Augustine's *De doctrina Christiana* (197).
3. **D2 books of Kings are the most borrowed:** Raban, Angelomus, Claudius, Gregory through Paterius. About a quarter of D2 stands in some other PL file. Their Latin helps where our print is broken.
4. **D2a shares 5,828 words with the *Sermones centum* (11103, 123K words, "Auctor incertus"),** which modern study also gives to Richard. Not proposed here; noted.
5. **D3 divides where the scholars divide it.** Werner of St Blasien (10602) copies 3,706 words from Book I and 1,398 from Book II, and next to nothing after. The pseudo-Bernardine *Sententiae* (11309, PL 184) turn up only from Book IV on.
6. D3 has 917 heads over 165K words: short pieces, few of them connected. Several only point to letters printed elsewhere ("see above among Hugh's letters"): our live *Letters* get a link.

## 3. Attribution: what I have and how
- *Liber exceptionum* = Richard, and its division over PL 177.191-284 and 175.633-924: Bodleian *Medieval Manuscripts* (work_4328) and J. Châtillon's edition (1958), **both seen only through a search summary**; the catalogue page itself did not open to me. It puts all of 175.751-924 under Richard, where Migne's own head excludes the second John. Setup settles whether V-VIII belong to Richard's work before a byline is written. **SETTLED 2026-12-26 by the author's own prologue (PL 177.191, seen by the coordinator): part two has fourteen books, nine on the Old Testament, a tenth of *sermones diversos*, and four on the New. So V-VIII are not his, and the tenth book must be looked for among the *Sermones centum* (11103).**
- *Miscellanea*: genuine pieces concentrated in Books I-II (same kind of source; Goy 1976 pp. 452-7 cited there). One source gives those Books as 469-588; in Migne that is Book I alone.
- *De modo*: compiler from Hugh's school (Camargo), or thirteenth century (a Spanish study). Unsettled; the page will say "compiled from Hugh".
- No English translation turned up for D1. For the rest I did not search. All badges stay "New English translation".

## 4. How it is published
`data/pl-pieces.json` already lets one Migne file ship as several works (Eriugena's five books). So:
- **D0 + D2a: Richard, *The Book of Selections*** (*Liber exceptionum*), two linked pages, one per part.
- D2b: its own page, "Author unknown".
- D3a and D3b: two pages. D3b says plainly that the hands are many; where a piece is known to be someone's, a note says whose.

## 5. Order
1. **D1**, small, and it shows how the shared-text rule works on a mosaic.
2. **D0 + D2a**, Richard. Restores a whole book to its author; the best reason to do this tier.
3. **D3a**, the Hugh half of the *Miscellanea*.
4. **D2b**, then **D3b**. The least known and the least Victorine; Wilson may prefer another queue first.

Each is its own go, its own deploy.

## 6. First run: D1 + D0 + D2a (106,800 words)
Same steps as C5: setup (chunks, every column line by line at the plate, censuses, shared-text map, `lost_lines.py`), pilot, stints, harmonising, two or three blind readers, my own reading, build. Opus; setup by Sonnet; at most three agents at once.
- **Expected 9.5-12.5M tokens. Stop line 14M.** A short report after D0 (about 4M).
- Rulings and GLOSSARY §§ A, R1-R16 hold: love / dilection / charity; *diligere* cherish. Same Latin as a live work, same English.
- **Scans:** PL 175 on disk is the 1879 reprint only. PL 177 is not on disk: two copies at archive.org (48 and 44 MB PDF; their catalogue dates are nonsense, "1836"). Setup reads the title pages to learn which printing each is, and calibrates both volumes against the corner numbers.
- Risks: names (Hebrew names with their meanings, everywhere in the *Allegories*): one table, fixed before the stints. Number symbolism: every figure checked. Part one has history and geography lists: also one table. Anti-Jewish allegory: rendered as it stands.

## 7. Decided unless Wilson says otherwise
Two pages for Richard's book · byline "Richard of Saint Victor" with a note that Migne printed it as Hugh's · title *The Book of Selections* · D2b not under Richard's name unless setup proves it.

**State 2026-12-26:** D1 (11068) and D2a (11101 + 90021) LIVE, about 12.4M against 9.5-12.5M planned: count on the upper end of the estimates below. D3a next, own go.

**D3a (90031) LIVE 2026-12-26, about 7.2M against 5.7-7.4M planned.** Left: D2b, D3b, each its own go.
