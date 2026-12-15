# 11514 pending TEI patches: stint S3 (chunks 0009–0013, cols 1481B–1512A)

These rows are filed under the brief's misprint rules (RUN "RULING W2 WITHDRAWN", R2/R5).
- Each row gives: where, TEI now, plate (u0/cur/ours), s262, class, and the proposed action.
- "TEI now" is our Latin twin as prep left it (`data/tei-patches/11514.json` applied).
- s262 pages: pdf p = cur + 73 up to 1491/92 (p839), cur + 75 from 1493/94 (p842). Corners were read.
- Nothing has been written to `data/tei-patches/`, `src/latin/` or any shared file.

## A. Migne's type in both printings (s262 carries it too): patch TEI → plate, English marker per R5

None in the verse or introductions of this range.

Three markers are owed inside Clichtove's notes, where there is no TEI to patch (the `[cl:]` text is our plate transcription). They are held because a marker cannot be nested in an `[nt:]` (see `src/english/11514/cruces-S3.md`, NOTES):
- XX:82 `[var: Vulg. *angulos*, …]`
- XXIV:42 `[var: Vulg. *mundo, et angelis, et hominibus*, …]`
- XXV:8 `[cj: *Area*; read *Aurea*, …]`

## B. Plate clean, construes, differs from TEI: patch TEI → plate (crux names s262)

| row | where | TEI now | plate | s262 | note |
|---|---|---|---|---|---|
| B2 | XIX 44 (col 1483B, chunk 0009 p45) | *Cujus nomen, tristia,* | *Cujus nomen tristia,* (u0 p762, cur) | *nomen, tristia,* (p835) | Punctuation only. The plate's row has no comma after *nomen*. Missed by T5. English unaffected ("Whose name conquers sorrows,"). |
| B3 | XX 47 (col 1487A, chunk 0009 p115) | *Nec lecythus olei* | *Nec lecytus olei* (u0 p764, cur, ours; MISPRINTS row) | *lecythus* (p837) | *lecytus* is an attested spelling, and Clichtove's XX:43 note prints *lecytho* in both printings. The plate is clean and construes: class 3. English "cruse". |
| B4 | XX 70 (col 1488A, chunk 0009 p138) | *Mundi vera salus, vale.* | *Mundi vera salus, vale,* (u0 p764, cur) | *vale.* (p837) | Punctuation only: the plate has a comma, and the sentence runs into *Inter ligna nullum tale*. Missed by T5. The English follows the plate ("hail,"). |

## C. ⚑ REVERT recommended: a prep patch that R2 now classes as a plate-only misprint

| row | where | TEI now (prep patched) | plate | s262 (= TEI's copy-text) | proposed | English |
|---|---|---|---|---|---|---|
| C1 | XIX 21 (col 1482B, chunk 0009 p22) | *Nec virorum nocuit.* | *virorum* (u0 p761, cur) | ***virorem*** (p834) | Revert to *virorem*, the pre-prep TEI reading. With *virorum* ("of men") *nocuit* has no object. Clichtove's own XIX:19 note (same page) explains that *nocuit* here takes the ACCUSATIVE, which is *virorem*. R2 = plate-only misprint; TEI stands, crux only. | renders *virorem*: "Nor harmed its greenness"; crux in `cruces-S3.md` |
| C2 | XX 31 (col 1486A, chunk 0009 p99) | *Non sunt nova sacramento* | *sacramento* (u0 p763, cur) | ***sacrament[a]*** (p836; at 600 dpi the final letter is damaged but is not *o*) | Revert to *sacramenta*. With *sacramento*, *Non sunt nova* has no subject. R2 = plate-only misprint; TEI stands, crux only. | renders *sacramenta*: "The sacraments are not new"; crux in `cruces-S3.md` |

## D. Prep patches in range checked against s262 and found sound (no action)

- Word-level prep patches, checked at the plate and against s262:
  - XXI intro *se invicem* (1489B); XXI 40 *prenuntia* (1490C, plate spelling); XXIII 21 *In Spe* (1496A, plate capital); XXIV intro *fanorum* (1498B).
  - XXV 33 *dulcedinem* (1503A; s262 p847 *dulcedinem*); XXVII intro *Jerusalem* (1507B; s262 p849 the same); XXVII 25 *capere* (1508C; plate *capere*); XXVIII 19 *arundo* (1511A; s262 p851 *arundo*).
  - All sound. Only XIX 21 and XX 31 (section C) fail.
- The prep punctuation patches in range (T5/T6/T7 punct rows) are to a clean plate (class 3) and stand. At XXII 26 *prosequitur,* and XXII 57 *perit* (no point), s262 prints a full stop. That is a press difference with the plate clean, so the patches stand.
- The MISPRINTS rows of XXIII 84–85, XXV 25, XXVI intro *finati*, XXVII intro *Ecelesiæ* and XXVIII 23 *trangressores* are all **class 1** (s262 = TEI). TEI stands, crux only, no patch.
