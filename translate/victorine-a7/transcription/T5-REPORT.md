# T5 REPORT: PDF pp. 760–766 (cur/ours map), PL 196 cols 1479–1492, proses XVII–XXII

Agent T5, 2026-12-15. Outputs: `T5.tsv` (37 notes), `T5-stanzas.tsv` (313 verse-line rows). Scratch renders are in
`/private/tmp/claude-501/s/143311969742/scratchpad/a7-T5/`.

## Copies and corners

All pages were rendered at 300 dpi in u0 (pdf page = cur page + 2), cur and ours. Doubtful letters were re-read at 600 dpi.
Corners were read first on every page, in all three copies. They match the map on every page.

| cur/ours p. | u0 p. | corners | primary + collation copies used |
|---|---|---|---|
| 760 | 762 | 1479 / 1480 | u0; ours both cols, cur for checks. 600 dpi: u0, ours |
| 761 | 763 | 1481 / **148** | u0; ours, cur. 600 dpi: u0, ours, cur. The right corner prints "148" in u0, ours and cur alike (last digit not printed or broken off); s262 prints 1482. Content and sequence fix it as 1482 |
| 762 | 764 | 1483 / 1484 | u0; ours, cur. 600 dpi: u0, ours, cur |
| 763 | 765 | 1485 / 1486 | u0; ours. 600 dpi: u0, ours |
| 764 | 766 | 1487 / 1488 | u0; ours, cur (clean). 600 dpi: u0, ours |
| 765 | 767 | 1489 / 1490 | u0; ours. 600 dpi: u0, ours |
| 766 | 768 | 1491 / 1492 | u0; left col ours; right col ours (clips the right edge) + cur (lower right washed). 600 dpi: u0, ours, cur |
| 767 (top only) | 769 | 1493 / 1494 | u0 + ours, for the tail of XXII:19 only |

Running heads: *ADAMI A S. VICTORE* (even), *SEQUENTIÆ* (odd).

**s262 (`w-s262`, pdf page = cur + 73 here: p834 = 1481/82 … p839 = 1491/92) was also consulted, and it is a different
setting**: commentary line breaks differ from the other three copies, column contents are the same. See "s262" below.

Time: about 4 hours over two context windows.

## Boundary notes

- **No T4 tail on p760.** The commentary of p760 opens directly with "VERS. 82. — *Ustulatum corpus igne.*" (XVII:82).
  Nothing above it belongs to an earlier key.
