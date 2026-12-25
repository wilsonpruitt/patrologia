# 11090 Hugh, *Soliloquium de arrha animae*: pending TEI patches from stint S2 (2026-12-24)

Our file does not construe (a non-word or broken type); all three reprint copies on disk (u0176, g05, u176) print a sound reading. The English already follows it. Each find string matches exactly once in `sources/pl/tei/11090.xml` (`\n` = newline). Where our file construes, nothing is patched (list in `src/english/11090/cruces-S2.md`). No patch touches a negative.

| # | col | TEI find (once) | replace | plate |
|---|---|---|---|---|
| 1 | 0956B | `solum\nunicum. sed et unice` | `solum\nunicum, sed et unice` | `unicum, sed et unice electum` |
| 2 | 0959D | `vel cummuniter tecum` | `vel communiter tecum` | `communiter`; so PL 40.852 |
| 3 | 0962A | `illa praecoma ad` | `illa praeconia ad` | `præconia` |
| 4 | 0962C | `Pulcrha facta` | `Pulchra facta` | `Pulchra`; so PL 40.853 |
| 5 | 0964D | `sed chararitate` | `sed charitate` | `cha-\|ritate` across the column break |
| 6 | 0966B | `perlusa ab mensam` | `perfusa ab mensam` | `perfusa ab`; *ab mensam* is printed so: keep (`[sic:]`) |
| 7 | 0967A | `gratiam vitutum` | `gratiam virtutum` | `virtutum`; so PL 40.854 |
| 8 | 0968A ⚑ | `Et fecisti promo omnia saepe cum` | `Et saepe cum` | `Et sæpe cum mihi consumptus videbar`; PL 40.854 `Et saepe mihi cum consumptus videbar` |

⚑ Row 8 removes three words (*fecisti promo omnia*) found in no witness on disk. They may be the older printing's *fecisti pro me omnia*. A person should agree before it is applied; if it is refused, the English sentence at 0968A must change with it.
