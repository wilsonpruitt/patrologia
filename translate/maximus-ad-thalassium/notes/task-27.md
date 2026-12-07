⛔⛔ READ THIS FIRST. On an earlier work two readers wrote notes for pages whose images they could not see; everything they wrote was deleted. You may write a note ONLY from an image you have actually seen on screen in this session. If a Read returns no picture («request limit», «media removed», an error, a size tag), wait, retry ONCE with a crop ≤ 1600 px wide; if that also fails, write {"page": "p-0NNN", "unread": true, "why": "..."} and go on to the next page. Never write a note from the OCR, the Latin column, the English, or what the note "should" say.

# Migne's foot-of-page apparatus: Maximus the Confessor, *Quaestiones ad Thalassium* + scholia (PG 90.243–786), pages p-0385–p-0396 (12 pages)

Read-only transcription task. Work in `~/patrologia/translate/maximus-ad-thalassium/notes/`. Images are in `img/`: for every page a whole-page thumbnail `<page>-thumb.png`
(700 px wide: use it to LOCATE every note block) and tiles `<page>-t<N>.png` (2100 px wide halves, overlapping by 200 px, of the layout model's note-block regions;
a page where the model found nothing carries its bottom band). The full 600 dpi page is `~/patrologia/raw/kraken/maximus-ad-thalassium/pages/<page>.png`. A note running across the
page continues from the left tile into the right one. **The layout model misses blocks: decide from the thumbnail, never from the tile list alone.**

**What Migne prints here.** Greek LEFT on even pages, RIGHT on odd (check each page; col = 2×page − 7 for the left column) (`column` = "greek"/"latin" accordingly). Under the columns, in small type, full width:
(1) **Scripture locators** keyed by small raised NUMBERS (e.g. `⁶⁷ Matth. xii, 40.`), numbered continuously: series `numbered`, no `en`;
(2) the editor's **Latin notes keyed by LETTERS (a), (b) …** — in this work many are long notes on Maximus's Hebrew-name etymologies (with Hebrew letters: transcribe the Hebrew exactly, right-to-left as printed) and on variants of the manuscripts (Dufrenius, Regii, Seguierani, Gisl., Sixt.): series `lettered`, transcribe exactly, `en` sentence by sentence;
(3) **asterisk notes** (*, **, ***), short Latin notes on readings or sources: series `asterisk`, exact, `en`;
(4) **numbered calls in parentheses «(9)», «(23)» in the Greek** whose note may be at the foot or nowhere on the page: record a note if there is one, else `orphanCall`.
Inside the Greek text Migne also prints **bracketed readings with sigla** («[Fr. …]», «[al. …]», «[ἄλλ. …]», «[marg. … δηλονότι]», «[fort. add. …]», «[Reg. et Fr. non habent …]», «[Gisl. …]», «[Syl. …]», «[Six. …]», «[Argent. etc. …]»):
record each one you see in the Greek column as series `bracket-inline`, its full text exactly, and in `en` whether it is a variant, a gloss («that is, …»), a supply, a deletion, an omission note or a conjecture.
**Do not name the editor in `en`** ("the editor"). Sigla are quoted as printed. BOLD numerals inside the Latin text are an older edition's page numbers, not calls.

**For every page:**
1. Look at the thumbnail first; locate every note block (foot, mid-page, or none).
2. Read every note from the tiles. If a tile is missing, clipped or too small, cut your own from the 600 dpi page into `/private/tmp/claude-501/s/917484470022/scratchpad/ap27/`
   (`python3 -c "from PIL import Image; Image.open('<page path>').crop((x0,y0,x1,y1)).save('<that dir>/c.png')"`) and Read it.
3. Transcribe each note exactly (Greek with accents, Latin as printed, abbreviations as printed), with its marker. A marker you cannot read is
   `"markerState": "illegible"`, `"marker": null`; NEVER complete it from the sequence. A note you cannot read: `"text": null` and say why in `"unreadable"`.
4. Find each note's raised mark in the running text (cut a 600 dpi crop of the column if needed) and give the word it follows (`anchorWord`), that line's text as far
   as you can read it (`anchorLine`), and the column. If you cannot find it, `"anchorWord": null`.
5. `en` for every note that is a sentence; none for bare Scripture locators.

Write one JSON object per note, one per line, appending as you go, to `~/patrologia/translate/maximus-ad-thalassium/notes/result-27.jsonl`:

    {"page": "p-0401", "series": "lettered", "marker": "k", "markerState": "read", "text": "…", "where": "foot", "column": "greek", "anchorWord": "ὄνομα", "anchorLine": "Τὸ Μωρὸν ὄνομα (k) λέγουσιν…", "en": "…"}

