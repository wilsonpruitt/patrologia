# T6 REPORT: PDF pp. 767–773 (cur/ours map), PL 196 cols 1493–1506, proses XXII–XXVI

Agent T6, 2026-12-15. Outputs: `T6.tsv` (33 notes) and `T6-stanzas.tsv` (354 verse-line rows). Scratch renders, crops
and per-page row files are in `/private/tmp/claude-501/s/143311969742/scratchpad/a7-T6/`.

## Copies and corners

Every page was rendered at 300 dpi in all three copies: u0 (pdf page = cur page + 2), cur and ours. Doubtful letters and
points were re-read at 600 dpi on two copies, usually u0 and cur. Ours was used where cur is pale. ours sits at a
different vertical offset, so fraction-based 600 dpi crops of it often missed the line and I fell back to cur.

Corners were read first on every page, in every copy. They match the map on every page, so nothing needed
re-calibrating.

| cur/ours p. | u0 p. | corners | notes |
|---|---|---|---|
| 767 | 769 | 1493 / 1494 | cur pale on key 27: read on u0 + ours |
| 768 | 770 | 1495 / 1496 | cur pale on lemmas 7, 13, 27: read on u0 + ours |
| 769 | 771 | 1497 / 1498 | |
| 770 | 772 | 1499 / 1500 | running head prints *ADAMI A S. VICTOBE* (sic, a broken R) in u0. Left column of cur badly faded: read on u0 + ours |
| 771 | 773 | 1501 / 1502 | the left edge of cur's right column is clipped: read on u0 + ours there |
| 772 | 774 | 1503 / 1504 | cur faded in three lines of XXV:28 and XXV:37: read on u0 + ours |
| 773 | 775 | 1505 / 1506 | foot: signature *PATROL. CXCVI.* (left) and *48* (right) |
| 774 (top only) | 776 | 1507 / 1508 | read for the tail of XXVI:45 only |

## Boundary notes

- **Tail at the top of p767 that belongs to T5.** It sits before VERS. 27, and I skipped it. It runs from "*multi ex
  habitatoribus Liddæ civitatis conversi*" to "*sunt ad Dominum (Act. IX). »*".
- **Tails I transcribed** (each key is on my page):
  - XXII:40 and XXIII:48: from the left column to the top of the right column.
  - XXIV:9 (769 to the top of 770), ending "*divinas resonabat laudes.*"
  - XXIV:42, XXV:8 and XXV:37: from the left column to the right column.
  - XXV:22 (771 to the top of 772): "*Sion quasi palma … multiformitas virtutum illius exprimitur.*"
  - XXV:58-59 (772 to the top of 773): "*Trinitatem sacrum … nostram carnem assumeret.*"
  - XXVI:29: the key and lemma are the last line of the left column; the body fills the top of the right column.
  - **XXVI:45** (773 to the top of 774): the key is the last line of p773. The tail is "*pellis hic metaphorice innuitur
    … in justitia et veritate, assumpsit.*", 60 words. It is followed on p774 by XXVII VERS. 1, which belongs to T7.

## Key sequence per prose (every key appears once, all rising)

- XXII: 27, 33, 40, 53, 67
- XXIII: 7, 10, 13, 19-20, 23, 27, 42, 48, 58-59, 78
- XXIV: 9, **15**, 31, 42, 53, 59, 71
- XXV: 8, 15, 22, 28, 37, 58-59
- XXVI: 11, 16, 25, 29, 45

Every lemma sits on the verse line its key names.

Printed key forms:
- XXIII:19-20, XXIII:58-59 and XXV:58-59 are printed with a hyphen.
- XXV:28 is printed "VERS. 28 —" without the point.

**Census correction:** PAGE-CENSUS p770 lists key "13". The plate prints **15** (u0 + ours at 600 dpi), and its lemma
*Plectri ministerio* is TEI line 15.

## Notes per page vs census

The key lists match the census on every page, once p770's 13 is corrected to 15:
- 767: XXII 27, 33, 40, 53, 67
- 768: XXIII 7, 10, 13, 19-20, 23, 27
- 769: XXIII 42, 48, 58-59, 78; XXIV 9
- 770: XXIV 15, 31, 42, 53, 59
- 771: XXIV 71; XXV 8, 15, 22
- 772: XXV 28, 37, 58-59
- 773: XXVI 11, 16, 25, 29, 45

33 keys in all.

## Words per page vs census `comm_words_est`

Words are counted physically: each tail is assigned to the page it prints on, and keys are not counted.