- **Tails I transcribed** (key on my page): XVIII:37 (760 to 761), XIX:25 (761 to 762), XX:4 (762 to 763), XX:43 (763 to
  764), XX:82 (764 to 765), XXI:44 (765 to 766), and XXII:19 (766 to the top of 767: "*multi ex habitatoribus Liddæ
  civitatis conversi sunt ad Dominum (*Act.* IX). »*", 12 words). p767 then opens VERS. 27 (T6's).

## Key sequence per prose (every key appears once, all rising)

- XVII: 82
- XVIII: 7, 13, 18, 25, 31, 37, 52
- XIX: 2, 8, 15, 19, 25, 28, 31, 34, 37
- XX: 4, 11, 25, 30, 34, 37, 43, 49, 52, 60, 71, 82
- XXI: 5, 16, 27, 44, 54, 63
- XXII: 1, 19

Every key's lemma sits on the line its number names. **No slips.** Printed forms: XVIII:31 is "VERS. 31 —" (no point);
XXII:19 is "VERS.19.—" (no spaces). The census's faded keys (XVIII 25?, XIX 8, XX 4?, XX 11, XX 25, and the "several
faded" XXII keys on p766) are all legible in u0 and ours. PROSE-TABLE's XXII key list (27? 33 40 53 67) omits XXII:1 and
XXII:19; both are on the plate at 1492.

## Notes per page vs census

Every page matches the census key list: 760 (XVII 82; XVIII 7, 13, 18, 25, 31, 37), 761 (XVIII 52; XIX 2, 8, 15, 19,
25), 762 (XIX 28, 31, 34, 37; XX 4), 763 (XX 11, 25, 30, 34, 37, 43), 764 (XX 49, 52, 60, 71, 82), 765 (XXI 5, 16, 27,
44), 766 (XXI 54, 63; XXII 1, 19 — the census left the XXII keys unnamed). 37 keys in all.

## Words per page (physical, tails assigned to the page they print on) vs census `comm_words_est`

| page | words | census | Δ |
|---|---|---|---|
| 760 | 417 | 446 | −7% |
| 761 | 511 | 523 | −2% |
| 762 | 584 | 560 | +4% |
| 763 | 704 | 710 | −1% |
| 764 | 665 | 703 | −5% |
| 765 | 440 | 461 | −5% |
| 766 | 501 | 511 | −2% |
| 767 (tail) | 12 | — | |

Total transcribed in `T5.tsv`: **3,834 words** (key-less note text; `/` verse separators not counted). All pages within
tolerance.

## OPEN items (illegible in both copies)

**None.** Every word stands on at least two copies.

## Plate oddities carried as printed in the commentary (not TEI matters)

- XVIII:18 *contrictus*; XVIII:31 *stutitia*; XVIII:37 (*Rom.* II)
- XIX:2 "ut scribit Hieronymus ad Dardanum": underinked/broken type in u0, ours and cur; restored per T2-1 (only one
  reading fits the strokes; s262 prints it clean)
- XIX:15 *nomeu*; XIX:31 (*Judic.* IV) (s262: VI); XIX:34 (*Num.* XXVII) without a stop (s262 has one)
- XX:4 *interminali*; XX:30 closes on an opening «; XX:37 *agui*, *irrationem*; XX:52 *pariem*;
  XX:71 *gemine*, *referende*, *deceptam*; XX:82 « *Nox Diei*
- XXI:27 (*Mala.* XXXII)
- XXI:44 "(*ibid.*) »" with no stop before the guillemet
- XXI:54 *penultinam* (twice, for *penultimam*); "auctorpenultinam" printed fused in ours and u0 — written with a space,
  since it is two words run together at normal spacing in the middle of a line (flag: if the coordinator wants fusions
  kept, restore it); *rhythmicæ* printed "rhy hmicæ" with the t missing (u0, ours): restored per T2-1; comma before
  "Verum" (sentence break) carried
- XXI:63 *hic ei hæc* (for *et*), *subtantivum*; points before lower-case "cui" and "qui" carried (u0 600; ours clips
  the line ends, cur washed)
- XXII:1 *dommos* (Virgil's *dominos*); « *Ergo sum* pastor bonus (for *Ego*); (*Joan.* XI) for *Joan.* XXI
- XXII:19 "(Act. III)" set roman, not italic; the quotation's « opens before "Aurum" and closes after "Deum (Act. III)."
  with no close after "ambula"; "Ænea, sanet te…" unquoted

## Plate vs TEI: verse, introductions, heads (17 letter-level + 12 punctuation)

Every item is on two copies (u0 + ours at 600 dpi unless noted).

### TEI wrong, plate sound: patch the TEI

| prose line | TEI | plate | note |
|---|---|---|---|
| XVIII 2 | Triumphale | **Triumphante** | pending item, settled |
| XVIII 32 | Causa | **Causas** | u0, ours 600; cur 300 |
| XIX 21 | virorem | **virorum** | pending item, settled |
| XX 31 | sacramenta | **sacramento** | |
| XXI 40 | praenuntia | **prenuntia** | spelling |
| XXI intro | seinvicem | **se invicem** | spacing |

### Plate prints a misprint (Migne's type, W2): no patch

| prose line | TEI | plate | class |
|---|---|---|---|
| XIX 36 | Germinans | **Germinaus** | non-word → `[sic:]`; u0, ours, cur 600 |
| XXI 49 | silvestre | **sivestre** | non-word → `[sic:]` |
| XX 83 | Fac | **Eac** | non-word → `[sic:]`; pending item, settled |
| XXI 65 | triumphale | **triomphale** | non-word → `[sic:]`; pending item, settled |
| XIX 62 | Nec sic spernas | **Nec si spernas** | real word; u0, ours, cur 600 |
| XX 5 | ferum | **rerum** | real word; pending item, settled (TEI *ferum* is the better sense: "Hostem ferum superamus") |
| XXI intro | persimilis est illi | **persimilis et illi** | real word |
| XXI 28 | Datur | **Detur** | real word |
| XXII 6 | Ex Petri | **Ex petri** | lower case |
| XXII 16 | Fugit rete | **Figit rete** | real word; pending item, settled |
| XX 47 | lecythus | **lecytus** | spelling variant (commentary spells *lecytho*) |

### Punctuation (P2 / typographic)

XVII 83 "Terra, mari, fit insigne." (TEI no comma after *mari*); XIX 25 *signatus* no stop; XIX 51 *lucida* no stop;
XX 9 *melodia,*; XX 10 *discordet·* (raised point); XX 12 *symphonia,*; XXI 34 "Partum format non natura." (TEI comma);
XXI 37 *angustia,*; XXI 41 "Ardens fide verbo lucens," (TEI comma); XXI 45 *æterna·* (raised point); XXI 53
*muliere,*; XXII intro "Petri laudes promptam" (TEI comma after *laudes*).

### Checked and found identical to the TEI

All other verse lines (XVII 73–86, XVIII, XIX, XX, XXI, XXII 1–23), the XVIII, XIX, XX and XXI heads and intros apart from
the items above, and the XXII intro apart from the comma.

## s262: a corrected resetting, and apparently the TEI's source

s262 is not a fourth photograph of Migne's plate: its commentary lines break differently. Where it differs from u0/ours/cur
it is **corrected**: it prints *Germinans*, *Nec sic spernas*, (*Judic.* VI), (*Num.* XXVII). with a stop, a clean
"ut scribit Hieronymus", and the punctuation *melodia.* / *discordet.* / *symphonia.* — each time agreeing with the
Corpus Corporum TEI against the plate the other three copies share. So the TEI likely descends from this later setting.
Consequences: (a) TEI readings that match s262 and differ from the plate are press variants of a re-set edition, not
digitisation errors; (b) s262 is not a witness to Migne's plate letters and I did not use it for any letter, only to
locate content and the p761 corner.

## Verse structure and indent thresholds

Measured on u0 at 300 dpi, offset from the column's local flush edge, every printed verse line: level 0 under 12 px,
level 1 at 12–70 px, level 2 above 70 px. Observed offsets cluster at 0–8 px (flush) and 33–42 px (indent); one at 56.
No level-2 lines. Marginal numerals are printed every 5 lines and agree with TEI `n=` throughout. `first_words` give the
plate's spelling (æ/œ, and the plate readings above).

Anomalies against the TEI's `rend="indent"` stanza starts (all others match):
- **XVIII 31** *Verbum crucis protestatur*: TEI indents, the plate sets it **flush** (u0, ours).
- **XVIII 50** *Paulus, videt verum solem*: plate **indents** (+37) a line the TEI sets flush.
- XVIII 28 *Synagogas*: indent deeper than usual (+52/+56), still level 1.
- XX 1 and XXI 1 flush, as in the TEI. XXI 59 *Tuæ laudi* flush, XXI 60 indented, as in the TEI.

## Rulings wanted

1. **s262 / TEI source.** Does the press-variant rule (two clean printings differ → crux only) apply to plate-vs-TEI
   items where the TEI agrees with s262? It bears on *Germinaus*, *si*, the IV/VI and the punctuation items.
2. **Real-word misprints** *si*, *Detur*, *et* (intro), *petri*, *Figit*, *rerum*, *lecytus*: `[cj:]` or crux, given W2.
3. **Non-words** *Germinaus*, *sivestre*, *Eac*, *triomphale*: confirm `[sic:]`.
4. **XVIII 31 / XVIII 50** indents: follow the plate (as T5-stanzas.tsv does) or the TEI.
5. **XXI:54 "auctorpenultinam"**: I split it; say if fusions are to be carried.
6. **p761 corner "148"**: record as a plate defect, no action.
