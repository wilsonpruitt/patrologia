⛔⛔ READ THIS FIRST. On an earlier work two readers wrote notes for pages whose images they could not see; everything they wrote was deleted. You may write a note ONLY from an image you have actually seen on screen in this session. If a Read returns no picture («request limit», «media removed», an error, a size tag), wait, retry ONCE with a crop ≤ 1600 px wide; if that also fails, write {"page": "p-0NNN", "unread": true, "why": "..."} and go on to the next page. Never write a note from the OCR, the Latin column, the English, or what the note "should" say.

# Migne's foot-of-page apparatus: Maximus the Confessor, *Capita de caritate* (PG 90.960–1080), pages p-0513–p-0522 (10 pages)

Read-only transcription task. Work in `~/patrologia/translate/maximus-capita-caritate/notes/`. Images are in `img/`: for every page a whole-page thumbnail `<page>-thumb.png`
(700 px wide: use it to LOCATE every note block) and tiles `<page>-t<N>.png` (2100 px wide halves, overlapping by 200 px, of the layout model's note-block regions;
a page where the model found nothing carries its bottom band). The full 600 dpi page is `~/patrologia/raw/kraken/maximus-capita-caritate/pages/<page>.png`. A note running across the
page continues from the left tile into the right one. **The layout model misses blocks: decide from the thumbnail, never from the tile list alone.**

**What Migne prints here.** Greek LEFT on even pdf pages, RIGHT on odd (`column` = "greek"/"latin" accordingly). Under the columns, in small type, full width:
(1) **Scripture locators** keyed by small raised NUMBERS (e.g. `⁷² Job xl, 11.  ⁷³ Psal. xxxvii, 8.`), numbered continuously through the work: series `numbered`, no `en`;
(2) the editor's **Latin notes keyed by LETTERS (a), (b) …** (sometimes asterisks), often long, comments on the sense, variants and conjectures (e.g. «Quid si δεξιάν, ad laboris scilicet usum?»):
series `lettered`/`asterisk`, transcribe exactly, `en` sentence by sentence; (3) on some pages **Greek scholia** (a Greek lemma + gloss, no mark, e.g. «Τὸ Μωρὸν ὄνομα λέγουσιν…» type glosses):
series `scholion`, Greek exact with accents and breathings, `en`. Inside the Greek text Migne also prints **bracketed readings with Latin sigla** («[R. …]», «[Reg. …]», «[Cord. …]», «[ἴσ. …]», «[R. non bene …]»):
record each one you see in the Greek column as a note with series `bracket-inline`, its full text exactly, and in `en` whether it is a variant, a supply, a deletion or a conjecture
(and which reading the editor prefers, if his lettered note says). **Do not name the editor in `en`** ("the editor"). Sigla are quoted as printed (R., Reg., Cord.).
BOLD numerals inside the Latin text are the old edition's page numbers, not calls.

**For every page:**
1. Look at the thumbnail first; locate every note block (foot, mid-page, or none).
2. Read every note from the tiles. If a tile is missing, clipped or too small, cut your own from the 600 dpi page
   (`python3 -c "from PIL import Image; Image.open('<page path>').crop((x0,y0,x1,y1)).save('/tmp/qdn.png')"`) and Read it.
3. Transcribe each note exactly (Greek with accents, Latin as printed, abbreviations as printed), with its marker. A marker you cannot read is
   `"markerState": "illegible"`, `"marker": null`; NEVER complete it from the sequence. A note you cannot read: `"text": null` and say why in `"unreadable"`.
4. Find each note's raised mark in the running text (cut a 600 dpi crop of the column if needed) and give the word it follows (`anchorWord`), that line's text as far
   as you can read it (`anchorLine`), and the column. If you cannot find it, `"anchorWord": null`.
5. `en` for every note that is a sentence; none for bare Scripture locators.

