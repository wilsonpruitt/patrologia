⛔⛔ READ THIS FIRST. On an earlier work two readers wrote notes for pages whose images they could not see; everything they wrote was deleted. You may write a note ONLY from an image you have actually seen on screen in this session. If a Read returns no picture («request limit», «media removed», an error, a size tag), wait, retry ONCE with a crop ≤ 1600 px wide; if that also fails, write {"page": "p-0NNN", "unread": true, "why": "..."} and go on to the next page. Never write a note from the OCR, the Latin column, the English, or what the note "should" say.

# Migne's foot-of-page apparatus: Maximus the Confessor, *Capita theologica et oeconomica* (PG 90.1084–1176), pages p-0565–p-0574 (10 pages)

Read-only transcription task. Work in `~/patrologia/translate/maximus-capita-theologica/notes/`. Images are in `img/`: for every page a whole-page thumbnail `<page>-thumb.png`
(700 px wide: use it to LOCATE every note block) and tiles `<page>-t<N>.png` (2100 px wide halves, overlapping by 200 px, of the layout model's note-block regions;
a page where the model found nothing carries its bottom band). The full 600 dpi page is `~/patrologia/raw/kraken/maximus-capita-theologica/pages/<page>.png`. A note running across the
page continues from the left tile into the right one. **The layout model misses blocks: decide from the thumbnail, never from the tile list alone.**

**What Migne prints here.** Greek RIGHT on odd pdf pages, LEFT on even (check each page: col = 2×page − 27) (`column` = "greek"/"latin" accordingly). Under the columns, in small type, full width:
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

Write one JSON object per note, one per line, appending as you go, to `~/patrologia/translate/maximus-capita-theologica/notes/result-2.jsonl`:

    {"page": "p-0401", "series": "lettered", "marker": "k", "markerState": "read", "text": "…", "where": "foot", "column": "greek", "anchorWord": "ὄνομα", "anchorLine": "Τὸ Μωρὸν ὄνομα (k) λέγουσιν…", "en": "…"}

`where` = `foot` | `mid` | `inline`. For a page with no notes one line `{"page": "p-0NNN", "none": true}` (confirmed at 600 dpi). **Call cross-check, every page:** every raised mark in BOTH columns
ends as a note line, a `continued` line, or `{"page":…,"orphanCall":"<mark>","anchorWord":…,"column":…}`. `text` is a transcription, never a paraphrase; a word you can only restore from context is `[...]`.
No other files, no web, no delegation. Finish with one line: pages read, pages unread (if any), notes by series, markers illegible, orphan calls.

**What Migne prints at the foot here** (seen by the image checkers): Latin Scripture locators keyed by raised numbers (e.g. ⁶⁸ ⁶⁹ «ibid.» on p-0599); the editor's Latin notes keyed by letters (a), (b) … ((b) p-0579, (a) p-0581, (f) p-0588, (i) (k) p-0595, (u) p-0573);
**asterisk notes** (p-0575: «* Unus Reg. σαφῶς· alter, συχνῶς, quæ et videatur melior lectio.»; p-0600: «* Ex V. Cl. Raphaelis Dufrenii cod., nunc Regio.» keyed to the heading ἈΝΕΠΙΓΡΑΦΟΥ ΣΧΟΛΙΑ*); **«Marg. Fr.» notes** (p-0567.49: «Marg. Fr. τοῦ πρὸ τούτου κεφαλαίου σχόλιον…»): series `asterisk` or `scholion` as the mark/content says, Greek exact, `en`.
The Greek column also carries **numbered calls «(8)», «(9)», «(10)», «(11)»** (p-0581, p-0582.29, p-0586.39, p-0587) that may have NO foot note on their page (on the *Capita de caritate* such calls keyed the anonymous scholia at the end): record each as `orphanCall` if nothing at the foot answers it.
Sigla in the Greek brackets (already read whole by the image checkers): «unus Reg.», «duo Regii … ut et Fr.», «Regii quidam et Fr.», «alii Regii», «Fr.», «lego … ut est in Sixt.», «ἴσ.», «deest … in tribus Regiis»: record every bracket you see as `bracket-inline`, text exact.
**Our scan clips the LEFT margin of the Greek column on p-0582** (lines 1–52): a call or note in the cut-off margin is `"markerState": "illegible"` / `[...]`, never restored. Ink smears/blots at column edges are common (p-0557, 0562, 0563, 0567, 0574–0577, 0583, 0587, 0593–0597, 0599; p-0600 speckled): a mark under ink is illegible, never guessed.
**p-0600–0601:** after II.100 Migne prints «ἈΝΕΠΙΓΡΑΦΟΥ ΣΧΟΛΙΑ», twelve anonymous scholia IN THE MAIN COLUMN: those are TEXT (translated), not apparatus — record only notes set at the foot. p-0601 from line 11 is the *Monitum* to the *Diversa capita* (not this work): ignore it and its notes.
## Pages
- p-0565: p-0565-thumb.png, p-0565-t1.png, p-0565-t2.png, p-0565-t3.png, p-0565-t4.png
- p-0566: p-0566-thumb.png, p-0566-t1.png, p-0566-t2.png
- p-0567: p-0567-thumb.png, p-0567-t1.png, p-0567-t2.png, p-0567-t3.png, p-0567-t4.png
- p-0568: p-0568-thumb.png, p-0568-t1.png, p-0568-t2.png, p-0568-t3.png, p-0568-t4.png, p-0568-t5.png, p-0568-t6.png, p-0568-t7.png, p-0568-t8.png
- p-0569: p-0569-thumb.png, p-0569-t1.png, p-0569-t2.png, p-0569-t3.png, p-0569-t4.png
- p-0570: p-0570-thumb.png, p-0570-t1.png, p-0570-t2.png, p-0570-t3.png, p-0570-t4.png, p-0570-t5.png, p-0570-t6.png, p-0570-t7.png, p-0570-t8.png
- p-0571: p-0571-thumb.png, p-0571-t1.png, p-0571-t2.png, p-0571-t3.png, p-0571-t4.png, p-0571-t5.png, p-0571-t6.png, p-0571-t7.png, p-0571-t8.png, p-0571-t9.png, p-0571-t10.png
- p-0572: p-0572-thumb.png, p-0572-t1.png, p-0572-t2.png, p-0572-t3.png, p-0572-t4.png, p-0572-t5.png, p-0572-t6.png, p-0572-t7.png, p-0572-t8.png, p-0572-t9.png, p-0572-t10.png
- p-0573: p-0573-thumb.png, p-0573-t1.png, p-0573-t2.png, p-0573-t3.png, p-0573-t4.png
- p-0574: p-0574-thumb.png, p-0574-t1.png, p-0574-t2.png, p-0574-t3.png, p-0574-t4.png