| page | words | census | Δ |
|---|---|---|---|
| 767 | 543 (excl. T5's tail) | 573 | −5% |
| 768 | 557 | 575 | −3% |
| 769 | 374 | 450 | −17% |
| 770 | 541 | 560 | −3% |
| 771 | 460 | 518 | −11% |
| 772 | 512 | 487 | +5% |
| 773 | 461 | 499 | −8% |
| 774 top | 60 | — | |

Total transcribed in `T6.tsv`: **3,508 words**. The −17% on p769 is a short commentary block under a full page of XXIII
and XXIV verse plus the XXIV intro. All its keys are accounted for, and the block ends at the page foot inside XXIV:9.

## OPEN items (illegible in both copies)

**None.** Every word stands on at least two copies.

## Restorations under T2-1 (broken type, one Latin word admitted)

- **XXII:53** *non*: the plate shows "ron" with a broken first sort.
- **XXIII:48** *virtus*.
- **XXIII:58-59** *morbo*.

Each restoration is also recorded in the row's `anchor_in_our_latin` remark.

## Plate oddities carried as printed in the commentary

All are recorded in each row's remark. Every one was seen on at least two copies, and the starred ones at 600 dpi.

- **XXIII:10** The lemma prints ***Itidem** saga, qui cortinæ.*, but the verse reads *Iidem*. The anchor is marked `no`
  (see the rulings below).
- **XXIII:13** The lemma prints *Hisunt*.
- **p768 commentary** *æditiores*, as printed (in the row text and its remark).
- **XXIII:42** The lemma prints *prœit* (verse: *præit*).
- **XXIII:58-59** *superstionum*.
- **XXIII:78** Virgil is printed as *Glebas invertit aratro..........*, with ten points.
- **XXIV:9** The lemma prints *dictilibus* (verse: *ductilibus*).
- **XXIV:15** The Martial couplet is set off by the plate and written with " / ". The note also has *surat*, *ujus* and
  *abblativum*.
- **XXIV:31** *ascendit*. There is no closing ».
- **XXIV:42** *Beatii*.
- **XXIV:53** *ei invenit*, *holaucausti*.
- **XXIV:71** *incenduntur*. The Gospel words inside the Gregory quotation are set in italic.
- **XXV:8** *Area virga primæ matris Evæ*, where the sequence's incipit is *Aurea virga* (u0 + ours at 600 dpi). It also
  has "*filias. (Cant. II).»*", with the stop inside.
- **XXV:15** The Jerome quotation has no guillemets, and the last quotation has no closing ». Also *spiritaliter*.
- **XXV:22** "*in monte Sion quasi palma*", with no comma across the page turn.
- **XXV:37** *ipse regum sedere*, *compositus suntque*.
- **XXV:58-59** *cænaculum* (with æ) and *diliget **cum*** (Vulgate *eum*), both at 600 dpi. *discubitorium* and
  *cænaculum* are set in italic.
- **XXVI:11** *iste **sanctos***. The antiphon *Vox sancti Bartholomæi …* is set in italic.
- **XXVI:25**
  - ***victute*** (sense *virtute*), read on u0, cur and ours at 600 dpi.
  - ***iberatus*** (sense *liberatus*): the line opens "iberatus" with no *l* and no stroke of one, on u0, cur and ours at
    600 dpi.
  - Neither is restored, because T2-1 needs visible strokes.
- **XXVI:29** *trigesimo octava*, *idolololatris*.

## Plate vs TEI: verse, introductions, heads

All copies are one printing (W2). Every row was read at 600 dpi on the copies named.

### TEI wrong, plate sound: patch the TEI

| # | where | TEI | plate | witnesses |
|---|---|---|---|---|
| 1 | XXII 26 (1493) | *prosequitur.* | *prosequitur,* | u0 + cur |
| 2 | XXII 58 (1494) | *perit.* | *perit* (no stop) | u0 + cur + ours |
| 3 | **XXIII 10 (1495)** | *Iidem saga, qui cortinae:* | *Iidem, saga qui cortinæ :* | x3. **PENDING C1 settled: patch** |
| 4 | XXIII 21 | *In spe* | *In Spe* | u0 + cur |
| 5 | XXIII 33 | *imperant,* | *imperant.* | u0 + cur |
| 6 | XXIII 65 (1497) | *obedit.* | *obedit :* | u0 + cur |
| 7 | XXIV intro (1498) | *fanornm* | *fanorum* | u0 + cur (a TEI digitisation error) |
| 8 | XXIV 21 (1499) | *incendia.* | *incendia,* | u0 + ours |
| 9 | XXV intro (1501) | *florum, fruticum* | *florum fruticum* (no comma) | u0 + cur |
| 10 | **XXV 33 (1503)** | *Vaporans dulcedinum.* | *Vaporans **dulcedinem**.* | u0 + cur. **PENDING "XXV 34" settled: patch.** It is TEI line 33 |
| 11 | XXV 37 | *Salomonis:* | *Salomonis ;* | u0 + cur |
| 12 | XXV 47 | *cæteris* | *cæteris.* | u0 + ours |
| 13 | XXV 62 (1504) | *hospitium.* | *hospitium,* | u0 + ours |
| 14 | XXV 78 | *gratis.* | *gratis,* | u0 + ours |

### Plate prints a misprint (Migne's type, W2): ruling wanted

| where | TEI | plate | witnesses |
|---|---|---|---|
| **XXIII 84-85 (1498)** | *Vincla nostrae pravitatis / Solvat vestrae potestatis* | *Vincla nostræ **potestatis** / Solvat vestræ **pravitatis*** | u0 + cur at 600 dpi (ours agrees) |
| **XXV 25 (1503)** | *Tu convallis humilis,* | *Tu convallis,* (**humilis** omitted) | u0 + cur at 600 dpi |

- **XXIII 84-85:** the exchanged nouns make nonsense on the plate. The TEI reading is the sense.
- **XXV 25:** the omission breaks the line's meter and its rhyme with the neighbouring lines.

`T6-stanzas.tsv` carries the plate's words for both.

### Report only, no patch

- **XXV intro** *ejus, Adam*: the mark is point-like in u0 and ours and a comma in cur. It is most likely a worn comma.
- **XXVI intro (1505)** *in **finati** desinentia* (sense *finali*), read on u0 + cur at 600 dpi. The TEI reads *finali*,
  so the TEI is sound and the plate has a misprint (Migne's type, W2). This is the same class as the two rows in the
  misprint table above, and the ruling on them should cover it.

### Copy variance only (not a TEI matter)

- XXII 59 *divina*: a blot in u0; cur and ours are clean.
- XXV 3: u0 has a stray hyphen mark, "*Vas-cœlestis*"; cur is clean.

### Numerals

Every marginal numeral sits where the TEI puts it, on multiples of 5:
- XXII 25–75
- XXIII 5–85
- XXIV 5–85
- XXV 5–80
- XXVI 5–45

There are no plate slips.

### Checked and found identical to the TEI

Every other line in my range matches the TEI:
- XXII 24–76
- the heads, intros and verse of XXIII (1–86), XXIV (1–88) and XXV (1–81)
- the XXVI head, intro and lines 1–46

## Verse structure and indent thresholds

Indent is measured as the left edge of the first word, with the marginal numeral excluded. The measurement is taken on
the u0 300 dpi render, against the local flush edge of the same column, with a skew term for columns that drift.
Thresholds are the same as T3's: **level 0 under 12 px, level 1 at 12–55 px, level 2 above 55 px.**

- The stanza indent measures **+34 to +43 px** throughout. Flush lines measure 0–6 px.
- No line in my range reaches level 2. There is one indent level in all five proses.
- The first line of every stanza is at level 1, and this agrees with the TEI `rend="indent"` / `indent="1"` placement,
  with two exceptions:
  - **XXIII 1** (*Roma Petro glorietur*) is indented on the plate but carries no TEI rend.
  - **XXV 1** (*Salve Mater Salvatoris*) is the same: indented on the plate, no TEI rend.
- **XXVI (PENDING B "irregular: read")**
  - For lines 1–46, the plate's indents fall exactly on the TEI rend lines: 1, 3, 4, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23,
    25, 29, 33, 37, 41 and 45.
  - So the "irregular" structure is the TEI's own, and the plate confirms it: couplets to line 24, then quatrains from
    25 to 44, then 45–46.
  - Lines 47–60 are on p774, which belongs to T7.
- **first_words** are given in the plate's spelling. They were taken from the TEI with ae/oe mechanically converted to
  æ/œ (every converted word is a ligature in Migne's setting). The plate readings above were then applied: XXII 26,
  XXIII 10, 21, 33, 84, 85, XXIV 21, XXV 25, 33, 47 and 62.

## Rulings wanted

1. **XXIII 84-85 noun swap.** The plate reads *potestatis / pravitatis*; the TEI reads *pravitatis / potestatis*. The
   plate's version is nonsense. Under W2 the plate text wins, so the TEI would be patched to the plate and the English
   would get a `[sic:]` or crux. Confirm, given that the plate reads against sense.
2. **XXV 25 *humilis* omitted on the plate.** The same question: patch the TEI to the plate and mark it, or keep the TEI
   with a note.
3. **XXIII:10 lemma *Itidem*.** The commentary lemma reads *Itidem*, against *Iidem* in the verse. The anchor is marked
   `no`; confirm that the injector should place the note at line 10 anyway.
4. **XXVI:25 *victute*, *iberatus*.** Both are carried unrestored, as printed, with no visible strokes of the missing
   letter. Confirm, or mark both `[sic:]`.
5. **XXIII 1 and XXV 1** are indented on the plate but have no TEI rend. Should the stanza patch add one?