Write one JSON object per note, one per line, appending as you go, to `~/patrologia/translate/maximus-capita-caritate/notes/result-3.jsonl`:

    {"page": "p-0401", "series": "lettered", "marker": "k", "markerState": "read", "text": "…", "where": "foot", "column": "greek", "anchorWord": "ὄνομα", "anchorLine": "Τὸ Μωρὸν ὄνομα (k) λέγουσιν…", "en": "…"}

`where` = `foot` | `mid` | `inline`. For a page with no notes one line `{"page": "p-0NNN", "none": true}` (confirmed at 600 dpi). **Call cross-check, every page:** every raised mark in BOTH columns
ends as a note line, a `continued` line, or `{"page":…,"orphanCall":"<mark>","anchorWord":…,"column":…}`. `text` is a transcription, never a paraphrase; a word you can only restore from context is `[...]`.
No other files, no web, no delegation. Finish with one line: pages read, pages unread (if any), notes by series, markers illegible, orphan calls.

**What Migne prints at the foot here:** Latin Scripture locators keyed by raised numbers; the editor's Latin notes keyed by letters (a), (b) …, often long; and **GREEK FOOT SCHOLIA** (a Greek lemma + gloss,
e.g. «Ὡς καὶ τῇ γνώμῃ οἰκειούμενον», «Τοὺς περὶ τῆς οὐσίας αὐτοῦ λόγους», «Σημείωσον πῶς χρὴ περιγενέσθαι παθῶν. Ἀνάγνωθι τὸ εἰκοστόν», «Φοβεῖ με ταῦτα, καὶ γράφειν ἀποτρέπει»): series `scholion`, Greek exact with accents and breathings, `en`.
Sigla in the Greek brackets: «Fr.», «v.», «al.» and others: record every bracket as `bracket-inline`, text exact.
**Our scan clips the LEFT margin of the Greek column on p-0502, p-0514, p-0516, p-0528, p-0530 (p-0542?)**: a call or note in the cut-off margin is `"markerState": "illegible"` / `[...]`, never restored.
**p-0550–0553:** after IV.100 Migne prints «ἈΝΕΠΙΓΡΑΦΟΥ ΣΧΟΛΙΑ», fifty anonymous scholia IN THE MAIN COLUMN: those are TEXT (translated), not apparatus — record only notes set at the foot below them.
## Pages
- p-0513: p-0513-thumb.png, p-0513-t1.png, p-0513-t2.png, p-0513-t3.png, p-0513-t4.png
- p-0514: p-0514-thumb.png, p-0514-t1.png, p-0514-t2.png, p-0514-t3.png, p-0514-t4.png
- p-0515: p-0515-thumb.png, p-0515-t1.png, p-0515-t2.png, p-0515-t3.png, p-0515-t4.png
- p-0516: p-0516-thumb.png, p-0516-t1.png, p-0516-t2.png, p-0516-t3.png, p-0516-t4.png
- p-0517: p-0517-thumb.png, p-0517-t1.png, p-0517-t2.png, p-0517-t3.png, p-0517-t4.png
- p-0518: p-0518-thumb.png, p-0518-t1.png, p-0518-t2.png
- p-0519: p-0519-thumb.png, p-0519-t1.png, p-0519-t2.png, p-0519-t3.png, p-0519-t4.png, p-0519-t5.png, p-0519-t6.png, p-0519-t7.png, p-0519-t8.png, p-0519-t9.png, p-0519-t10.png
- p-0520: p-0520-thumb.png, p-0520-t1.png, p-0520-t2.png, p-0520-t3.png, p-0520-t4.png, p-0520-t5.png, p-0520-t6.png, p-0520-t7.png, p-0520-t8.png
- p-0521: p-0521-thumb.png, p-0521-t1.png, p-0521-t2.png, p-0521-t3.png, p-0521-t4.png, p-0521-t5.png, p-0521-t6.png
- p-0522: p-0522-thumb.png, p-0522-t1.png, p-0522-t2.png, p-0522-t3.png, p-0522-t4.png
