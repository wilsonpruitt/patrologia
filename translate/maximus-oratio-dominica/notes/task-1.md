⛔⛔ READ THIS FIRST. On an earlier work two readers wrote notes for pages whose images they could not see; everything they wrote was deleted. You may write a note ONLY from an image you have actually seen on screen in this session. If a Read returns no picture («request limit», «media removed», an error, a size tag), wait, retry ONCE with a crop ≤ 1600 px wide; if that also fails, write {"page": "p-0NNN", "unread": true, "why": "..."} and go on to the next page. Never write a note from the OCR, the Latin column, the English, or what the note "should" say.

# Migne's foot-of-page apparatus: Maximus the Confessor, *Expositio orationis dominicae* (PG 90.872–909), pages p-0439–p-0448 (10 pages)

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

Write one JSON object per note, one per line, appending as you go, to `~/patrologia/translate/maximus-oratio-dominica/notes/result-1.jsonl`:

    {"page": "p-0401", "series": "lettered", "marker": "k", "markerState": "read", "text": "…", "where": "foot", "column": "greek", "anchorWord": "ὄνομα", "anchorLine": "Τὸ Μωρὸν ὄνομα (k) λέγουσιν…", "en": "…"}

`where` = `foot` | `mid` | `inline`. For a page with no notes one line `{"page": "p-0NNN", "none": true}` (confirmed at 600 dpi). **Call cross-check, every page:** every raised mark in BOTH columns
ends as a note line, a `continued` line, or `{"page":…,"orphanCall":"<mark>","anchorWord":…,"column":…}`. `text` is a transcription, never a paraphrase; a word you can only restore from context is `[...]`.
No other files, no web, no delegation. Finish with one line: pages read, pages unread (if any), notes by series, markers illegible, orphan calls.

**Sigla in THIS work** (read by the image check, use them to read the brackets): «Cat.», «cat.», «in cat.», «Fr.», «Venet.», «Ven. et Fr.», «Venet. et Fr.», «alter codex» (printed «cudex» once),
«Fr. alterque Reg.», «marg.». Migne also prints two **parenthesised marginal glosses** in the Greek, «(Marg. Ἑλληνικὸς λόγος)» and «Ὁ δὲ, (Marg. ὁ Ἰουδαϊκὸς λόγος)» (p-0449): record each as
series `bracket-inline` too, text exact. Known lettered note already seen: p-0446 «(l) Τὴν παγίαν καὶ ἀμετάθετον. Male Cat. παναγίαν, sanctum, pro, firmum, ut et εὐτερψίαν, pro ἀτρεψίαν, quæ omnia decoquit interpres.»
Numbered calls «(3)», «(6)», «(7)», «(8)» stand in the running Greek on p-0448 and p-0454: those are a NUMBERED note series too — find their notes.
**p-0439 is shared:** above the title «ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ …» are the end of the Psalm 59 exposition and Migne's Latin *Monitum*: a note keyed there gets `"work": "preceding"`.
(not your page) **p-0458:** the Greek ΣΧΟΛΙΑ αʹ–ηʹ in the columns are part of the TEXT (already translated), not apparatus: do not record them; record only notes set below them, and the bracket-like keys «Fr.» «Ven. et Fr.» after the scholia numerals are NOT notes.
## Pages
- p-0439: p-0439-thumb.png, p-0439-t1.png, p-0439-t2.png, p-0439-t3.png, p-0439-t4.png, p-0439-t5.png, p-0439-t6.png
- p-0440: p-0440-thumb.png, p-0440-t1.png, p-0440-t2.png, p-0440-t3.png, p-0440-t4.png
- p-0441: p-0441-thumb.png, p-0441-t1.png, p-0441-t2.png, p-0441-t3.png, p-0441-t4.png
- p-0442: p-0442-thumb.png, p-0442-t1.png, p-0442-t2.png, p-0442-t3.png, p-0442-t4.png, p-0442-t5.png, p-0442-t6.png
- p-0443: p-0443-thumb.png, p-0443-t1.png, p-0443-t2.png, p-0443-t3.png, p-0443-t4.png, p-0443-t5.png, p-0443-t6.png, p-0443-t7.png, p-0443-t8.png, p-0443-t9.png, p-0443-t10.png
- p-0444: p-0444-thumb.png, p-0444-t1.png, p-0444-t2.png, p-0444-t3.png, p-0444-t4.png, p-0444-t5.png, p-0444-t6.png
- p-0445: p-0445-thumb.png, p-0445-t1.png, p-0445-t2.png, p-0445-t3.png, p-0445-t4.png
- p-0446: p-0446-thumb.png, p-0446-t1.png, p-0446-t2.png
- p-0447: p-0447-thumb.png, p-0447-t1.png, p-0447-t2.png
- p-0448: p-0448-thumb.png, p-0448-t1.png, p-0448-t2.png
