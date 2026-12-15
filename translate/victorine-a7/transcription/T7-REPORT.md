# T7 REPORT: PDF pp. 774–780 (cur/ours map), PL 196 cols 1507–1520, proses XXVI (end)–XXXI

Agent T7, 2026-12-15. Outputs: `T7.tsv` (28 notes), `T7-stanzas.tsv` (324 verse-line rows). Scratch renders and the
build scripts are in `/private/tmp/claude-501/s/143311969742/scratchpad/a7-T7/`.

## Copies and corners

Every page was rendered at 300 dpi in u0 (pdf page = cur page + 2), cur and ours. Doubtful letters were re-read at
600 dpi. I read the corners first on every page, in all three copies. They match the map everywhere (p781 too, read
for the boundary), so nothing needed re-calibrating. s262 was not used (T4-R2).

| cur/ours p. | u0 p. | corners (all copies) | copies used (primary u0 throughout) |
|---|---|---|---|
| 774 | 776 | 1507 / 1508 | ours on both cols, cur for the right col. 600 dpi: u0, ours, cur |
| 775 | 777 | 1509 / 1510 | ours's corner clips to "509". cur and ours both clip the left col's line starts, so u0 alone stands for some first letters there (T4-R2; no sic/cj rests on one). Right col: ours + cur |
| 776 | 778 | 1511 / 1512 | ours + cur on the left col. On the right col cur and ours clip line ends, so u0 alone stands for some final letters (T4-R2). 600 dpi: u0, ours, cur |
| 777 | 779 | 1513 / 1514 | ours on both cols (an ink blot in ours over two phrases of XXIX:12-13 was read in u0 + cur). 600 dpi: u0, ours |
| 778 | 780 | 1515 / 1516 | Running head prints *ADAMI DE S. VICTORE.* (other even pages: *ADAMI A S. VICTORE.*). ours + cur on both cols. 600 dpi: u0, ours |
| 779 | 781 | 1517 / 1518 | ours on both cols. cur and ours clip the left col's line starts (u0 alone for some first letters, T4-R2). 600 dpi: u0, ours, cur |
| 780 | 782 | 1519 / 1520 | ours clips the right corner. Left col: ours + cur's line ends. Right col: cur (full line ends) + ours. 600 dpi: u0, ours, cur |
| 781 (top only) | 783 | 1521 / 1522 | u0 + ours, for the boundary only |

Time: about four hours of agent time, across one context compaction.

## Boundary notes

- **Tail on my first page that belongs to T6** (the top of p774 left col, the end of XXVI:45). I skipped it. It runs from
  "*pellis hic metaphorice innuitur qualitas et conditio animi*" to "*novum qui secundum Deum creatus est in justitia et
  veritate, assumpsit.*"
