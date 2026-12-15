# T3 REPORT: PDF pp. 746–752 (cur/ours map), PL 196 cols 1451–1464, proses VIII–XIII

Agent T3, 2026-12-15. Outputs: `T3.tsv` (33 notes), `T3-stanzas.tsv` (272 verse-line rows). Scratch renders are in
`/private/tmp/claude-501/s/143311969742/scratchpad/a7-T3/`.

## Copies and corners

All pages were rendered at 300 dpi in u0 (pdf page = cur page + 2), cur and ours. Doubtful letters were re-read at 600 dpi.
Corners were read first on every page, in all three copies. They match the map on every page, so nothing needed
re-calibrating.

| cur/ours p. | u0 p. | corners (all copies) | primary + collation copies used |
|---|---|---|---|
| 746 | 748 | 1451 / 1452 | u0; left col ours, right col cur (ours clips the right edge). 600 dpi: u0, ours |
| 747 | 749 | 1453 / 1454 | u0; left col cur (ours clips the left edge), right col ours. 600 dpi: u0, cur, ours |
| 748 | 750 | 1455 / 1456 | u0; cur (clean) on both cols. 600 dpi: u0, ours, cur |
| 749 | 751 | 1457 / 1458 | u0; left col ours (cur clips the left margin), right col cur + ours. 600 dpi: u0, cur, ours |
| 750 | 752 | 1459 / 1460 | u0; ours on both cols (cur faded/clipped on XII). 600 dpi: u0, ours |
| 751 | 753 | 1461 / 1462 | u0; ours on both cols, cur 600 for the faded spots. 600 dpi: u0, ours, cur |
| 752 | 754 | 1463 / 1464 | u0; ours on both cols. Running head prints *ADAMI DE S. VICTORE.* (other pages: *ADAMI A S. VICTORE*) |
| 753 (top only) | 755 | 1465 / 1466 | u0 + ours, for the tail of XIII:7 only |

s262 was not needed. Time: one session of about 2.5 hours.

## Boundary notes

- **Tail on my first page that belongs to T2** (it sits at the top of p746 left col, before VERS. 59). I skipped it. It runs
  from "*est summopere, ut hanc Dei filiationem susceptam in baptismo*" to "*A qua nos sua benignitate præservet spiritus
  totius bonitatis. Amen.*" (≈133 words).
- **Tails I transcribed** (key on my page): IX:29 (746 to 747), XII:11 (750 to 751), XII:37 (751 to 752), and XIII:7
  (752 to the top of 753: "*hic Vetus Testamentum dicitur … per ea signatæ.*", 27 words). X:6 (747) ends on its own
  page: p748 opens with VERS. 12. XI:34 (749) also ends on its page: p750 opens with VERS. 38, 39.

## Key sequence per prose (every key appears once, all rising)

- VIII: 59
- IX: 1, 7, 29, 41
- X: 6, 12, 31, 40
- XI: 7, 10, 16, 20-21, 29, 34, 38-39, 40
- XII: 1, 7, 11, 14, 19, 25, 29, **35**, 37, 41, 46, 54, 57
- XIII: 1, 3, 7

Slips and printed key forms:
- **XII:35 is a slip.** The key reads "VERS. 35." (u0 and ours at 600 dpi), but its lemma *Multiplex est, singularis, una*
  is verse line 33. The marginal numeral 35 stands two lines lower, on *Omnis ævi sexus*. The key is carried as printed,
  with the crux in `anchor_in_our_latin`.
- XI:38-39 is printed "VERS. 38, 39." (comma, not hyphen). It is written `XI:38-39` and the remark records the printed form.
- XII:7 is printed "VERS. 7 —" without the point.
- Every other key's lemma sits on the line its number names.
- PROSE-TABLE lists IX keys as "7? 29 41" and misses IX:1. The census for p746 has it. Both are right on the plate: IX:1
  exists, and the lemma of IX:7 (*Lex præcessit in figura*) is legible in u0 and ours.

## Notes per page vs census

Every page matches the census key list exactly: 746 (VIII 59; IX 1, 7, 29), 747 (IX 41; X 6), 748 (X 12, 31, 40),
749 (XI 7, 10, 16, 20-21, 29, 34), 750 (XI 38-39, 40; XII 1, 7, 11), 751 (XII 14, 19, 25, 29, 35, 37),
752 (XII 41, 46, 54, 57; XIII 1, 3, 7). 33 keys in all.

## Words per page (physical, tails assigned to the page they print on) vs census `comm_words_est`

