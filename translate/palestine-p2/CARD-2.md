# CARD, second part: how the later stints work (after the pilot). Where it differs from CARD.md, this one holds
**Read:** CARD.md, this, GLOSSARY.md, `ap-003.en.md` (style anchor; `ap-003.ocr.tsv` for the table's shape), then your chunks. Not the Hesychius files.
## Made ready for you (n = your chunk)
| what | where |
|---|---|
| Greek, line by line (a line marked `~` instead of a bar is probably a ghost or a Latin heading; look, do not copy) | `read/ap-n.gr.md` |
| Latin of the same pages, only when needed | `read/ap-n.la.md` |
| **Scripture places found by machine** in the Greek Bible (from line, to line, verse, words matched) | `read/ap-n.places.tsv` |
| Page crops: Greek column upper and lower half, page foot | `raw/kraken/antiochus-pandectes/crops/p-NNNN-a.png`, `-b.png`, `-foot.png` |
- Open every crop of your pages once: a, b and foot. A lost line can stand at the end of `-b` or the start of `-foot`. If a crop cuts something off, cut your own from `K/pages/`.
- **places.tsv**: a strong match (6 words or more, or most of the verse) is as good as a Bible opened. Short matches are often chance: judge. Several candidates (parallels in the Gospels, Kings and Chronicles): take the one whose wording fits, or Migne's if it fits as well. What the machine does not find (free quotation, garbled Greek) you place from knowledge; where you are not sure, say "compare". Its numbering is Swete's for the Greek Old Testament: in Sirach 30-36, Proverbs and Jeremiah it can differ from the usual one; Migne's number helps to decide. Note form as in the glossary ("Migne prints ..." only where his number is really another place).
- **Second copy** (`raw/pg-alt/089--patrologicursus105migngoog.pdf`, page in ALT-PAGES.tsv): open it for the even pages 742 768 776 816 832 838 844 848 852 860 864 882 884 890 904 912 914 916 924 928, where it is clearer, and elsewhere only for a line end you cannot read. Its machine text: `raw/kraken/antiochus-alt/text/p-<alt page>.txt`, one line per line. Difficult in both: 746 748 770 774 776 788 792 796 800 808 816 858 890 892 894 920; 908 has no second copy. A source verse helps to read a line end, but he often quotes with small changes: read what is there.
- **OCR table**: only rows where a WORD differs (letters, a breathing or iota that changes the word, lost or fused words, Migne's misprints, unread ends). No rows for band letters, note letters, ghost lines, headings or bare accents.
- Never "correct" Migne's Greek to the Bible silently: either translate what is printed with a T note, or follow the needed reading with a T note.
## Glossary
You run beside other stints. Do not edit GLOSSARY.md: put new terms in `REPORT-<stint>.md` under "Terms" (Greek, English, why), only those another stint is likely to meet. The coordinator merges them.
## Report: short
Per chunk: Greek words, English words, notes, OCR rows, ends unread. Terms. Doubts for the coordinator. Up to three passages worth quoting, with columns. Anything about persons, places, events, Jerusalem, monastic life. Borrowings only if certain (from memory, unverified).
**Budget about 0.25M for three chunks.** Final message at most 12 lines.
