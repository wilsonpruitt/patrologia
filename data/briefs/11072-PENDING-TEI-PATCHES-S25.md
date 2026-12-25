# 11072 *De arca Noe morali*: pending TEI patches, stint S25 (2026-12-25), cols 633B-647A
Six, each seen on b54 (1854), and all but the last on the reprint u0176 as well. Each find string occurs once in `sources/pl/tei/11072.xml`.

| col | our file | plate | find -> replace |
|---|---|---|---|
| 0642A | *red duntur* | *red* ends a line, *duntur* opens the next; the hyphen fell out, as at *Deor-/sum* in the line above and *col-/locaret* 634A, which our file joins | `red` + line break + `duntur` -> `redduntur` |
| 0644D | *repotisset* | *repe.isset*, a broken *e*; the reprint clean *repetisset* | `repotisset` -> `repetisset` |
| 0646B | *edere dediceretis* | *dediceritis* in both, and in the OCR of all four copies | `edere dediceretis` -> `edere dediceritis` |
| 0639D | *in aliis cognosco, sed* | a full stop after *cognosco* in both (misprint for the comma, before a small letter) | `in aliis cognosco,` -> `in aliis cognosco.` |
| 0642D | head *CAP IX.* | *CAP. IX.*; the stop is there (SETUP § 4 says it is not) | `<head>CAP IX.` -> `<head>CAP. IX.` |
| 0635 | list, items VIII-X run in one italic | *CAP.* roman with the dash before it, as in the other items | `ascendentium.--CAP. IX. De ligno vitae, et libro vitae in columna.--CAP. X. De duobus` -> `ascendentium.</hi> --CAP. IX. <hi>De ligno vitae, et libro vitae in columna.</hi> --CAP. X. <hi>De duobus` |

⚑ After the third patch the English at 0646B should take the marker `learned [sic: *dediceritis*]` (no such form; *didiceritis*). It cannot carry it now: the marker must stand in our Latin.
The English already agrees with the plate at all six.

**Migne's own type, not to be patched:** *tempererare* 0633D, *in tempore* 0634A, *quod volumus* 0634B, *emovere* 0634C, *arc ae* (a gap in the type) and no stop after it 0636B, *qua* 0637B, *adesse* 0637C, *tempore veris* 0638A, *infirmitas* 0638C, *nostram, et superbiam* 0641B, *supernae directos* 0641D, no stop after *praesentia* 0634A and *festivi* 0642A, *ab uno sursum* 0642C, 0643A, *praestare* 0643A, *dubitationes* 0643B, *quadam sua* 0643C, *quamtumvis* 0646A, *trivus* and *In secundum* 0646A, *virtutum* 0647. *mensas teas* 0638B: a battered letter on b54 (*teas* or *tuas*), the reprint *tuas*; leave or patch, as the coordinator likes.
