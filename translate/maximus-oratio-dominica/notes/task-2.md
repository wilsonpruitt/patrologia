⛔⛔ READ THIS FIRST. On an earlier work two readers wrote notes for pages whose images they could not see; everything they wrote was deleted. You may write a note ONLY from an image you have actually seen on screen in this session. If a Read returns no picture («request limit», «media removed», an error, a size tag), wait, retry ONCE with a crop ≤ 1600 px wide; if that also fails, write {"page": "p-0NNN", "unread": true, "why": "..."} and go on to the next page. Never write a note from the OCR, the Latin column, the English, or what the note "should" say.

# Migne's foot-of-page apparatus: Maximus the Confessor, *Expositio orationis dominicae* (PG 90.872–909), pages p-0449–p-0458 (10 pages)

Read-only transcription task. Work in `~/patrologia/translate/maximus-oratio-dominica/notes/`. Images are in `img/`: for every page a whole-page thumbnail `<page>-thumb.png`
(700 px wide: use it to LOCATE every note block) and tiles `<page>-t<N>.png` (2100 px wide halves, overlapping by 200 px, of the layout model's note-block regions;
a page where the model found nothing carries its bottom band). The full 600 dpi page is `~/patrologia/raw/kraken/maximus-oratio-dominica/pages/<page>.png`. A note running across the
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

Write one JSON object per note, one per line, appending as you go, to `~/patrologia/translate/maximus-oratio-dominica/notes/result-2.jsonl`:

    {"page": "p-0401", "series": "lettered", "marker": "k", "markerState": "read", "text": "…", "where": "foot", "column": "greek", "anchorWord": "ὄνομα", "anchorLine": "Τὸ Μωρὸν ὄνομα (k) λέγουσιν…", "en": "…"}

`where` = `foot` | `mid` | `inline`. For a page with no notes one line `{"page": "p-0NNN", "none": true}` (confirmed at 600 dpi). **Call cross-check, every page:** every raised mark in BOTH columns
ends as a note line, a `continued` line, or `{"page":…,"orphanCall":"<mark>","anchorWord":…,"column":…}`. `text` is a transcription, never a paraphrase; a word you can only restore from context is `[...]`.
No other files, no web, no delegation. Finish with one line: pages read, pages unread (if any), notes by series, markers illegible, orphan calls.

**Sigla in THIS work** (read by the image check, use them to read the brackets): «Cat.», «cat.», «in cat.», «Fr.», «Venet.», «Ven. et Fr.», «Venet. et Fr.», «alter codex» (printed «cudex» once),
«Fr. alterque Reg.», «marg.». Migne also prints two **parenthesised marginal glosses** in the Greek, «(Marg. Ἑλληνικὸς λόγος)» and «Ὁ δὲ, (Marg. ὁ Ἰουδαϊκὸς λόγος)» (p-0449): record each as
series `bracket-inline` too, text exact. Known lettered note already seen: p-0446 «(l) Τὴν παγίαν καὶ ἀμετάθετον. Male Cat. παναγίαν, sanctum, pro, firmum, ut et εὐτερψίαν, pro ἀτρεψίαν, quæ omnia decoquit interpres.»
Numbered calls «(3)», «(6)», «(7)», «(8)» stand in the running Greek on p-0448 and p-0454: those are a NUMBERED note series too — find their notes.
**p-0458:** the Greek ΣΧΟΛΙΑ αʹ–ηʹ in the columns are part of the TEXT (already translated), not apparatus: do not record them; record only notes set below them, and the bracket-like keys «Fr.» «Ven. et Fr.» after the scholia numerals are NOT notes.
## Pages
- p-0449: p-0449-thumb.png, p-0449-t1.png, p-0449-t2.png
- p-0450: p-0450-thumb.png, p-0450-t1.png, p-0450-t2.png, p-0450-t3.png, p-0450-t4.png
- p-0451: p-0451-thumb.png, p-0451-t1.png, p-0451-t2.png
- p-0452: p-0452-thumb.png, p-0452-t1.png, p-0452-t2.png, p-0452-t3.png, p-0452-t4.png
- p-0453: p-0453-thumb.png, p-0453-t1.png, p-0453-t2.png, p-0453-t3.png, p-0453-t4.png
- p-0454: p-0454-thumb.png, p-0454-t1.png, p-0454-t2.png, p-0454-t3.png, p-0454-t4.png
- p-0455: p-0455-thumb.png, p-0455-t1.png, p-0455-t2.png
- p-0456: p-0456-thumb.png, p-0456-t1.png, p-0456-t2.png
- p-0457: p-0457-thumb.png, p-0457-t1.png, p-0457-t2.png
- p-0458: p-0458-thumb.png, p-0458-t1.png, p-0458-t2.png, p-0458-t3.png, p-0458-t4.png
