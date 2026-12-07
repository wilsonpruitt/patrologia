⛔⛔ READ THIS FIRST. On an earlier work two readers wrote notes for pages whose images they could not see; everything they wrote was deleted. You may write a note ONLY from an image you have actually seen on screen in this session. If a Read returns no picture («request limit», «media removed», an error, a size tag), wait, retry ONCE with a crop ≤ 1600 px wide; if that also fails, write {"page": "p-0NNN", "unread": true, "why": "..."} and go on to the next page. Never write a note from the OCR, the Latin column, the English, or what the note "should" say.

# Migne's foot-of-page apparatus: Maximus the Confessor, *Ambigua* (PG 91.1031–1418), pages p-0600–p-0609 (10 pages)

Read-only transcription task. Work in `~/patrologia/translate/maximus-ambigua/notes/`. Images are in `img/`: for every page a whole-page thumbnail `<page>-thumb.png`
(700 px wide: use it to LOCATE every note block) and tiles `<page>-t<N>.png` (2100 px wide halves, overlapping by 200 px, of the layout model's note-block regions;
a page where the model found nothing carries its bottom band). The full 600 dpi page is `~/patrologia/raw/kraken/maximus-ambigua/pages/<page>.png`. A note running across the
page continues from the left tile into the right one. **The layout model misses blocks: decide from the thumbnail, never from the tile list alone.**

**What Migne prints here.** Greek LEFT on ODD pdf pages, RIGHT on EVEN (check each page: the Greek is the column in Greek type); the facing Latin is Eriugena's version. Column numbers: colLeft = 2(p − d) − 97, d = 0 (p ≤ 567), 6 (574–613), 8 (616–701), 12 (706–729), 14 (732–771) (`column` = "greek"/"latin"). Under the columns, in small type:
(1) **Scripture locators** keyed by small raised marks (numbers or letters, e.g. `ˣ Matth. xvii, 14`): series `numbered`, no `en`;
(2) **source notes keyed by numbers in parentheses «(14)» in the text** (Gregory of Nazianzus / Dionysius, e.g. «(14) Idem ibid. cap. 16, p. 555, tom. I Opp. ed. Bened.»): series `source`, exact; `en` only if it is a sentence;
(3) the **«VARIAE LECTIONES» block**: notes keyed by small raised NUMBERS in the Greek («τροπὴν ed. Gal.», «δερμάτων cod. Gud. Sed eadem manus …», «Fortasse φυσικῶς.», «Rescribe ἀπερικαλύπτως», «Hic mendum aliquod latet.»): series `variae`, transcribe exactly, `en` sentence by sentence (say whether it is a manuscript reading, a conjecture, the editor's own correction or supply, or a remark);
(4) any **lettered (a), (b) or asterisk notes** (Latin editorial notes): series `lettered` / `asterisk`, exact, `en`;
(5) **notes under the Latin column** (on Eriugena's version): record them too, `column` "latin", same series rules.
Inside the Greek text Migne prints a few **square brackets** («[θεῖον]», «[οὐσίας]»): record each as series `bracket-inline`, full text exactly, and in `en` what it is.
**Do not name the editor in `en`** ("the editor"). Sigla («cod. Gud.», «ed. Gal.», «apographum», «Caillau») are quoted as printed. **Gale's page markers «(117 b)» in the Greek text and the band letters A–D in the margin are NOT calls: do not record them.**

**For every page:**
1. Look at the thumbnail first; locate every note block (foot, mid-page, or none).
2. Read every note from the tiles. If a tile is missing, clipped or too small, cut your own from the 600 dpi page into `/private/tmp/claude-501/s/917484470022/scratchpad/ap4/`
   (`python3 -c "from PIL import Image; Image.open('<page path>').crop((x0,y0,x1,y1)).save('<that dir>/c.png')"`) and Read it.
3. Transcribe each note exactly (Greek with accents, Latin as printed, abbreviations as printed), with its marker. A marker you cannot read is
   `"markerState": "illegible"`, `"marker": null`; NEVER complete it from the sequence. A note you cannot read: `"text": null` and say why in `"unreadable"`.
4. Find each note's raised mark in the running text (cut a 600 dpi crop of the column if needed) and give the word it follows (`anchorWord`), that line's text as far
   as you can read it (`anchorLine`), and the column. If you cannot find it, `"anchorWord": null`.
5. `en` for every note that is a sentence; none for bare Scripture or source locators.

**Second copy for damaged pages:** `~/patrologia/raw/pg-alt/091--bim-1860.pdf`, BIM page = (colLeft + 1) / 2 (render one page: `pdftoppm -r 400 -f N -l N -png <pdf> /private/tmp/claude-501/s/917484470022/scratchpad/ap4/alt`; check the corner column numbers). Use it where our page is clipped, smudged or inked (p574, p598, p672, p673, p700, p701, p717, p721, p742, p743) and say `"witness": "BIM"` in each such note. The duplicate leaves pp. 570–573, 614–615, 702–705, 730–731 are NOT in your list (same photograph).

Write one JSON object per note, one per line, appending as you go, to `~/patrologia/translate/maximus-ambigua/notes/result-4.jsonl`:

    {"page": "p-0606", "series": "variae", "marker": "45", "markerState": "read", "text": "δερμάτων cod. Gud. Sed eadem manus …", "where": "foot", "column": "greek", "anchorWord": "σωμάτων", "anchorLine": "…", "en": "…"}

`where` = `foot` | `mid` | `inline`. For a page with no notes one line `{"page": "p-0NNN", "none": true}` (confirmed at 600 dpi). A note that begins on the page before: series as it is, plus `"continued": true`.
**Call cross-check, every page:** every raised mark and every parenthesised number in BOTH columns ends as a note line, a `continued` line, or `{"page":…,"orphanCall":"<mark>","anchorWord":…,"column":…}`.
`text` is a transcription, never a paraphrase; a word you can only restore from context is `[...]`.
No other files, no web, no delegation. Finish with one line: pages read, pages unread (if any), notes by series, markers illegible, orphan calls.
## Pages
- p-0600: p-0600-t1.png, p-0600-t2.png, p-0600-t3.png, p-0600-t4.png, p-0600-thumb.png
- p-0601: p-0601-t1.png, p-0601-t2.png, p-0601-thumb.png
- p-0602: p-0602-t1.png, p-0602-t2.png, p-0602-thumb.png
- p-0603: p-0603-t1.png, p-0603-t2.png, p-0603-t3.png, p-0603-t4.png, p-0603-t5.png, p-0603-t6.png, p-0603-thumb.png
- p-0604: p-0604-t1.png, p-0604-t2.png, p-0604-thumb.png
- p-0605: p-0605-t1.png, p-0605-t2.png, p-0605-thumb.png
- p-0606: p-0606-t1.png, p-0606-t2.png, p-0606-t3.png, p-0606-t4.png, p-0606-t5.png, p-0606-t6.png, p-0606-thumb.png
- p-0607: p-0607-t1.png, p-0607-t2.png, p-0607-t3.png, p-0607-t4.png, p-0607-thumb.png
- p-0608: p-0608-t1.png, p-0608-t2.png, p-0608-t3.png, p-0608-t4.png, p-0608-thumb.png
- p-0609: p-0609-t1.png, p-0609-t2.png, p-0609-t3.png, p-0609-t4.png, p-0609-t5.png, p-0609-t6.png, p-0609-thumb.png
