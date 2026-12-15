# 11525 Odo, *Epistolae*: pending TEI patches from stint S3 (2026-12-14), letters III–VII (1404B–1418B)

Plate clean and construing, TEI differs; read on the archive copy (p = (col+41)/2) at 300 dpi and confirmed at 600 dpi; single witness.
The English already follows the plate. Find strings as in `sources/pl/tei/11525.xml` (`\n` = newline in the XML), each checked to match
exactly once (2026-12-14). Rows 6, 8 and 9 are whole-word differences between the plate and the TEI's copy-text, more evidence that
the two are different printings (S1, p711) ⚑: the coordinator may prefer to hold them for that ruling rather than patch.

**NOT patched (plate does not construe, TEI sound; English follows the TEI):** 1412B plate lacks *Debeo* (`erigere. Igitur aliquid`);
1416A plate *desiderare* for *considerare*. **NOT patched (single letter, point or clip on one witness; TEI followed):** *quidam*
(1404C), `suscepisti.` (1404D), *abcondit*, *sic et* (1405C), *proper* (1407A), *exolvitur* (1407B), `audit Si` (1407D), *Oportet ego*
(1408A), *qui a|…laris* (1408B), *Frater*, *quodcumque* (1409A), `II Cor I` (1409B), `[faciem];` (1409C), *commisit* (1410C), *forsitam*
(1410D), *concientiae* (1411A), `optio.mallem` (1411B), *augustia*, *sibimeptipsi* (1411C), `collocutionem.` (1412A), `viscitur)` (1412A,
round paren vs TEI brackets, ⚑ unsettled on this copy), *constituteur* (1413B), `II Leg.` (1414A), `impelleret, Cum` (1414C), `priora,`
(1415C). **Plate = TEI, Migne's own, left as printed:** Prov. locators swapped (1404B–C), *Eccle. I, 28* (1410A), *Hebr. X, 13* (1414C),
*Galat. V, 21* (1413B), *qui incassum* (1409C), *omni augustia* (1414D), *ut in et intus* (1416C, `[sic: in]`). See
`src/english/11525/cruces-S3.md`.

| # | col | page | plate | TEI find (exactly once) | replace |
|---|---|---|---|---|---|
| 1 | 1404B | p722 R | `EPISTOLA III` (no stop, 600 dpi; IV–VII have stops) | `<head>EPISTOLA III.</head>` | `<head>EPISTOLA III</head>` (minor; coordinator may prefer to keep the stop for uniform heads) |
| 2 | 1404C | p722 R | `quidam tibi aliud agere` | `quiddam tibi aliua agere` | `quiddam tibi aliud agere` (*quidam* is the plate's single-letter misprint: NOT taken) |
| 3 | 1406A | p723 R | `(Matth. vi, 2)` | `(Matth, VI, 2)` | `(Matth. VI, 2)` |
| 4 | 1408D | p724 R | `omnes pariter admonere[m]` (final letter clipped) | `omnes pariter ac monerem` | `omnes pariter admonerem` |
| 5 | 1409C | p725 R | `Deo igitur, quia intus videt` | `Deo igitur, qui intus videt` | `Deo igitur, quia intus videt` |
| 6 | 1412B | p726 R | `saecularibus suis incubare` | `saecularibus\ncuris incubare` | `saecularibus\nsuis incubare` ⚑ two printings |
| 7 | 1412C | p726 R | `perfecte cognosces.Recole` | `perfecte cognosces\nRecole` | `perfecte cognosces.\nRecole` |
| 8 | 1415D | p728 L | `et aliorum voluntates in omnibus adimplere` (no *bonas*; line end checked wide) | `aliorum voluntates bonas in omnibus` | `aliorum voluntates in omnibus` ⚑ two printings |
| 9 | 1416C | p728 R | `si inserit concupiscentiae jaculum` | `si intorserit concupiscentiae` | `si inserit concupiscentiae` ⚑ two printings |