- XXVI verse line 46 prints on p773 (T6's page). My verse begins at XXVI 47 *Ruga carens et macula*.
- **Tails I transcribed** (key on my page):
  - XXVII:25 (774 to 775: "*vincu-|lis … exoptari.*")
  - XXVIII:11 (775 to 776: "*que nullo alio … secundus.*")
  - XXIX:40-41 (777 to 778: "*prema. Quemadmodum … quiescit.*")
  - XXXI:13 (779 to 780: "*eo dicto … repetendum.*")
- XXX:37-38 ends on p778 (p779 opens with VERS. 45). XXXI:55 ends on p780.
- **p781 has no tail of mine.** It opens with the end of the XXXII intro ("*cantari solita, et superius declarata …*",
  T8's), then XXXII verse and VERS. 1.

## Key sequence per prose (every key appears once, all rising)

- XXVI: none on my pages (XXVI:45's tail is T6's).
- XXVII: 1, 15, 25, 41
- XXVIII: 11, 19, 22, 34, 43
- XXIX: 1-2, 12-13, 18, 24, 40-41
- XXX: 3, 5, 22-23, 25, 33, 37-38, **45**, 50, 57
- XXXI: 13, 33, 45-46, 50-51, 55

There are no slips: every key's lemma begins on the line its number names. Printed range forms are XXIX "VERS. 1-2.",
"12-13.", "40-41."; XXX "22-23.", "37-38."; XXXI "45-46.", "50-51.". XXX:3's lemma runs onto line 4, and XXIX:24's
runs onto line 25. Both keys print the line the lemma starts on.

## Notes per page vs census

| page | my keys | census | match |
|---|---|---|---|
| 774 | XXVII 1, 15, 25 | XXVII 1, 15, ~25 | yes. The key is VERS. 25, clear in u0 and ours and faded only in cur |
| 775 | XXVII 41; XXVIII 11 | same | yes |
| 776 | XXVIII 19, 22, 34, 43 | same | yes |
| 777 | XXIX 1-2, 12-13, 18, 24, 40-41 | same | yes |
| 778 | XXX 3, 5, 22-23, 25, 33, 37-38 | XXX 3, 5, 22-23, ~25, 33, 37-38 | yes. VERS. 25 is clear in u0 and ours |
| 779 | XXX **45**, 50, 57; XXXI 13 | XXX **43**, 50, 57; XXXI 13 | **census wrong:** the plate prints VERS. 45 (u0 600 + ours). The lemma *Currunt rotis, volant alis* is TEI line 45, and the numeral 45 stands on that line. PROSE-TABLE repeats the 43. |
| 780 | XXXI 33, 45-46, 50-51, 55 | same | yes |

28 keys in all.

Two further census corrections:
- **Verse spans:**
  - p774 carries XXVI 47–60 and XXVII 1–29 (census XXVI 46–60, XXVII 1–28).
  - p778 carries XXX 1–39 (census 1–38).
  - p779 carries XXX 40–72 and XXXI 1–29 (census XXX 39–72, XXXI 1–27).
  - p780 starts at XXXI 30 (census 28).
- **cur on p780:** the census marks cur's right col as clipped, but cur's right-col line ends are complete at 300 dpi.

## Words per page (physical, tails assigned to the page they print on) vs census `comm_words_est`

| page | words | census | Δ |
|---|---|---|---|
| 774 | 366 | 420 | −13% |
| 775 | 500 | 542 | −8% |
| 776 | 586 | 540 | +9% |
| 777 | 523 | 563 | −7% |
| 778 | 486 | 490 | −1% |
| 779 | 348 | 382 | −9% |
| 780 | 561 | 430 | **+30%** |

Total transcribed in `T7.tsv`: **3,370 words** (T6's tail is excluded; my tails are included).

**Why p780 is +30%.** The commentary fills about 37 lines of the left col and 42 of the right, roughly 75 lines in all.
The census's 66 lines and 6.5 words a line understate that. Every key on the page is accounted for, each note was read
end to end in two copies, and the right col ends with XXXI:55's last words "*præmio et gloria.*". The excess is the
census estimate, not a stray block.

## OPEN items

**None.** Every word stands on at least two copies, with three exceptions where cur and ours both clip a column edge
and u0 alone stands for a letter (T4-R2):
- left col of p775 and p779: first letters;
- right col of p776: final letters.

In each of those cases the word is certain from its other letters, and no sic or cj rests on a u0-only letter.

## Plate oddities carried as printed in the commentary (not TEI matters, but the stint should know)

- **XXVII:15:** *iilam* (u0 + ours 600). *Psal. XLVIII* and *Psal. LXXXIV* (Vulgate LXXXIII).
- **XXVII:41:**
  - *Amos …* cited as *(Tob. II)*;
  - *si quidem* in two words;
  - capital *Unde* after a comma;
  - no closing » after *(Prov. I)*.
- **XXVIII:11:**
  - *est que* in two words;
  - ***facta***: sense wants *falsa*. It is a real word, so it is **flagged** for the coordinator.
  - no closing » after *(Matth. XI)*;
  - *pietati* in the quoted verse.
- **XXVIII:22:** *Id est* (sense *Id ex*). *(cap. II)* for Luke 3.
- **XXVIII:34:** *Salominis*; *humano* (sense *humana*).
- **XXVIII:43:**
  - *assseruerit* (three s);
  - *quantitate*;
  - *ambulentem*;
  - *Christus qui propheta esse putabant*;
  - *accommodari* (sense *accommodatiori*).
- **XXIX:12-13:** *quoniam pacto* (sense *quonam*).
- **XXIX:24:** the lemma prints *sub quadri **forma***, but verse line 25 prints *Sub quadri **figura***. Carried as printed.
  Also *in prosa. Inventionis* (a point inside the title).
- **XXX:37-38:** *(Joan. II)* for John 1; *(Matth. XVII)* for Matthew 22.
- **XXX:45:** *Hoc est visione* (sense *ex visione*), *nota una* (Vulgate *rota una*), *jungebuntur*.
- **XXXI:33:** the book title *De cœlesti hierarchia* is set in roman, and *theoria* in italic, as printed.
- **Broken sorts restored under T2-1** (in every case the visible strokes admit only one word, and each is listed in its
  row's remark): *medio*, *atriis*, *beatus*, *lumine*, *Prov.*, *Nulli*, *pietate*, *Matthæus* (XXVIII:22), *IV*
  (XXX:5), *habebant*, *diversitatem* (XXXI:45-46, printed with a broken d as "civersitatem").

## Plate vs TEI: verse, introductions, heads (20 items)

All copies are one printing (W2). "x3" means u0, ours and cur all agree.

### TEI wrong, plate sound: patch the TEI (14)

| # | where | TEI | plate | witnesses |
|---|---|---|---|---|
| 1 | XXVI 58 (1507) | *Pro servis prece sedula,* | *… sedula.* | u0 600 + ours 600 |
| 2 | XXVII intro (1507) | *gloria.* | *gloria,* | u0 + ours |
| 3 | XXVII intro | *Jesuralem* | *Jerusalem* | u0 + ours |
| 4 | **XXVII 25 (1508)** | *Quam mens humana caper* | *… **capere*** | u0 600 + ours. The lemma of VERS. 25 also prints *capere* |
| 5 | XXVIII 19 (1511) | *Non arunde levitatis,* | *Non **arundo** levitatis.* | u0 600 + ours (verse and lemma) |
| 6 | XXVIII 30 | *Regis et adulterae.* | *Regis et adulteræ,* | u0 600 + ours |
| 7 | XXIX intro (1512–13) | *sextum, Interdum* | *sextum. Interdum* | u0 600 + ours |
| 8 | XXIX 34 (1514) | *Virga potentiae.* | *Virga potentiæ* (no point) | u0 600 + ours |
| 9 | XXX 21 (1516) | *Hi sunt Marcus, et Matthaeum* | *… et **Matthæus*** | u0 600 + ours 600 |
| 10 | XXX 30 | *Ut praemonstrat in Scriptura.* | *… Scriptura,* | u0 600 + ours |
| 11 | XXX numeral (1517) | `n="10"` on line 40 | **40** beside line 40 *Puriori lumine.* | x3. **PENDING C4 settled: patch to `n="40"`** |
| 12 | **head XXXI (1517)** | `XXXI DE SANCTO MICHAELE` | `XXXI.` / `DE SANCTO MICHAELE` (**no** final stop on the subtitle) | u0 600 + ours 600. PENDING A proposed `DE SANCTO MICHAELE.`, but the plate has no stop. Patch to `XXXI. DE SANCTO MICHAELE` (same shape as T3's XI head) |
| 13 | XXXI 20 (1518) | *Pax in terra, pax in coelis.* | *… cœlis,* | u0 600 + ours 600 |
| 14 | XXXI 57 (1520) | *Conformet coelestium* | *Conformet cœlestium.* | u0 600 + ours 600 |

### Plate prints a misprint (Migne's type, W2): patch the TEI to the plate; marker class is the stint's (T4-R3)

| # | where | TEI | plate | witnesses |
|---|---|---|---|---|
| 15 | XXVII intro (1507C, the second occurrence) | *cuivis tamen aliorum Ecclesiae doctorum* | *… aliorum **Ecelesiæ** doctorum* | u0 600 + ours 600. The first occurrence, *sacris Ecclesiæ catholicæ*, prints clean |
| 16 | **XXVIII 23 (1511)** | *Vocans legis transgressores* | *… **trangressores*** | u0 600 + ours 600 + cur. **PENDING C1/C2 settled: Migne's misprint** |
| 17 | **XXX 28 (1516)** | *Quem plasmavit, homine.* | ***Quam** plasmavit, homine.* | u0 600 + ours 600 (x3 in the census). PENDING C1 called this "patch". **The patch is right, but the class is Migne's misprint, not a TEI error.** *Quam* is a real word that the grammar rejects (*Quem* refers back to the man), so the stint will need a sic/cj |
| 18 | **XXXI 65 (1520)** | *Angelisque sociat* | ***Angelique** sociat* | **x3 at 600 dpi.** New: not in PENDING. The subject is *devotio* (*Deo nos conciliat, / Angelisque sociat / Sincera devotio*), so the dative *Angelisque* is required. The TEI's reading is a silent correction |
| 19 | XXXII intro (1520, **T8's prose on my page**) | *in solemnitate paschali decantari* | *paschalti de-\|cantari* | **x3 at 600 dpi.** New: not in PENDING. Passed to T8 / the coordinator |

### Numerals (TEI `n=`)

- **20. XXVI line 55 (1507):** the plate prints **35** beside *Sic triumphavit hodie,* (u0 600 + ours 600). The TEI has
  `n="55"`. This is the plate's own numeral slip, the same class as IV 30/35. By the PENDING rule the plate's slips are
  kept as the TEI has them, so **no patch**. P3 ("the plate's numerals win") would instead write 35. **Ruling wanted**,
  see below.
- XXX line 40: TEI `n="10"`, plate 40. See row 11.
- Every other numeral in my range sits where the TEI puts it: XXVI 50, 60; XXVII 5–60; XXVIII 5–50; XXIX 5–45;
  XXX 5–35, 45–70; XXXI 5–75.

### Checked and found identical to the TEI

- XXVI 47–60 (apart from row 1);
- the XXVII head, the XXVII intro (apart from rows 2, 3, 15) and XXVII 1–60 (apart from row 4);
- the XXVIII head and intro, and XXVIII 1–54 (apart from rows 5, 6, 16);
- the XXIX head, the XXIX intro (apart from row 7) and XXIX 1–48 (apart from row 8);
- the XXX head and intro, and XXX 1–72 (apart from rows 9, 10, 11, 17);
- the XXXI intro and XXXI 1–76 (apart from rows 12, 13, 14, 18);
- the XXXII head *XXXII.* / *DE SANCTO DIONYSIO.*

Ligature spelling (TEI ae/oe, plate æ/œ) is not counted. *Chosroe* (XXIX 17) and *Michaelem* / *Michaelis*
(XXXI 7, 19) print with plain oe/ae, and `T7-stanzas.tsv` keeps them so.

## Verse structure and indent thresholds

Indent is the left edge of the first word (marginal numeral excluded) on the u0 300 dpi render. It is measured against
the local flush edge of the same column, because the scans are slightly skewed (flush drifts up to 10 px down a column).
Thresholds as T3: **level 0 when the offset is under 12 px, level 1 at 12–55 px, level 2 above 55 px.**

Measured values:
- flush lines: 0–10 px;
- stanza indent: +35 to +48 px.

No line in my range reaches level 2. In all, 220 lines are level 0 and 104 are level 1.

**Agreement with the TEI:** every measured level-1 line carries `rend="indent"` or `indent="1"` in the TEI, and every
level-0 line carries neither. There are **0 disagreements across 324 lines.**

**PENDING B (XXVI, XXIX).** The TEI's indent attributes are right in both proses. What is wrong is only that the stanzas
are not split into `<p>` units. The plate stanzas are:
- **XXVI 47–60:** couplets. Every odd line (47, 49 … 59) is a stanza start.
- **XXIX:** irregular. Stanzas start at lines 1, 3, 5, 7, 10, 12, 15, 18, 21, 26, 31, 33, 35, 37, 42, 45. That gives
  stanzas of 2, 2, 2, 3, 2, 3, 3, 3, 5, 5, 2, 2, 2, 5, 3, 4 lines. Line 39 *Tu scala, tu ratis* is flush and continues
  the stanza begun at 37.
- So the B patch is one `<p>` per indented line, with no attribute changes.

## Rulings wanted

1. **XXVI numeral 35 beside line 55:** keep the TEI's `n="55"` (the PENDING rule for plate slips) or write the plate's 35
   (P3)? `T7-stanzas.tsv` records the plate: `marginal_numeral` 35.
2. **XXXI 65 *Angelique*** (x3, new) and **XXX 28 *Quam***: both are Migne's misprints that the TEI silently corrects.
   Under W2 the TEI is patched to the plate and the stint marks them. Please confirm the class, since PENDING had *Quam*
   as a plain patch.
3. **XXXII intro *paschalti*** (x3, on p780): it is in T8's prose. Please route it to T8 and the patch list.
4. **XXVIII:11 *facta*** (sense *falsa*, a real word, x3): the stint should know. I entered no conjecture.
5. **Census/PROSE-TABLE XXX key 43 → 45:** correct both tables. The anchor is line 45.
6. **Head XXXI:** the plate has no stop after *MICHAELE*. PENDING A's proposed `DE SANCTO MICHAELE.` should drop the stop.
