# E7 stint B report — 9179 chunks 0005–0009 (PL 122.362D–376D), 2026-12-09

**Chunks written:** `src/english/9179/0005.md`–`0009.md` (frontmatter verbatim from the Latin twins). Also
`src/english/9179/cruces-B.md`, `data/briefs/9179-PLATE-NOTES-B.tsv`, `data/briefs/9179-PLATE-READS-B.json`,
`data/briefs/9179-PENDING-TEI-PATCHES-B.md`. No shared file touched; nothing injected; no commit.

**Spans:** no lemma brief for this work (treatise, not commentary).

## Leaves read (every one at the plate, both witnesses)

| leaf | corners | columns read by B | second witness |
|---|---|---|---|
| n217 | 361 / 362 | right column from 0362C §IV to the foot (seam) | PA361 |
| n218 | 363 / (clipped) | whole leaf | PA363 (right column read on it) |
| n219 | 365 / 366 | whole leaf | PA365 |
| n220 | 367 / (clipped) | whole leaf | PA367 (right column) + Michigan AXTYAAAAMAAJ PA367 (VL line ends) |
| n221 | 369 / 370 | whole leaf | PA369 |
| n222 | 371 / (clipped) | whole leaf | PA371 (right column) |
| n223 | 373 / 374 | whole leaf | PA373 |
| n224 | 375 / (clipped) | whole leaf to 0376D (seam) | PA375 (corners 375/376; right column) |

Map `leaf = (odd col + 73)/2` held on all eight. Every foot cropped full width and tesseracted; all OCR
disagreements were OCR artefacts.

## Floss's apparatus: rows (75: 57 `vl`, 18 `fn`, 0 `vl-prose`), all placed

Per leaf, plate vs FOOT-INVENTORY: n218 VL 9+6* / NOTAE a–d (= inv.); n219 7 / a–c (=); **n220 VL 11 vs
inventory 10** (key 11 printed and keyed at *temetipsa* 0368B; the plate governs); n221 11 / a (=); n222 6 / a
(=); n223 5 / a–f (=); n224 6 / a (=). **n218 key 6* is printed twice in the text** (both *quas*, 0364B): two
rows, one foot entry. Every anchor resolves exactly once on the injector's exact pass; a scratch-tree
injector dry run placed 75/75 and `verify-english` on the injected Latin reports nothing for 0005–0009.
Checked zeros: n217's stint-B columns (no key).
Flagged, not guessed (7): n220 VL 8 siglum *Co…* (Conj. or Corr.; broken on all three copies); n220 VL 11
*[S?]ic*; n221 VL 4 *quatt[u/n?]or*; n222 VL 4 raised *u* over the codex's *possint* (carried as U+0367);
n223 VL 2 *Co[d?].*; n223 VL 5 *te[l/t?]igitur*; n223 NOTA c *August[i?]n*.

**Expected verifier mismatch until merge** (Latin 0, English k): 0005 k=4, 0006 k=5, 0007 k=1, 0008 k=2,
0009 k=6. Nothing else fails on 0005–0009.

## Seam leaves

- **n217 (with A):** all of its apparatus (VL 1–2, NOTAE a–e) is keyed in stint A's text before §IV; **left to
  A**. B took nothing there.
- **n224 (with C):** the right column's last three lines are CAP. V §IV (chunk 0010, C's); no key stands in
  them. B took VL 1–6 and NOTA a, all in chunk 0009.

## `[var:]` fired (3, all on plate-read columns)

- 0371B Tit 2:11 *Illuxit enim gratia Dei*: `[var: Vulg. *Apparuit*, "hath appeared"]`.
- 0374B Eph 1:11 (inside Augustine): `[var: Vulg. *sorte vocati sumus*, "we were called by lot"]`.
- 0374C Rom 7:18 *Velle adjacet mihi, perficere autem non*: `[var: Vulg. *perficere autem bonum, non invenio*, …]`.
Checked and not fired: Ps 110:2 (agrees); 0364A *Omnia quaecunque voluit, Dominus fecit* = Ps 134:6
verbatim (Floss's NOTA cites Ps 113:3); Rom 9:19, Matt 27:64, John 15:5 (agree); 1 John 4:16 and Rom 9:16
(word order only); 0367A *De locusta egredietur bruchus* (no Vulgate verse has it).

## Other markers

- `[cj:]` ×1: 0371A *aut ab bene vivendum*, `[cj: *ab*; read *ad*, "to"]` (both copies print *ab*; the
  clause's own *aut ad male vivendum* is the control). A new site, not a re-opened census item.
- No `[sic:]`, `[d:]`, `[ed:]`.

## TEI / plate differences

- **Filed (1):** 0370C *et perficitur* → *et perficitur.* (both copies print the stop).
- **Not filed:** 0372A *nullam in | evitabilem*, a line-end word division with no hyphen on either copy
  (English "inevitable"; crux). 0371A *ab bene*: plate and TEI agree.
- **None withdrawn under E11.** Otherwise the text of all eight leaves agrees with the TEI word for word.

## Negations (Latin list incl. *ne*, *nemo*, *nequit*, *nolle*, *nonne* / English), per chunk

0005 39/39 · 0006 47/47 · 0007 35/35 · 0008 51/51 · 0009 84/84 (the script's 85th is *none the less* =
*nihilominus*). Contradictions carried as printed and logged: 0365A *nec una, nec altera stare nequit*; 0373C
*quae non velit beatitudinem, et velit miseriam*.

## Cruces that need a human

1. **0367B NOTA b *Joan. IV, 16*** is 1 John 4:16: render the `[nt:]` as printed ("John 4:16") or correct?
2. **0372D *quod est summum bonum*** where the sense wants the misuse described (*summum malum*?): carried.
3. **0365A *nec una, nec altera stare nequit*** (triple negative): carried, not marked.
4. **0371A `[cj:]` *ab*/*ad***: confirm the marker (Pattern 18) against 18a.
5. **0367C VL 8 siglum** (Conj. or Corr.) unreadable on all three copies.

## TERMS ⚑ (full table at the end of `cruces-B.md`)

- *supplicium* "torment" vs *tormentum* "torture" / *cruciare* "to be tortured" vs *poena* "punishment": three
  words held apart; rule together.
- *donum* and *munus* both "gift".
- *dilectio* and *amor* both "love" (*caritas* "charity").
- *conditor* "founder" (E3) reads oddly in "deserts its founder" (0363A); *Creator* stays "Creator".
- *conficitur* and *concluditur* both "is concluded".
- *duplex* and *duplus* both "double".
- *abusiva locutio* "abusive speech" (catachresis).
- *liberum arbitrium* "free choice" throughout; *libera voluntas* "free will"; *libertas arbitrii* "freedom of
  choice".

## Chunks found clean

No `[sic:]`-class defect in any of the five. **0005 and 0006 are clean** (only `[nt:]` twins; no TEI
difference, no `[var:]`). 0008 and 0009 carry only `[var:]` beside their `[nt:]`. 0007 carries the one `[cj:]`
(0371A) and the one TEI stop patch (0370C).