| page | words | census | Δ |
|---|---|---|---|
| 746 | 557 (incl. T2's 133-word tail) | 530 | +5% |
| 747 | 505 | 582 | −13% |
| 748 | 244 | 317 | **−23%** |
| 749 | 715 | 741 | −4% |
| 750 | 552 | 532 | +4% |
| 751 | 820 | 788 | +4% |
| 752 | 620 | 620 | 0% |

Total transcribed in `T3.tsv`: **3,906 words** (T2's tail excluded, my tails included).

- **p748, −23%:** the lower block is only about 18 lines per column (36 in all), not the census's 49, so 6.47 words a
  line overstates it. Every key is accounted for, and the page ends with X:40 complete before the XI intro.
- **p747, −13%:** within tolerance. The IX/X split leaves a large white gap under the IX verse.

## OPEN items (illegible in both copies)

**None.** Every word stands on at least two copies.

## Plate oddities carried as printed in the commentary (not TEI matters, but the stint should know)

- **IX:7** "*A tertio versu usque a decimum*" (sense *ad*). Same in u0 and cur.
- **IX:29** "*Vox tonitrui … contremuit terra (Psal. LXXVI).*" has no closing ». cur prints *siguorum* (a fouled n);
  u0 and ours print *signorum*, which is transcribed.
- **X:6** "*(ut Pauli verbis utar (Rom. X) dives*": one parenthesis is never closed.
- **XI:16** "*non minor est virtus et **pœnitentia** in Patre*". All three copies (u0 and cur at 600 dpi), so it is
  Migne's type. Sense wants *potentia*, which the note itself uses two sentences later. Carried; **flagged for the
  coordinator**.
- **XI:20-21** "*» Ergo et Pater, unum sumus (Joan. X). »*". The plate prints **Ergo** (Vulgate *Ego*) and an opening ».
  All copies agree. Carried.
- **XI:29** "*ut habet Evangelium, **e-**|Filius etiam Patrem*". The line ends "e-", which is not a word-break: sense wants
  *et*. Confirmed in u0 and cur at 600 dpi, and in ours. I did not rejoin it; it is carried as `e- Filius`. **Ruling
  wanted** on how the TSV should carry it.
- **XI:38-39** "*omnes affectus*" (sense *effectus*), and XI:40 "*Nihilo secius ipse tres personæ*". Both as printed.
- **XII:1** has an unquoted Canticle clause (*Ascensum purpureum media charitate constravit*). XII:7 prints *batismum*
  and *tentionum*. XII:29 has "*Dominus potens in prælio (Psal. XXIII). »*" with no opening «. XII:19 ends
  "*(cap. II). »*" with no opening «. XII:37 has "*(ut tertius liber Regum meminit (cap. X) figura*", unbalanced.
  XII:35 prints *fluorem*. All as printed.
- **XII:19** u0 prints *Senesi* (a broken G). Ours and cur at 600 dpi print *Genesi*, which is transcribed.
- **IX:1** "*(I Cor. I)*": the *o* of *Cor.* is a damaged sort in u0 and ours. The letter shape is still an o.
- **X:12** carries one hexameter set off by the plate: `*Stabilisque manens, dat cuncta moveri,* / ut canit Boetius …`
- Capital *Illa* after a comma twice in IX:7 (u0 at 600 dpi and cur), carried. Ligatures æ/œ are kept, as is the plate's
  odd spacing in "*nomina ,persona*", normalised to "*nomina, persona*".

## Plate vs TEI: verse, introductions, heads (19 items)

All copies are one printing (W2). "x3" means u0, ours and cur all agree.

### TEI wrong, plate sound: patch the TEI (12)

| # | where | TEI | plate | witnesses |
|---|---|---|---|---|
| 1 | IX intro (1451) | *Adam de Sancto Victore* | *Adam de sancto Victore* | u0 + ours (600) |
| 2 | IX intro | *ipsiusque, novae legis* | *ipsiusque novæ legis* (no comma) | u0 + ours (600) |
| 3 | IX intro | *jubilaeum Judaeorum* | *jubilæum judeorum* | u0 + ours + cur |
| 4 | IX 9 (1452) | *Lumen evangelicum.* | *Lumen Evangelicum.* | x3 |
| 5 | IX 12 | *Prodeat in publicum* | *Prodeat in publicum.* | x3 |
| 6 | X 10 (1454) | *Cuncta reples, cuncta foves* | *… foves.* | u0 + ours |
| 7 | **X 17 (1455)** | *Tu peccatum et peccati* | ***Te** peccatum et peccati* | u0 600 + ours + cur. **PENDING C1 "X ~14": settled, patch** (it is TEI line 17, not 14) |
| 8 | XI head (1456) | *XI. DE SANCTA TRINITATE.* | *DE SANCTA TRINITATE* (no final stop) | u0 600 + ours (cur faint) |
| 9 | XI intro (1456) | *ex Symbolo Athanasii* | *ex symbolo Athanasii* | u0 + cur 600 |
| 10 | XI 5, 7, 13, 23 (1457–8) | *differentes* / *relative,* / *posse,* / *lumen.* | *differentes.* / *relative.* / *posse.* / *lumen,* | x3 (5, 7, 13); u0 + cur (23) |
| 11 | **XI 51 (1459)** | *Insolerter regia.* | ***Insolenter** regia.* | u0 600 + ours 600 + cur. **PENDING C1 "XI 49": settled, patch** (TEI line 51) |
| 12 | XII intro (1460) | *rhythmicae **menturae** legem*; *unaquaeque **earum** decem* | *rhythmicæ **mensuræ** legem*; *unaquæque **eorum** decem* | u0 600 + ours + cur |
| — | XII 10 (1460) | *lætatur gratia.* | *lætatur gratia,* | u0 600 + ours 600 |

### Numerals (TEI `n=`)

- **XI n=43 on the 45th line:** the plate prints **45** beside line 45, *Excedit ingenia.* (u0, ours, cur). This is a
  TEI error, and by P3 the plate wins: patch `n="43"` to `n="45"`. **PENDING C4 item settled.**
- Every other numeral in my range sits where the TEI puts it: VIII 60, 65; IX 5–50; X 15–75; XI 5–60; XII 5–60;
  XIII 5. There are no plate slips.

### Plate prints a misprint (Migne's type, W2): no patch, `[sic:]` per R5

| where | TEI | plate | witnesses |
|---|---|---|---|
| **XII 37 (1462)** | *Haec signata Jordanis fluctibus.* | *Hæc signata **Jordana** fluctibus.* | u0, ours, cur all at **600 dpi**. The commentary lemma VERS. 37 prints *Jordanis*. |
| **XII 38 (1462)** | *Haec quae venit a terrae finibus:* | *Hæc **qui** venit a terræ finibus :* | u0, ours, cur all at **600 dpi** |

Under W2 these two (from the pilot five) are plate text: patch the TEI to the plate and mark the English `[sic:]`.
The 600 dpi read on two copies (three, in fact) is now done; recording it in `data/plate-reads.json` is not mine to do.

### P2 / typographic

- **XII 4:** TEI *Haleulia.* (sic), plate ***Halelu ia.*** as two words with a gap, set at the second-level indent.
  u0 and ours at 600 dpi. The commentary of XII:1 also prints *halelu ia*. The TEI spelling *Haleulia* is itself a
  digitisation error, so patch it to the plate form per P2.

### Copy variance only (not a TEI matter)

- XI 3: cur prints *reverentia,* while u0 and ours print *reverentia.* (= TEI).
- X 27 *præsentia* and X 24 *scientiæ* carry broken sorts in all three copies. The letters are clear and the TEI is right.

### Checked and found identical to the TEI

IX 1–54 (apart from rows 4–5), X intro, X 1–76 (apart from rows 6–7), XI intro (apart from 8–9), XI 1–60 (apart from
10–11), XII 1–64 (apart from those listed), the XIII head, XIII intro and XIII 1–7.

## Verse structure and indent thresholds

Indent is measured as the left edge of the first word (marginal numeral excluded) on the u0 300 dpi render. The offset
is taken against the local flush edge of the same column, since the scans are slightly skewed. Thresholds: **level 0 when
the offset is under 12 px, level 1 at 12–55 px, level 2 above 55 px.**

Measured values:
- stanza indent: +33 to +38 px
- XII 4th-line close: +95 to +106 px
- XII 64 *Electorum. Amen.*: +95 px

Patterns:
- **VIII–XI, XIII:** one indent level. The first line of every stanza is at level 1 and the rest are flush. This agrees
  with the TEI `rend="indent"` / `indent="1"` placement throughout.
- **XII:** two levels. The first line of each stanza is at level 1, lines 2–3 are flush, and the short fourth line
  (*Halelu ia.*, *Ecclesiam.*, *Felix dicta.* …) is at **level 2**. That confirms PENDING B's XII row: add `indent2` on
  every fourth line, 16 of them. In stanza 1 only, line 2 (*Cœtus omnis…*) is also at level 1, as the TEI has it.

Anomalies:
- **IX 1–2** (*Simplex in essentia / Septiformis gratia*, the left col under the intro) are both set at +24 px, so both
  measure level 1. Line 2 is not a stanza start, though, and in the TEI neither line carries an indent. Line 3 (right
  col) is flush. I recorded what I measured.
- **X 76** *Amen.* stands at +56 px, which is level 2 by threshold. It is only about 24 px deeper than the stanza indent,
  so read it as a short closing line set deeper rather than a true level 2.

## Rulings wanted

1. **XI:29 "e-"**: carry `e- Filius` as printed (as now), or render it some other way in the cl layer? Sense is *et*.
2. **XI:16 *pœnitentia*** (x3), a misprint for *potentia*: the stint needs to know; no conjecture is entered.
3. **XII:35 key slip** (35 printed for line 33): confirm `note_no XII:35` with the crux, and that the injector anchors it
   at line 33.
4. **IX 1–2 indent** (both lines at level 1): stanzas.tsv follows the plate; confirm that the patch should too.