`where` = `foot` | `mid` | `inline`. For a page with no notes one line `{"page": "p-0NNN", "none": true}` (confirmed at 600 dpi). A note that begins on the page before: series as it is, plus `"continued": true`.
**Call cross-check, every page:** every raised mark in BOTH columns ends as a note line, a `continued` line, or `{"page":…,"orphanCall":"<mark>","anchorWord":…,"column":…}`.
`text` is a transcription, never a paraphrase; a word you can only restore from context is `[...]`.
No other files, no web, no delegation. Finish with one line: pages read, pages unread (if any), notes by series, markers illegible, orphan calls.

**Known from the image check** (it read the Greek; you read the apparatus): asterisk notes p-0174 (** / *** «In cent. 1, ex quinque c. 80, ὅλην, sicque Allat.»; «Fr. et Gisl. βάρει τῶν …»), p-0239 («Expensa vis vocis ἐκτρίβειν …»), p-0246 («Orat. 43 …»), p-0318 («* Cent. citata, c. 30, πρὸς γένεσιν.»), p-0326 foot («* Sequentia ex Seguier. duplici cod. …», keyed at Question 62); letter keys (d) p-0168, (f) p-0181, (x) col 550, (y) col 553, (i) (j) col 668, note (a) p-0148; numbered call «(9).» before «Μὴ μόνος» p-0251 (look hard for its note: it may concern the negative), «(23)» after θέσει p-0342, «(1)» p-0151. **p-0363–0364: a long Latin note** runs from p-0363 onto p-0364 («… exscripserunt, sic aberrasse … praefixis his duobus iambis, Τὸ λεῖπον ὧδε χεὶρ χαράττει Μαξίμου / Ἐξ ἀντιγράφων εἰς ἄπαν ἐσκεμμένων. Non abludit …»), then note (p) «Νινευὴ γάρ» on the etymology of Nineveh: transcribe all of it, Greek iambics exact.
**Scan damage:** our scan CLIPS the right edge on p-0151, p-0235, p-0255 — read notes and marks on those pages on the Google Books copy `~/patrologia/raw/kraken/../pg-alt/wilson-dl/090--content.pdf` (PDF page = page + 2; render with `pdftoppm -r 300 -f N -l N -png <pdf> <dir>/gb`, check the corner column numbers), and say `"witness": "GB"` in each such note. On p-0255 GB prints note marks (3)–(7) that our scan lost. Pages p-0147, 0148, 0299 and other pages listed in `../SPLICE.tsv` come from another copy: **pencil marks are a reader's, never Migne's.** Blotted line starts are common: a mark under ink is illegible, never guessed.
**TEXT, not apparatus (do not record):** the Greek scholia printed in the main column after each Question («ΣΧΟΛΙΑ», numbered αʹ βʹ …), the «Prologue to the scholia», the colophons («Ἐπληρώθη … τόμος»). **p-0396:** below the last scholion (οʹ, line 23) begins the next work: ignore it and its notes.
**Call cross-check at 600 dpi, BOTH columns, every page** (a thumbnail-only check is not a check: two readers had to be sent back). Keep scratch files in `/private/tmp/claude-501/s/917484470022/scratchpad/ap27/`. No best guesses in any field: an unread letter is `[...]`.
## Pages
- p-0385: p-0385-t1.png, p-0385-t2.png, p-0385-t3.png, p-0385-t4.png, p-0385-thumb.png
- p-0386: p-0386-t1.png, p-0386-t2.png, p-0386-t3.png, p-0386-t4.png, p-0386-t5.png, p-0386-t6.png, p-0386-t7.png, p-0386-t8.png, p-0386-thumb.png
- p-0387: p-0387-t1.png, p-0387-t10.png, p-0387-t2.png, p-0387-t3.png, p-0387-t4.png, p-0387-t5.png, p-0387-t6.png, p-0387-t7.png, p-0387-t8.png, p-0387-t9.png, p-0387-thumb.png
- p-0388: p-0388-t1.png, p-0388-t2.png, p-0388-thumb.png
- p-0389: p-0389-t1.png, p-0389-t2.png, p-0389-thumb.png
- p-0390: p-0390-t1.png, p-0390-t2.png, p-0390-t3.png, p-0390-t4.png, p-0390-thumb.png
- p-0391: p-0391-t1.png, p-0391-t2.png, p-0391-t3.png, p-0391-t4.png, p-0391-thumb.png
- p-0392: p-0392-t1.png, p-0392-t2.png, p-0392-thumb.png
- p-0393: p-0393-t1.png, p-0393-t2.png, p-0393-thumb.png
- p-0394: p-0394-t1.png, p-0394-t2.png, p-0394-t3.png, p-0394-t4.png, p-0394-thumb.png
- p-0395: p-0395-t1.png, p-0395-t2.png, p-0395-thumb.png
- p-0396: p-0396-t1.png, p-0396-t2.png, p-0396-t3.png, p-0396-t4.png, p-0396-thumb.png
