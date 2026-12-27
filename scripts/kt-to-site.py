#!/usr/bin/env python3
"""Card-shape translation (translate/<work>/dd-NNN.en.md) -> site chunks (src/greek, src/pg-latin, src/english).

Built for Dorotheus, *Doctrinae* (2026-10-27), the first work translated by the kt- method (kt-scaffold.py):
the chunk cuts are the translators' own, so this writes the Greek to MATCH them rather than re-chunking
(chunk-work-pg-ours.mjs would cut its own and orphan the English).

  python3 scripts/kt-to-site.py dorotheus-doctrinae            # writes all three trees + manifests
  python3 scripts/kt-to-site.py dorotheus-doctrinae --dry      # report only

Greek = the plate-checked text (raw/kraken/<work>/checked/) with translate/<work>/verify/GREEK-PATCHES.tsv applied,
hyphenated line breaks joined, [col] at each page, [b: X] kept, paragraph breaks at headings and section numerals.
English = the card body; numbered translator notes go to cruces.md (keyed by column and band, with the words they
follow), except where a note is replaced in the text by a [sic:] (plate-confirmed misprint, verify/VERDICTS.tsv) or by
Migne's own [n:] (notes/APPARATUS.json, when present). After this: mark-sentences.mjs <key> (Greek) ->
align-sentences.mjs <key> --write -> verify-english-pg.mjs <key>.
"""
import csv, json, os, re, statistics, sys, unicodedata as ud

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CONF = {
    'dorotheus-doctrinae': dict(key='dorotheus-gazaeus-doctrinae', vol=88, cmap='data/pg-column-maps/pg088.json',
                                xml='raw/scans/pg088/copyA_088_djvu.xml', prefix='dd'),
    'moschus-pratum': dict(key='moschus-pratum-spirituale', vol=87, cmap='data/pg-column-maps/pg087c.json',
                           xml='raw/scans/pg087c/copyA_087c_djvu.xml', prefix='mp'),
    'procopius-rhetorica': dict(key='procopius-gazaeus-rhetorica', vol=87, cmap='data/pg-column-maps/pg087c.json',
                                xml='raw/scans/pg087c/copyA_087c_djvu.xml', prefix='pr'),
    # Sophronius: so-001..018 Greek + so-019..021 Latin-only (LATIN-ONLY-SPEC.md, built 2026-11-05): all 21 chunks, in COLUMN order.
    'sophronius-orationes': dict(key='sophronius-hierosolymitanus-orationes', vol=87, cmap='data/pg-column-maps/pg087c.json',
                                 xml='raw/scans/pg087c/copyA_087c_djvu.xml', prefix='so', unwrap=True, lineinitial=True),   # unwrap: the so- cards are hard-wrapped at ~120 columns; join lines inside a paragraph
    # Maximus, Epistulae (2026-11-06): Greek = our API vision read of PG 91 pp. 200-359 (checked once against the plate), NOT Kraken; 16 duplicate leaves absent
    # (pg091.json duplicateLeaves). stripcalls: Combefis's note calls (b), (1), (ι΄), 19 are removed from the Greek lines by pattern.
    'maximus-epistulae': dict(key='maximus-confessor-epistulae', vol=91, cmap='data/pg-column-maps/pg091.json',
                              xml='raw/pg091/091_djvu.xml', prefix='me', unwrap=True, lineinitial=True, stripcalls=True, wrapnotes=True),   # wrapnotes 2026-11-06: 22 hard-wrapped notes were cut to their first line in cruces.md
    # Maximus, Opuscula (2026-11-06): Kraken base (kt-rules + kt-apply image check; pp. 110/111/114 plate-transcribed), 12 duplicate leaves absent; mo-015 = Opusc. 12, LATIN ONLY
    # (Anastasius's Latin, pdf 87-88 + its last 7 lines at the top of p-0089, from RESTORED-LINES.tsv). Cards are not hard-wrapped (no unwrap).
    'maximus-opuscula': dict(key='maximus-confessor-opuscula', vol=91, cmap='data/pg-column-maps/pg091.json',
                             xml='raw/pg091/091_djvu.xml', prefix='mo', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Disputatio cum Pyrrho (2026-11-14): Kraken base (kt-rules + kt-apply, image check x3), all Greek, pp. 162-195 (p-0195 lines 1-19 only); tables by scripts/dx-tables.py.
    # A '¶' in a patched line (p-0195:8) is a mid-line paragraph break (Pyrrhus's last turn / the closing narrative).
    'maximus-disputatio': dict(key='maximus-confessor-disputatio', vol=91, cmap='data/pg-column-maps/pg091.json',
                               xml='raw/pg091/091_djvu.xml', prefix='md', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Mystagogia (2026-11-15): Kraken base (kt-rules + kt-apply, image check x2), all Greek, pdf 363-383 + 388-397 (384-387 duplicate leaves); work starts at p0363.16,
    # ends p0397.45; tables by scripts/my-tables.py (title / proem / 24 chapter-heading breaks).
    'maximus-mystagogia': dict(editor='', key='maximus-confessor-mystagogia', vol=91, cmap='data/pg-column-maps/pg091.json',
                               xml='raw/pg091/091_djvu.xml', prefix='my', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Expositio in Psalmum LIX (2026-11-21): Kraken base, PG 90 pp. 431-439 (cmap pg090; no duplicate leaves), all Greek; work starts p0431.31 (Greek col 856), ends p0439.24;
    # tables by scripts/ps-tables.py (title / lemma breaks).
    'maximus-ps59': dict(editor='', key='maximus-confessor-expositio-psalmi-lix', vol=90, cmap='data/pg-column-maps/pg090.json',
                         xml='raw/pg090/090_djvu.xml', prefix='ps', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Ad Theopemptum scholasticum (2026-11-21): Kraken base, PG 90 pp. 710-713 (cmap pg090, col = 2*page-27), all Greek; one chunk th-001; tables by scripts/th-tables.py.
    'maximus-theopemptus': dict(editor='', key='maximus-confessor-ad-theopemptum', vol=90, cmap='data/pg-column-maps/pg090.json',
                                xml='raw/pg090/090_djvu.xml', prefix='th', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Capita alia (2026-11-21): Kraken base, PG 90 pp. 714-744 (cmap pg090, col = 2*page-27; p0744 ends at line 11), all Greek; five chunks ca-001..005; tables by scripts/ca-tables.py.
    'maximus-capita-alia': dict(editor='', key='maximus-confessor-capita-alia', vol=90, cmap='data/pg-column-maps/pg090.json',
                                xml='raw/pg090/090_djvu.xml', prefix='ca', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Diversa capita (2026-11-22): Kraken base, PG 90 pp. 602-709 (cmap pg090, col = 2*page-27; p0709 ends at line 37), all Greek; 19 chunks dc-001..019; tables by scripts/dc-tables.py.
    # `clipped`: col. 1181 (p0604) is clipped at the left margin in our only scan; the line openings come from another transcription: said on the cruces page.
    'maximus-diversa-capita': dict(editor='', key='maximus-confessor-diversa-capita', vol=90, cmap='data/pg-column-maps/pg090.json',
                                   xml='raw/pg090/090_djvu.xml', prefix='dc', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, clippedpage='p0604',
                                   clipped={'1181': 'In our scan the left edge of this column is clipped; the line openings are supplied from the myriobiblos transcription and the facing Latin, and are not checked against the plate.'}),
    # Maximus, Quaestiones et dubia (2026-11-23): Kraken base, PG 90 pp. 396-431 (cmap pg090, col = 2*page-7; p0396 starts at line 24, p0431 ends at line 28), all Greek; six chunks qd-001..006; tables by scripts/qd-tables.py.
    'maximus-quaestiones-dubia': dict(editor='', key='maximus-confessor-quaestiones-et-dubia', vol=90, cmap='data/pg-column-maps/pg090.json',
                                      xml='raw/pg090/090_djvu.xml', prefix='qd', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Expositio orationis dominicae (2026-11-28): Kraken base, PG 90 pp. 439-458 (cmap pg090, col = 2*page-7; p0439 starts at line 25, p0458 ends at line 34), all Greek; six chunks od-001..006; tables by scripts/od-tables.py.
    # `clipped`: cols 877 (p0442) and 881 (p0444) are clipped at the left margin in our only scan (clippedpage as a LIST); line openings from the myriobiblos transcription.
    'maximus-oratio-dominica': dict(editor='', key='maximus-confessor-expositio-orationis-dominicae', vol=90, cmap='data/pg-column-maps/pg090.json',
                                    xml='raw/pg090/090_djvu.xml', prefix='od', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, clippedpage=['p0442', 'p0444'],
                                    clipped={'877': 'In our scan the left edge of this column is clipped; the line openings are supplied from the myriobiblos transcription and the facing Latin, and are not checked against the plate.',
                                             '881': 'In our scan the left edge of this column is clipped; the line openings are supplied from the myriobiblos transcription and the facing Latin, and are not checked against the plate.'}),
    # Maximus, Liber asceticus (2026-11-28): Kraken base, PG 90 pp. 459-472 + 483-492 (cmap pg090; col = 2*page-7 to p472, 2*page-27 from p483; pdf 473-482 are a duplicate scan, skipped via duplicateLeaves; p0492 ends at line 17), all Greek; six chunks la-001..006; tables by scripts/la-tables.py.
    # `clipped`/`blotted`: six columns are INK-BLOTTED in our only scan (line ENDS of 912, 956; line OPENINGS of 941, 945, 949, 953); the hidden letters are the translators' (sense, LXX, facing Latin): said on the cruces page.
    'maximus-liber-asceticus': dict(editor='', key='maximus-confessor-liber-asceticus', vol=90, cmap='data/pg-column-maps/pg090.json',
                                    xml='raw/pg090/090_djvu.xml', prefix='la', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, blotted=True,
                                    clippedpage=['p0459', 'p0484', 'p0486', 'p0488', 'p0490', 'p0491'],
                                    clipped={'912': 'In our scan ink damage covers the line ends of this column; the hidden letters are supplied from the sense, the Septuagint and the facing Latin, and are not checked against the plate.',
                                             '941': 'In our scan ink damage covers the line openings of this column; the hidden letters are supplied from the sense, the Septuagint and the facing Latin, and are not checked against the plate.',
                                             '945': 'In our scan ink damage covers the line openings (and the top) of this column; the hidden letters are supplied from the sense, the Septuagint and the facing Latin, and are not checked against the plate.',
                                             '949': 'In our scan ink damage covers the line openings of this column (most of them still legible); the hidden letters are supplied from the sense, the Septuagint and the facing Latin, and are not checked against the plate.',
                                             '953': 'In our scan ink damage covers the line openings of this column; the hidden letters are supplied from the sense, the Septuagint and the facing Latin, and are not checked against the plate.',
                                             '956': 'In our scan ink damage covers the line ends of this column; the hidden letters are supplied from the sense, the Septuagint and the facing Latin, and are not checked against the plate.'}),
    # Maximus, Capita de caritate (2026-11-29): Kraken base, PG 90 pp. 493-553 (cmap pg090, col = 2*page-27), all Greek; 15 chunks cc-001..015; tables by scripts/cc-tables.py.
    # BOTH mechanisms: `clippedcols` = the four columns whose LEFT margin is cut off in our only scan (977, 1001, 1005, 1033: line openings from the myriobiblos transcription and the Latin);
    # every other column in `clipped` is INK-BLOTTED (`blotted`; derived from IMAGE-CHECK.tsv's «?» / blotted scan verdicts by `derive_clipped` below, never listed by hand).
    'maximus-capita-caritate': dict(editor='', key='maximus-confessor-capita-de-caritate', vol=90, cmap='data/pg-column-maps/pg090.json',
                                    xml='raw/pg090/090_djvu.xml', prefix='cc', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, blotted=True,
                                    clippedcols=['977', '1001', '1005', '1033'], derive_clipped=True, clippedpage=[], clipped={}),
    # Maximus, Capita theologica et oeconomica (2026-12-06): Kraken base, PG 90 pp. 555-601 (cmap pg090, col = 2*page-27; p0601 ends at line 10), all Greek; 12 chunks ct-001..012; tables by scripts/ct-tables.py.
    # As the Capita de caritate: `clippedcols` = col. 1137 (p0582, left margin cut off); every other column in `clipped` is INK-BLOTTED, DERIVED from IMAGE-CHECK.tsv. `clip_pages` / `witness_to` / `witness_stop` (guarded, defaults = the caritate's).
    'maximus-capita-theologica': dict(editor='', key='maximus-confessor-capita-theologica', vol=90, cmap='data/pg-column-maps/pg090.json',
                                      xml='raw/pg090/090_djvu.xml', prefix='ct', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, blotted=True,
                                      clippedcols=['1137'], derive_clipped=True, clippedpage=[], clipped={}, clip_pages=(582,), witness_to=600, blot_edges=True, witness_stop='the transcription stops before the last two pages'),
    # Maximus, Quaestiones ad Thalassium (2026-12-06): Kraken base, PG 90 pp. 125-396 (cmap pg090, col = 2*page-7), all Greek; 68 chunks tq-001..068; tables by scripts/tq-tables.py.
    # Guarded keys: `blot_prefix` (blotted columns = '?' verdicts whose comment STARTS 'blotted'), `colbase` (col = 2*page-colbase), `extra_clip_pages` (pages read on a second copy, not '?' verdicts), `clip_text`, `splice` (SPLICE.tsv line).
    'maximus-ad-thalassium': dict(editor='', key='maximus-confessor-quaestiones-ad-thalassium', vol=90, cmap='data/pg-column-maps/pg090.json',
                                  xml='raw/pg090/090_djvu.xml', prefix='tq', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, blotted=True,
                                  clippedcols=['296', '464', '504'], derive_clipped=True, clippedpage=[], clipped={}, blot_prefix=True, colbase=7, extra_clip_pages=(151, 235, 255), clip_pages=(151, 235, 255),
                                  clip_text='In our scan the right edge of this column is clipped; the line ends were read on a second copy of the plate (Google Books) and are not checked against our own scan.', splice=True, blot_src='the sense and the facing Latin'),
    # Maximus, Ambigua (2026-12-07): Kraken base, PG 91 pp. 564-771 (194 unique pages; 14 duplicate leaves excluded via the cmap's duplicateLeaves), all Greek; 47 chunks am-001..047; tables by scripts/am-tables.py.
    # PG 91: Greek LEFT on odd pages, RIGHT on even (the opposite of PG 90); the Greek column comes from the cmap (`cmapcol`), not from 2*page-colbase. Guarded keys: `cmapcol`, `blot_text`, `blot_clause`, `second_copies`, `m_extra`, `bimnote`, `unplaced_extra`.
    'maximus-ambigua': dict(editor='', key='maximus-confessor-ambigua', vol=91, cmap='data/pg-column-maps/pg091.json',
                            xml='raw/pg091/091_djvu.xml', prefix='am', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, blotted=True,
                            clippedcols=[], derive_clipped=True, clippedpage=[], clipped={}, blot_prefix=True, cmapcol=True, clip_pages=(), witness_to=0,
                            blot_text='In our scan some marks of this column ({rng}: an accent, a breathing or a letter) are blotted, and they could not be read on the two other copies either; the reading shown is the translator\'s, from the sense and the facing Latin, and is not settled at the plate or counted as a plate read.',
                            blot_clause=True, m_extra=1, bimnote=True,
                            second_copies='Where our scan is blotted or clipped, readings were checked on two other copies of the same volume.',
                            unplaced_extra=' The series are: variae (Migne\'s VARIAE LECTIONES at the page foot, the sigla quoted as printed: «ed. Gal.», «ed. Gall.», «cod. Gud.»), source (the locators of the passages of Gregory and Dionysius), numbered (Scripture and other locators), lettered (notes printed under the facing Latin), asterisk, and bracket-inline (a bracketed reading inside the Greek); a reading taken from the other copy is shown as «(other copy: …)».'),
    # Maximus, Computus ecclesiasticus (setup 2026-12-06): Kraken base, PG 19 ALT scan raw/pg-alt/019--patrologia-volumes.pdf pp. 616-647 (cmap pg019, col = 2*page-15; p0616 starts at
    # line 14, p0647 ends at line 35), all Greek; eight chunks cp-001..008; figures f01-f05 in data/plate-figures/maximus-computus.tsv (PG-FIGURES.md). Tables script owed (cp-tables.py):
    # drop list in translate/maximus-computus/RUN.md §9.
    'maximus-computus': dict(editor='', key='maximus-confessor-computus', vol=19, cmap='data/pg-column-maps/pg019.json',
                             xml='raw/pg-djvu-xml/019-alt_djvu.xml', prefix='cp', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Maximus, Acta (2026-12-07): Kraken base, PG 90 pp. 58-114 (cmap pg090, col = 2*page-7), 20 chunks ac-001..019 (+ ac-015b): ac-001-011 Greek, ac-012-019 LATIN-ONLY (Anastasius Bibliothecarius's Latin facing the English);
    # tables by scripts/ac-tables.py (+ ac-manual/ac-post/ac-breaks/ac-mid), Latin by scripts/kt-apply-latin.py (guarded acta branch). Guarded keys: `letterchunks` (a chunk id may end in a letter: ac-015b),
    # `latin_acta` (the Latin-only cruces section reads IMAGE-CHECK-LATIN-<cid>.tsv + verify/LATIN-PASS2.tsv, not the single IMAGE-CHECK-LATIN.tsv of Opusculum 12).
    'maximus-acta': dict(editor='', key='maximus-confessor-acta', vol=90, cmap='data/pg-column-maps/pg090.json',
                         xml='raw/pg090/090_djvu.xml', prefix='ac', lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True,
                         letterchunks=True, latin_acta=True),
    # Maximus, Vita (R7, 2026-12-07): Kraken base, PG 90 pp. 37-58 (cmap pg090, col = 2*page-7; p58 to line 23), Greek and Latin in parallel throughout, 6 chunks vi-001..006; tables by scripts/vi-tables.py (+ vi-manual/vi-breaks).
    # p37 (clipped right) and p39 (smeared) were read on the second copy and patched by hand (vi-manual.py); no `clipped`/`blotted` mechanism.
    'maximus-vita': dict(editor='', key='maximus-confessor-vita', vol=90, cmap='data/pg-column-maps/pg090.json',
                         xml='raw/pg090/090_djvu.xml', prefix='vi', pressvariants=['p0057.27: our scan prints «ἀπάγομένους» (acute on the second α); the second, independent copy prints «ἀπαγομένους» with no accent there. Both are clean at that spot, so this is a press variant. The Greek shows the first copy as printed; the English follows the sense.'], lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Pseudo-Dionysius, De mystica theologia (2026-12-08): Kraken base, PG 3 pdf pp. 499-524 (cmap pg003, Greek LEFT on odd pages, col = 2*pdf-1/2*pdf), five CHAPTER-bounded chunks mt-001..005 (Dionysius's spans only; Cordier's notes and Pachymeres's
    # paraphrase between them are not this work); tables by scripts/mt-tables.py. `xml` None: no djvu coordinate XML exists for PG 3, so there is no Latin twin (the guarded branches below write an empty twin). editor = Cordier.
    'dionysius-mt': dict(editor='Cordier', key='dionysius-de-mystica-theologia', vol=3, cmap='data/pg-column-maps/pg003.json',
                         xml=None, prefix='mt', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Pseudo-Dionysius, De caelesti hierarchia (2026-12-08): the MT's pattern, same tome (PG 3 pdf pp. 60-170; Greek RIGHT on even pages: col 120 first), 16 chunks ch-001..016 (CH 1-14 one each, CH 15 in two),
    # Dionysius's spans only (Cordier's notes, the Latin synopses and Pachymeres's paraphrase between them are not this work); tables by scripts/ch-tables.py. `xml` None as MT. editor = Cordier.
    'dionysius-ch': dict(editor='Cordier', key='dionysius-de-caelesti-hierarchia', vol=3, cmap='data/pg-column-maps/pg003.json',
                         xml=None, prefix='ch', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # Pseudo-Dionysius, De ecclesiastica hierarchia (2026-12-09): the CH's pattern, same tome (PG 3 pdf pp. 185-285; Greek LEFT on odd pages: col 369 first), 13 chunks eh-001..013 (ch. 1-7), Dionysius's spans only;
    # tables by scripts/eh-tables.py (NOT kt-apply: checked/ is final, hand-repaired). `nth`: c3.80 stands on the SECOND, line-final καί of p0237 l.36; `multinote`: two variants may share one word of one page (p0199 οὖν, p0222 αὐτήν, p0268 ἀναγωγήν, p0278 μέν). `xml` None as MT/CH. editor = Cordier.
    'dionysius-eh': dict(editor='Cordier', key='dionysius-de-ecclesiastica-hierarchia', vol=3, cmap='data/pg-column-maps/pg003.json',
                         xml=None, prefix='eh', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, nth={(237, 'καὶ'): 2}, multinote=True),
    # Pseudo-Dionysius, De divinis nominibus (2026-12-09): the EH's pattern, same tome (PG 3 pdf pp. 293-492; Greek side per the map), 22 chunks dn-001..022 (ch. 1-13), Dionysius's spans only; tables by scripts/dn-tables.py
    # (NOT kt-apply: checked/ is final, hand-repaired). `read_order`: DN 2 has two pairs of swapped leaves in the scan (pdf 321/322 and 323/324): chunk ranges (dn-003, dn-004) are READING-ORDER keys (the map's `readKey`), the pages are
    # sorted by key and the columns come from the map (never 2p-1/2p). `nth`/`multinote` as EH (placements from APPARATUS.json by page/word); `nth`: c3.83 stands on the SECOND ὑπερέχουσα of p0349 l.4; `twins`: two numbered variants with the SAME text on the same word (p0447 nos. 47 and 48, one joint call after ἀπόν-|τας) are both placed (the dedupe would drop the second). editor = Cordier.
    'dionysius-dn': dict(editor='Cordier', key='dionysius-de-divinis-nominibus', vol=3, cmap='data/pg-column-maps/pg003.json',
                         xml=None, prefix='dn', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, multinote=True, read_order=True,
                         nth={(349, 'ὑπερέχουσα'): 2}, twins={(447, 'τας', 'ἅπαντας.')}),
    # Pseudo-Dionysius, Epistulae I-X (2026-12-09): the DN's pattern, same tome (PG 3 pdf pp. 533-560; Greek side per the map), 7 chunks ep-001..007 (Ep. I-VI, VII, VIII a/b, IX a/b, X), Dionysius's spans only (Ep. XI, Latin only, is not ours; Cordier's notes between and after are not this work);
    # tables by scripts/ep-tables.py (NOT kt-apply: checked/ is final, hand-repaired). No reading-order swap (the map has no readKey for these leaves), no nth/twins. `multinote` as EH/DN. `xml` None as MT/CH/EH/DN.
    'dionysius-ep': dict(editor='Corderius', key='dionysius-epistulae', vol=3, cmap='data/pg-column-maps/pg003.json',
                         xml=None, prefix='ep', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True, multinote=True),
    # Hesychius of Jerusalem (2026-12-27): Kraken base (S-H plate read; checked/ final, NOT kt-apply), PG 93 pdf pp. 731-746 (Sermones I-VIII) and 779-786 (Martyrium S. Longini), cmap pg093, all Greek;
    # tables by scripts/hs-tables.py. `xml` None: no djvu coordinate XML for PG 93, so no Latin twin. Two works out of one preparation (translate/palestine-p1/hesychius/): chunks hs-001..005 and hs-006..007.
    'hesychius-sermones': dict(editor='', key='hesychius-hierosolymitanus-sermones', vol=93, cmap='data/pg-column-maps/pg093.json',
                               xml=None, prefix='hs', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    'hesychius-longinus': dict(editor='', key='hesychius-hierosolymitanus-longinus', vol=93, cmap='data/pg-column-maps/pg093.json',
                               xml=None, prefix='hs', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
    # The Pandect of Antiochus (PG 89, 1428-1856): chunks ap-001..045, tables by scripts/ap-tables.py; Latin twin from the djvu XML (a new entry, nothing else touched)
    'antiochus-pandectes': dict(editor='', key='antiochus-pandectes', vol=89, cmap='data/pg-column-maps/pg089.json',
                               xml='raw/pg-djvu-xml/089_djvu.xml', prefix='ap', before_noital=True, lineinitial=True, stripcalls=True, wrapnotes=True, showen=True, anglenotes=True),
}
CALLRE = re.compile(r'\s*\([^()\s]{1,3}\)|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
work = sys.argv[1]; DRY = '--dry' in sys.argv
C = CONF[work]; KEY = C['key']
if C.get('derive_clipped'):      # Maximus Capita de caritate: the clipped / blotted columns come from the image check's verdicts (a page with no such verdict is never listed)
    _icd = os.path.join(ROOT, 'translate', work, 'IMAGE-CHECK.tsv'); _rows = {}; _edges = {}
    for _r in csv.DictReader(open(_icd), delimiter='\t'):
        _c = _r['comment'].lower()
        if _r['verdict'] == '?' and ('blotted scan' in _c or 'clipped scan' in _c or (C.get('blot_prefix') and _c.startswith('blotted'))): _rows.setdefault(int(_r['tag'][1:5]), []).append((int(re.match(r'\d+', _r['tag'][6:]).group(0)), 'clipped scan' in _c))
        if C.get('blot_edges') and _r['verdict'] == '?' and 'blotted scan' in _c: _edges.setdefault(int(_r['tag'][1:5]), set()).update(e for e in ('left', 'right') if e + ' edge' in _c)
    for _p in C.get('extra_clip_pages', ()): _rows.setdefault(_p, [(0, True)])
    C['clippedpage'] = [f'p{_p:04d}' for _p in sorted(_rows)]; C['clipped'] = {}
    for _p in sorted(_rows):
        _col = str(2 * _p - C.get('colbase', 27) + (1 if _p % 2 else 0))
        if C.get('cmapcol'): _cm_ = next(x_ for x_ in json.load(open(os.path.join(ROOT, C['cmap'])))['pages'] if x_['pdfPage'] == _p); _col = str(_cm_['colRight'] if _cm_['greekSide'] == 'right' else _cm_['colLeft'])   # PG 91: Greek left on odd pages, from the column map
        _ls = sorted({l for l, _ in _rows[_p]}); _rng = f'line {_ls[0]}' if len(_ls) == 1 else f'lines {_ls[0]}\u2013{_ls[-1]}'
        _src = C.get('blot_src') or 'the sense, the myriobiblos transcription and the facing Latin' if _p < C.get('witness_to', 550) else 'the sense and the facing Latin (the transcription stops before this page)'
        if _p in C.get('clip_pages', (502, 514, 516, 530)):
            C['clipped'][_col] = C.get('clip_text') or 'In our scan the left margin of this column is cut off; the line openings are supplied from the myriobiblos transcription and the facing Latin, and are not checked against the plate.'
        elif _p == 553:
            C['clipped'][_col] = f'In our scan ink damage covers most of this column; the hidden letters are supplied from {_src}, and are not checked against the plate.'
        elif C.get('blot_text'):
            C['clipped'][_col] = C['blot_text'].format(rng=_rng)
        else:
            _where = 'mostly at the line ends'
            if C.get('blot_edges'): _where = {frozenset({'right'}): 'at the line ends', frozenset({'left'}): 'at the line openings'}.get(frozenset(_edges.get(_p, set())), 'at the line openings and ends' if _edges.get(_p) else '')
            C['clipped'][_col] = f'In our scan ink damage covers some letters of this column ({_rng}{", " + _where if _where else ""}); the hidden letters are supplied from {_src}, and are not checked against the plate.'
T = os.path.join(ROOT, 'translate', work)
K = os.path.join(ROOT, 'raw/kraken', work)
reg = json.load(open(os.path.join(ROOT, 'data/pg-works.json')))
W = next(w for w in reg['works'] if w['key'] == KEY)
_m = json.load(open(os.path.join(ROOT, C['cmap'])))
cmap = {p['pdfPage']: p for p in _m['pages']}
SKIP = {l + 1 for l in _m.get('duplicateLeaves', [])}
def pages_of(fp, lp):
    """pdf pages of a chunk range, in order. Opt-in `read_order` (Dionysius DN 2, a scan with swapped leaves): the endpoints are READING-ORDER keys (the map's `readKey` if present, else the pdf page) and the pages come back sorted by key; every other work: range(fp, lp+1)."""
    if not C.get('read_order'): return list(range(fp, lp + 1))
    k = lambda p: cmap[p].get('readKey', p)
    return sorted((p for p in cmap if k(fp) <= k(p) <= k(lp)), key=k)
def gcol(pdf): m = cmap[pdf]; return '%04d' % (m['colRight'] if m['greekSide'] == 'right' else m['colLeft'])   # zero-padded to 4 digits: every builder's anchor is \[\d{4}\] (PG 91 has 3-digit columns)
def lcol(pdf): m = cmap[pdf]; return '%04d' % (m['colLeft'] if m['greekSide'] == 'right' else m['colRight'])
nfc = lambda s: ud.normalize('NFC', s)

# ---------- chunks, in order ----------
chunks = []; LANG = {}
for f in sorted(os.listdir(T)):
    m = re.match(rf'({C["prefix"]}-\d{{3}}{"b?" if C.get("letterchunks") else ""})\.md$', f)
    if not m: continue
    if int(re.search(r'\d{3}', m.group(1)).group(0)) > C.get('maxn', 10**9): continue
    s_ = open(f'{T}/{f}').read()
    r = re.search(r'range: p-(\d+):(\d+) – p-(\d+):(\d+)', s_)
    if r: chunks.append((m.group(1), tuple(map(int, r.groups())))); continue
    pg = re.search(r'^pages: (.*)$', s_, re.M)                # a scaffold with `pages:` and no `range:` is Latin-only (LATIN-ONLY-SPEC.md section 2)
    if pg:
        ps = [int(x.split(':')[0]) for x in pg.group(1).split()]
        chunks.append((m.group(1), (ps[0], 0, ps[-1], 999))); LANG[m.group(1)] = 'la'
# the Doctrina I pilot (dd-001–003) was cut on RAW Kraken line numbers; in the checked text its heading
# ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ… is line 6 of p-0839, not 7 (the other two pilot boundaries coincide; checked by eye)
OVERRIDE = {'dorotheus-doctrinae': {'dd-001': (839, 6, 843, 4)}}.get(work, {})
chunks = [(c, OVERRIDE.get(c, r)) for c, r in chunks]
if LANG: chunks.sort(key=lambda c: (c[1][0], c[1][1]))        # Latin chunks interleave by column; Greek-only works keep file order (= page order)
N = len(chunks)
isla = lambda ci: LANG.get(chunks[ci][0]) == 'la'

# ---------- Greek ----------
patches = {}
for p in csv.DictReader(open(f'{T}/verify/GREEK-PATCHES.tsv'), delimiter='\t'):
    patches.setdefault((int(p['page'][2:]), int(p['line'])), []).append(p)

def patched(pdf, i, line):
    for p in patches.get((pdf, i), []):
        a, b = p['from'], p['to']
        if a.startswith('(no band letter)'): line = f'{b} {line}'; continue
        if ' / ' in a: a = a.split(' / ')[-1]; b = {'αἰτιᾶσθαι': 'τιᾶσθαι'}.get(b, b)
        if a not in line and b and b in line: continue                       # already applied upstream (kt-apply now does the image-check R rows itself)
        if a not in line: sys.exit(f'patch does not apply: p-{pdf:04d}:{i} {a!r} in {line!r}')
        line = line.replace(a, b, 1)
    return line

# ---------- Moschus: chapter breaks, band letters, garbled head lines (scripts/mp-greek-breaks.py, mp-bands.py) ----------
MP = os.path.exists(f'{T}/verify/GREEK-BREAKS.tsv')   # Moschus, Procopius: any work with a breaks table (2026-11-05)
MP_GARBLE = re.compile(r'[ΡρPp][ΥυYy][ΤτT]')
MP_BREAK, MP_DROP, MP_BANDS = set(), set(), {}
if MP:
    for r in csv.DictReader(open(f'{T}/verify/GREEK-BREAKS.tsv'), delimiter='\t'):
        MP_BREAK.add((r['page'], int(r['line'])))
        if r['drop']: MP_DROP.add((r['page'], int(r['drop'])))
    for r in csv.DictReader(open(f'{T}/verify/GREEK-DROPS.tsv'), delimiter='\t'):
        MP_DROP.add((r['page'], int(r['line'])))
    for r in csv.DictReader(open(f'{T}/verify/GREEK-BANDS.tsv'), delimiter='\t'):
        MP_BANDS[(r['page'], int(r['line']))] = (r['letter'], r['strip_from'], r['strip_to'])

SECT = re.compile(r"^(\[b: .\] )?([ΑΒΓΔΕϚΖΗΘΙΚΛΜ]{1,3}['ʹ΄´′]\.|Ἐρώτησις|Ἀπόκρισις)")
def is_head(line, prev):
    t = re.sub(r'^\[b: .\] ', '', line)
    letters = [c for c in t if c.isalpha()]
    if letters and all(not c.islower() for c in letters): return True          # ΔΙΔΑΣΚΑΛΙΑ Β'. / ΤΟΥ ΕΝ ΑΓΙΟΙΣ …
    return prev is not None and prev.startswith('ΔΙΔΑΣΚΑΛΙΑ') and len(t.split()) <= 10   # its title line

def join(items):
    # join: hyphenated breaks close up; an anchor or band marker inside a broken word moves after it
    out, pend = '', []          # pend = markers waiting for the end of a broken word
    for kind, t in items:
        if kind == 'para':
            m = re.search(r'(\[\d{4}\])\s*$', out)          # an anchor just placed opens the NEW paragraph
            if m: out = out[:m.start()].rstrip() + '\n\n' + m.group(1) + ' '
            else: out = out.rstrip() + '\n\n'
            continue
        if kind == 'anchor':
            if out.endswith('-'): pend.append(t)
            else: out += ('' if out.endswith('\n') or not out else ' ') + t + ' '
            continue
        bands = re.match(r'^(\[b: .\] )', t)
        if bands: t = t[len(bands.group(1)):]
        if out.endswith('-') and not out.endswith(' -'):
            w, _, rest = t.partition(' ')
            out = out[:-1] + w
            marks = pend + ([bands.group(1).strip()] if bands else [])
            out += (' ' + ' '.join(marks) if marks else '') + (' ' + rest if rest else '')
            pend = []
        else:
            sep = '' if (not out or out.endswith('\n') or out.endswith(' ')) else ' '
            out += sep + (bands.group(1) if bands else '') + t
    return re.sub(r'[ \t]+', ' ', out).strip()

def greek(ci):
    cid, (fp, fl, lp, ll) = chunks[ci]
    items = []   # (kind, text): 'anchor' | 'line' | 'para'
    prev = None
    for pdf in pages_of(fp, lp):
        if pdf in SKIP: continue
        lines = open(f'{K}/checked/p-{pdf:04d}.txt').read().split('\n')
        a = fl if pdf == fp else 1; b = ll if pdf == lp else len(lines)
        items.append(('anchor', f'[{gcol(pdf)}]'))
        for i in range(a, b + 1):
            if MP:
                pg = f'p-{pdf:04d}'; raw_ = lines[i - 1].strip()
                if (pg, i) in MP_DROP: continue
                bd = MP_BANDS.get((pg, i))
                if bd and bd[2] and raw_ == bd[1]: raw_ = bd[2]                  # the glued margin letter off
                if C.get('stripcalls'): raw_ = CALLRE.sub('', raw_).strip()      # Maximus: Combefis's note calls (b) (1) (ι΄) ¹⁹ off the Greek line
                line = nfc(patched(pdf, i, raw_))
                if not line: continue
                if (pg, i) in MP_BREAK: items.append(('para', ''))
                if '¶' in line:                                                   # mid-line paragraph break (Disputatio p-0195:8; several in one line: Quaestiones et dubia, heading + question + answer)
                    first, *others = line.split('¶')
                    items.append(('line', (f'[b: {bd[0]}] ' if bd else '') + first))
                    for second in others: items.append(('para', '')); items.append(('line', second))
                    continue
                items.append(('line', (f'[b: {bd[0]}] ' if bd else '') + line))
                continue
            line = nfc(patched(pdf, i, lines[i - 1].strip()))
            if not line: continue
            head = is_head(line, prev)
            if head or SECT.match(line) or (prev is not None and is_head(prev, None) and not head):
                items.append(('para', ''))
            items.append(('line', line))
            prev = line
    while C.get('stripcalls') and items and items[-1][0] == 'anchor': items.pop()      # Maximus: a trailing page anchor with no kept line after it (the chunk ends on dropped junk lines) belongs to the next chunk
    return join(items)


# ---------- Latin-only chunks (LATIN-ONLY-SPEC.md): the Latin column IS the source ----------
def latin_source(ci, app):
    """raw/kraken/<work>/latin-checked/<cid>.tsv (kt-apply-latin.py) -> source text: a [col] anchor at each column's first kept
    line, Migne's Latin-column notes (APP['latin']) as [n:]/[nt:], paragraph breaks from the plate's geometry, joined by join()."""
    cid = chunks[ci][0]
    rows = [l.rstrip('\n').split('\t', 1) for l in open(f'{K}/latin-checked/{cid}.tsv') if l.strip()]
    geo = {}
    for l in open(f'{T}/{cid}.lines.tsv').read().split('\n')[1:]:
        if l: r = l.split('\t'); geo[r[0]] = (int(r[1]), int(r[3]))
    med = {}
    for tag, (x1, x2) in geo.items(): med.setdefault(tag[:7], []).append((x1, x2))
    med = {k: (statistics.median(a for a, _ in v), statistics.median(b for _, b in v)) for k, v in med.items()}
    heads = {r['replaces'].split(',')[0] for r in csv.DictReader(open(f'{T}/verify/LATIN-HEADS.tsv'), delimiter='\t') if r['chunk'] == cid}
    if C.get('stripcalls'):                                       # Maximus mo-015: the title block Kraken's scaffold does not carry (plate read 2026-11-06), from LATIN-HEADS.tsv rows whose tag is not a scaffold line
        have = {t_ for t_, _ in rows}
        hf = f'{T}/verify/LATIN-HEADS-RESTORED.tsv'
        pre = [(r['replaces'], r['text']) for r in csv.DictReader(open(hf), delimiter='\t') if r['chunk'] == cid and r['replaces'] not in have] if os.path.exists(hf) else []
        rows = pre + rows; heads |= {t_ for t_, _ in pre}
    notes = {}
    for rec in app.get('latin', {}).get(cid, []):                 # [tag, anchor, text, kind, nth, en]
        notes.setdefault(rec[0], []).append(rec)
    items, prev, prev_x2, seen_cols, in_head, last_ps = [], None, None, set(), False, None
    SENT = re.compile(r'[.?!:»]$')
    for tag, text in rows:
        pg, side = int(tag[1:5]), tag[6]
        col = '%04d' % (cmap[pg]['colLeft'] if side == 'L' else cmap[pg]['colRight'])   # 4 digits (PG 91 has 3-digit columns; Sophronius's were already 4)
        if (pg, side) not in seen_cols or (C.get('latin_acta') and (pg, side) != last_ps):   # Acta: the page's Latin columns interleave around the Greek band, so the anchor is re-emitted whenever the (page, side) changes (the English cards re-anchor the same way)
            seen_cols.add((pg, side)); items.append(('anchor', f'[{col}]'))
        last_ps = (pg, side)
        plain = re.sub(r'^\[b: .\] ', '', text)
        ishead = '+' in tag or tag in heads
        brk = False
        if ishead:
            brk = (not in_head) or plain.startswith(('Ex ms.', 'Interprete')) or (prev is not None and re.match(r'^[IVX]+\.( [A-D])?$', prev))
        else:
            x1, x2 = geo[tag]; m1, m2 = med[tag[:7]]
            if in_head: brk = True
            elif prev is not None and SENT.search(prev) and x1 > m1 + 35: brk = True
            elif prev is not None and SENT.search(prev) and prev_x2 is not None and prev_x2 < m2 - 250: brk = True
            if re.match(r'^Cap\. [IVX]+\.', plain) or re.match(r'^\d{1,2}\. [A-ZÆŒ«]', plain) or tag == 'p0220.R.42': brk = True
        if brk and prev is not None: items.append(('para', ''))
        # Migne's notes after their anchor word (the nth occurrence on the line); several on one line: right to left
        ins = []
        for rec in notes.get(tag, []):
            anchor, ntext, kind = rec[1], rec[2], rec[3]; nth = rec[4] if len(rec) > 4 else 0
            ms = [m_ for m_ in re.finditer(r'(?<!\w)' + re.escape(anchor), text)] or [m_ for m_ in re.finditer(re.escape(anchor), text)]
            if not ms: sys.exit(f'Latin note anchor {anchor!r} not on {tag}: {text!r}')
            m_ = ms[min(nth, len(ms) - 1)]
            ins.append((m_.end(), f' [{kind}: {ntext}]'))
        for pos, ins_t in sorted(ins, key=lambda x: -x[0]): text = text[:pos] + ins_t + text[pos:]
        items.append(('line', text))
        in_head = ishead; prev = plain; prev_x2 = None if ishead else geo[tag][1]
    rl = f'{T}/RESTORED-LINES.tsv'
    if C.get('stripcalls') and os.path.exists(rl):          # Maximus mo-015: Opusc. 12 ends in 7 Latin lines at the TOP of p-0089 (tags L.top1-4, R.top1-3), above Opusc. 13's Greek
        tops = [r for r in csv.DictReader(open(rl), delimiter='\t') if re.match(r'[LR]\.top\d', r['line']) and r['page'] == 'p-0089']
        for side in 'LR':
            rs = [r for r in tops if r['line'][0] == side]
            if rs: items.append(('anchor', '[%04d]' % (cmap[89]['colLeft'] if side == 'L' else cmap[89]['colRight'])))
            for r in rs: items.append(('line', nfc(r['greek'])))
    out = join(items)
    if C.get('stripcalls'):
        out = re.sub(r' +,', ',', out)
        out = re.sub(r'(?<![\w])(Et paulo post\.|Et post pauca\.|Et post pauxillum\s?[.:]|Et post\. nonnulla\.|Et post\. pusilla\s?:|Paulo post\.|Post aliqua\.|Post brevia\.)\s*', lambda m: '\n\n' + m.group(1) + '\n\n', out)   # Anastasius's link-formulas: a paragraph of their own, as in the English
        out = re.sub(r'(?<=\.) (Itaque si vult haereticus|Itaque si vult hereticus)', r'\n\n\1', out)   # the English's paragraph (So if he wishes not to be a heretic...)
        out = re.sub(r'\n{3,}', '\n\n', out)
    return out

# ---------- Latin twin (witness) ----------
regions = json.load(open(f'{K}/regions.json'))
_xml = None
def latin(pdf):
    global _xml
    if not C.get('xml'): return ''                      # PG 3 (Dionysius): no djvu coordinate XML on disk, so no Latin twin
    if _xml is None: _xml = open(os.path.join(ROOT, C['xml'])).read().split('<OBJECT ')
    boxes = [r['box'] for r in regions.get(f'p-{pdf:04d}', []) if r['class'] == 'MainText_ColLatin']
    out = []
    for line in re.findall(r'<LINE[^>]*>(.*?)</LINE>', _xml[pdf], re.S):
        ws = [w for c, w in re.findall(r'<WORD coords="([^"]+)"[^>]*>([^<]*)</WORD>', line)
              if (lambda x1, y2, x2, y1: any(b[0] <= (x1 + x2) / 2 <= b[2] and b[1] <= (y1 + y2) / 2 <= b[3] for b in boxes))(*map(int, c.split(',')[:4]))]
        if ws: out.append(' '.join(ws))
    return '\n'.join(out)

# ---------- English ----------
def card(cid):
    s = open(f'{T}/{cid}.en.md').read()
    body, _, rest = s.partition('\n## Notes')
    notes_txt, _, _ = rest.partition('\n## OCR')
    body = re.sub(r'^title:.*\n', '', body.lstrip()); body = re.sub(r'^---\s*\n', '', body.lstrip())
    if C.get('wrapnotes'):   # a hard-wrapped note runs on until the next [^n]: (the single-line regex kept only its FIRST line on the cruces page)
        notes = {m.group(1): re.sub(r'\s*\n\s*', ' ', m.group(2)).strip()
                 for m in re.finditer(r'^\[\^(\d+)\]:\s*(.*?)(?=\n\[\^\d+\]:|\n\s*\n|\Z)', notes_txt, re.M | re.S)}
    else:
        notes = {m.group(1): m.group(2).strip() for m in re.finditer(r'^\[\^(\d+)\]:\s*(.*)$', notes_txt, re.M)}
    return body.strip(), notes

def english(cid, sics, ns):
    """sics: {note_no: printed} -> [sic:]; ns: {note_no: migne_text} -> [n:]. Others -> cruces (returned)."""
    body, notes = card(cid)
    if C.get('stripcalls'): body = re.sub(r'(?<![\w^])\[(\d{1,3})\](?!\()', lambda m_: '[%04d]' % int(m_.group(1)), body)     # Maximus: the cards anchor columns as [364]; the builders want [0364]
    if C.get('unwrap'): body = re.sub(r'(?<!\n)\n(?!\n)', ' ', body)      # Sophronius: hard-wrapped cards (single newline = same paragraph)
    body = re.sub(r'^#{2,4} ', '', body, flags=re.M)     # so-020's `### Chapter` heads: plain text (no builder renders ###)
    body = body.replace('**', '')                      # Instruction heads: plain (the builder's *…* is italic only)
    crux = []; col = None; band = None
    def rep(m):
        n = m.group(1)
        if n in sics: return f' [sic: *{sics[n]}*]⟪{n}⟫'   # the translator's explanation still goes to the cruces
        if n in ns:   # Migne's own reference replaces ours; a translator's note that says MORE stays in the cruces
            keep = len(re.sub(r'^S\.\s*', '', notes.get(n, '')).strip()) > 30
            return f' [n: {ns[n]}]' + (f'⟪{n}⟫' if keep else '')
        return f'⟪{n}⟫'
    body = re.sub(r'\[\^(\d+)\]', rep, body)
    # locate the remaining notes for cruces.md
    for m in re.finditer(r'\[(\d{4})\]|\[b: ([A-D])\]|⟪(\d+)⟫', body):
        if m.group(1): col, band = m.group(1), None
        elif m.group(2): band = m.group(2)
        else:
            n = m.group(3); before = re.sub(r'\[[^\]]*\]|⟪\d+⟫', '', body[max(0, m.start() - 120):m.start()]).split()[-8:]
            crux.append((col, band, ' '.join(before).replace('*', '') if C.get('before_noital') else ' '.join(before), notes.get(n, '(note text missing)')))   # before_noital (Dionysius): the 8-word window can cut an italic run in half, and the lone * then mis-pairs with the note's own italics on the cruces page
    body = re.sub(r'⟪\d+⟫', '', body)
    body = re.sub(r'[ \t]+([,.;:·])', r'\1', re.sub(r'[ \t]{2,}', ' ', body))
    return body, crux

def frontmatter(ci, g, ctx=None):
    body = re.findall(r'\[(\d{4})\]', g)
    cols = body or [ctx]
    ctxv = ctx or cols[0]
    words = len(re.sub(r'\[[^\]]*\]', ' ', g).split())
    inc = ' '.join((re.sub(r'\[nt?: [^\]]*\]', ' ', g) if isla(ci) else g).split()[:14]).replace('"', '\\"')   # Latin-only: Migne's notes are not the incipit
    return '\n'.join(['---', f'workKey: "{KEY}"', f'work: "{W["title"]}"', f'workEn: "{W["titleEn"]}"',
        f'authors: ["{W["author"]}"]', 'series: "pg"', f'volume: {C["vol"]}', f'language: "{"la" if isla(ci) else "grc"}"',
        f'chunk: {ci + 1}', f'chunkCount: {N}', f'colContext: "{ctxv}"', f'colFirst: "{cols[0]}"',
        f'colLast: "{cols[-1]}"', f'words: {words}', f'incipit: "{inc}"', (f'latinSource: "ours-djvu-ocr-image-checked"' if isla(ci) else f'greekSource: "{W.get("greekSource", "ours-vision-ocr")}"'), '---', '']), cols, words

if __name__ == '__main__':
    APP = json.load(open(f'{T}/notes/APPARATUS.json')) if os.path.exists(f'{T}/notes/APPARATUS.json') else {}
    SICS = json.load(open(f'{T}/verify/SIC-MAP.json')) if os.path.exists(f'{T}/verify/SIC-MAP.json') else {}
    gdir, ldir, edir = (os.path.join(ROOT, d, KEY) for d in ('src/greek', 'src/pg-latin', 'src/english'))
    for d in (gdir, ldir, edir): os.makedirs(d, exist_ok=True)
    man = {'workKey': KEY, 'series': 'pg', 'volume': C['vol'], 'title': W['title'], 'titleEn': W['titleEn'],
           'authors': [W['author']], 'citRange': W['citRange'], 'chunkCount': N, 'greekSource': W.get('greekSource', 'ours-vision-ocr'),
           'builtBy': 'scripts/kt-to-site.py (kt method: translated before site chunking; cuts are the translators\')',
           'chunks': []}
    allcrux = []; placed_g = set(); placed_all = set(); prev_g = ''
    def base(x): return ''.join(c for c in ud.normalize('NFD', x.lower()) if ud.category(c) in ('Ll', 'Lu', 'Lo'))
    def find_word(g, word, start):
        """end offset of `word` (or its letters, accents ignored) at or after `start`; multiword allowed"""
        word = {'προεσημηνύσαμεν': 'προεσημηνήσαμεν', 'ἀφαρῇ': 'ἀφρῇ'}.get(word, word)   # note reader's spelling vs ours
        i = g.find(word, start)
        if i >= 0: return i + len(word)
        want = base(word)
        for m in re.finditer(r'\S+', g[start:]):
            for k in (1, 2):                                   # one token, or two (ἀλλὰ χοῦ)
                toks = re.findall(r'\S+', g[start + m.start():])[:k]
                if base(''.join(toks)) == want or (len(want) > 4 and base(toks[0]).startswith(want[:-1]) and k == 1):
                    end = start + m.start() + len(' '.join(toks))
                    while end > 0 and g[end - 1] in ',.·;»':
                        end -= 1
                    return end
        return None
    for ci, (cid, (fp, fl, lp, ll)) in enumerate(chunks):
        g = latin_source(ci, APP) if isla(ci) else greek(ci)
        for ckey, items in APP.get('greek', {}).items():           # Migne's numbered notes, keyed to the GREEK
            if cid not in ckey.split('|'): continue
            for page, word, txt in items:
                if not txt.strip(): continue                           # an unprinted variant line: listed, never placed
                if ((cid, page, word) in placed_g and not C.get('multinote')) or ((page, word, txt.strip()) in placed_all and (page, word, txt.strip()) not in C.get('twins', ())): continue   # multinote (EH): two different variants may stand on the same word of one page
                if page not in cmap: continue
                gm = re.sub(r'\[n: [^\]]*\]', lambda m_: '\0' * len(m_.group()), g)   # search with earlier notes masked: a note's own words are not anchors
                anc = f'[{gcol(page)}]'; start = gm.find(anc)
                if start < 0: continue
                ln_ = (APP.get('greekLines', {}).get(f'{page}|{word}|{txt.strip()}') or {}).get('line')
                if ln_:                                                  # Moschus: begin the search at the note's own line
                    ltok = nfc(open(f'{K}/checked/p-{page:04d}.txt').read().split('\n')[ln_ - 1]).split()[1:4]
                    l0 = nfc(patched(page, ln_, open(f'{K}/checked/p-{page:04d}.txt').read().split('\n')[ln_ - 1].strip())).split()
                    if C.get('lineinitial') and l0 and base(word) and base(l0[0]).startswith(base(word)[:max(3, len(base(word)) - 2)]):
                        ltok = l0[:3]                            # blind read 2026-11-05: the anchor IS the line's first word; searching from
                                                                 # word 2 began past it (Πιθιανῶν, φήσωμεν, [ἐ]σεις were never placed). Start AT the line.
                    m_ = re.compile(r'(?:\s|\0)+'.join(re.escape(t_) for t_ in ltok)).search(gm, start) if ltok else None   # earlier notes sit between the line's words as \0 runs
                    if m_: start = m_.start()
                nth = {(940, 'ἑπτὰ'): 3, **C.get('nth', {})}.get((page, word), 1)   # blind read R5: Migne's mark is on the THIRD ἑπτὰ of the page (Αἱ γὰρ ἑπτὰ, p0940.37)
                for _ in range(nth - 1):
                    k = gm.find(word, start)
                    if k >= 0: start = k + len(word)
                hit = find_word(gm, word, start)
                if hit is None: continue
                if MP:                                                   # a note belongs to ITS page's column: never look past the next column anchor
                    nx = re.search(r'\[\d{4}\]', gm[start + len(anc):])
                    if nx and hit > start + len(anc) + nx.start(): continue
                if C.get('anglenotes'): txt = txt.replace('[', '⟨').replace(']', '⟩')   # Combefis's `lemma] reading` and `[…]` inside a note would end the marker early (the builder reads [^\]]*)
                g = g[:hit] + f' [n: {txt}]' + g[hit:]; placed_g.add((cid, page, word)); placed_all.add((page, word, txt.strip()))
        e, crux = english(cid, SICS.get(cid, {}), APP.get('english', {}).get(cid, {}))
        ctx = None
        if fl > 1 and ci > 0 and LANG.get(chunks[ci - 1][0]) == LANG.get(cid) and not (C.get('stripcalls') and (re.findall(r'\[\d{4}\]', prev_g) or [''])[-1] != f'[{gcol(fp)}]'):   # (LANG guard: a Greek chunk after a Latin one keeps its anchor)   # opens mid-page: the column anchor belongs to the previous chunk; this one carries it as colContext only
            ctx = f'{gcol(fp)}'
            g = re.sub(r'^\[' + ctx + r'\]\s*', '', g, count=1)
            e = re.sub(r'\[' + ctx + r'\]\s*', '', e, count=1)
        fm, cols, words = frontmatter(ci, g, ctx)
        prev_g = g
        allcrux += [(ci + 1, cid) + c for c in crux]
        pages = [p for p in pages_of(fp, lp) if p not in SKIP]
        lat = '\n\n'.join(f'[{lcol(p)}] ' + latin(p) for p in pages)
        n4 = f'{ci + 1:04d}.md'
        man['chunks'].append({'chunk': ci + 1, 'file': n4, 'source': cid, 'colFirst': cols[0], 'colLast': cols[-1],
                              'words': words, 'pdfPages': pages, **({'language': LANG.get(cid, 'grc')} if LANG else {})})
        if DRY: print(n4, cid, cols[0], cols[-1], words); continue
        open(f'{gdir}/{n4}', 'w').write(fm + '\n' + g + '\n')
        open(f'{edir}/{n4}', 'w').write(fm + '\n' + e + '\n')
        if isla(ci):
            open(f'{ldir}/{n4}', 'w').write(f'<!-- No twin: Migne prints this oration in Latin only; the Latin IS the source (src/greek/{KEY}/{n4}). -->\n')
        elif not C.get('xml'): open(f'{ldir}/{n4}', 'w').write(f'<!-- No Latin twin for {KEY} chunk {ci + 1} ({cid}): there is no coordinate-bearing OCR of this volume on disk. The facing Latin (Cordier) is on the plate beside every Greek line. -->\n')
        else: open(f'{ldir}/{n4}', 'w').write(f'<!-- Latin twin for {KEY} chunk {ci + 1} ({cid}). Facing Latin columns of pdf pages '
            f'{pages[0]}–{pages[-1]}, WHOLE pages (the twin can start before and run past the Greek). Source: {C["xml"]} '
            f'(archive.org OCR). ⛔ WITNESS, NOT AUTHORITY. Built by scripts/kt-to-site.py -->\n\n{lat}\n')
    if DRY: sys.exit()
    man['colFirst'] = man['chunks'][0]['colFirst']; man['colLast'] = man['chunks'][-1]['colLast']
    man['words'] = sum(c['words'] for c in man['chunks'])
    json.dump(man, open(f'{gdir}/manifest.json', 'w'), ensure_ascii=False, indent=2)
    json.dump({'workKey': KEY, 'source': C['xml'], 'builtBy': 'scripts/kt-to-site.py',
               'role': 'WITNESS for adjudication and vocabulary. Not authority, not the apparatus source.',
               'chunks': [{'chunk': c['chunk'], 'pdfPages': c['pdfPages']} for c in man['chunks']]},
              open(f'{ldir}/manifest.json', 'w'), ensure_ascii=False, indent=2)
    # PLATE FIGURES (data/briefs/PG-FIGURES.md): a work with data/plate-figures/<work>.tsv gets its `[fig: fNN | caption]` blocks injected into the
    # fresh, unstamped Greek (before mark-sentences, which is why it lives here). The English is NOT touched: the translator's card carries the same
    # markers. A work with no tsv never reaches this branch (its output is byte-identical to before figures existed).
    FIGFAIL = 0
    if os.path.exists(os.path.join(ROOT, 'data/plate-figures', f'{work}.tsv')):
        import subprocess
        FIGFAIL = subprocess.run(['node', os.path.join(ROOT, 'scripts/inject-plate-figures.mjs'), work, '--pg'], cwd=ROOT).returncode
    with open(f'{edir}/cruces.md', 'w') as o:
        o.write(f'# Cruces — {KEY}\n\nTranslators\' notes (kt method, 2026-10-27), moved out of the running English. Each is keyed by '
                'chunk, column and band, and quotes the English words it follows. Plate verdicts: '
                f'`translate/{work}/' + ('IMAGE-CHECK.tsv' if C.get('stripcalls') else 'verify/VERDICTS.tsv') + f'`. Glossary: `translate/{work}/GLOSSARY.md`. In the English, ⟨…⟩ marks words '
                'we supply where the printed sentence needs them (whether the plate lost them or Migne\'s text never had them); '
                'each has a note below.\n\n')
        cur = None
        for ci, cid, col, band, before, txt in allcrux:
            if ci != cur: o.write(f'\n## Chunk {ci:04d} ({cid})\n\n'); cur = ci
            o.write(f'- **{col}{band or ""}** · …{before} — {txt}\n')
        placed_words = {(p_, w_) for _, p_, w_ in placed_g}
        miss = [n for n in APP.get('unplaced', [])] + [
            {'page': f'p-{p_:04d}', 'series': 'numbered', 'marker': None, 'text': t_ or '(variant line unprinted)', 'greekWord': w_}
            for k_, its in APP.get('greek', {}).items() for p_, w_, t_ in its if (p_, w_) not in placed_words]
        allg = sum(len(v) for v in APP.get('greek', {}).values())
        o.write(f'\n## Migne\'s notes not placed in the running text\n\nMigne\'s foot-of-page apparatus was read for every page '
                f'(translate/{work}/notes/result-*.jsonl). Placed in the text: {len(placed_all) if C.get("multinote") else len(placed_g)} of {allg} numbered Greek notes, and the '
                'Scripture notes whose quotation a translator had marked. The rest are listed here by page: notes to Migne\'s own '
                'prefatory notice, his cautions on the Latin, and Scripture references with no marked quotation.' + C.get('unplaced_extra', '') + '\n\n')
        _combefis = [n for n in miss if n.get('set') in ('vita', 'acta')]      # Combefis's endnotes (Vita, Acta): a section of their own; the Opuscula's `notae` records carry no `set` and print as before
        miss = [n for n in miss if n.get('set') not in ('vita', 'acta')]
        for n in miss:
            o.write(f"- p. {n['page'][2:]} ({n.get('series')}, {n.get('marker') or ('[number illegible]' if C.get('bimnote') and n.get('markerState') == 'illegible' else 'marker illegible')}): {n['text']}" + (f" (other copy: {n['bim']})" if C.get('bimnote') and n.get('bim') else '')
                    + (f" — keyed to {n.get('latinWord') or n.get('greekWord') or ''}" if (n.get('latinWord') or n.get('greekWord')) else '')
                    + (f" — **working translation** (a first reading by the apparatus reader, not yet reviewed): {n['en']}" if C.get('showen') and n.get('en') else '') + '\n')
        if _combefis:
            o.write("\n## Combefis's notes (Latin as printed, with a working translation)\n\nCombefis's endnotes to this work, printed after the Greek and Latin of the Acts (Latin, with Greek citations), in continuous paragraphs without call marks in our text. "
                    "Each is given as printed, keyed by the lemma it opens with, with a working translation (a first reading by the apparatus reader, not yet reviewed).\n\n")
            for n in _combefis:
                _rt = n.get('refersTo'); _rt = (_rt.get('where') if isinstance(_rt, dict) else _rt) or ''
                o.write(f"- **{n.get('id', '')}** · p. {n['page'][2:]} ({n.get('cols', '')}), on «{n.get('lemma', '')}»" + (f" [{_rt}]" if _rt else '') + f": {n['text']}"
                        + (f" — **working translation**: {n['en']}" if n.get('en') else '') + '\n')
        for col_, txt_ in (C.get('clipped') or {}).items():          # a column our scan does not show whole: marked here, not counted among the plate reads
            o.write(f'\n## Column {col_}: {"ink-damaged" if C.get("blotted") and col_ not in C.get("clippedcols", []) else "clipped"} in our scan\n\n**{col_}** \u00b7 {txt_}\n')
        if C.get('splice') and os.path.exists(f'{T}/SPLICE.tsv'):
            _sr = list(csv.DictReader(open(f'{T}/SPLICE.tsv'), delimiter='\t')); _mp = [r['page'] for r in _sr if r['source'].startswith('merton')]
            if _sr: o.write(f'\n## Spliced pages\n\nThe plate image of {len(_sr)} pages (pp. {", ".join(r["page"] for r in _sr)}) is spliced in from outside its place in our first scan: {len(_mp)} of them (pp. {", ".join(_mp)}) from a second copy of the volume (the Merton copy), the rest our own leaves moved from another position in the scan. Each was matched to its columns by the corner numbers. Pencil marks on the second copy are not Migne\'s.\n')
        pef = f'{T}/verify/PRINT-ERRORS.tsv'; icf = f'{T}/IMAGE-CHECK.tsv'
        if C.get('stripcalls') and os.path.exists(pef) and os.path.exists(icf):      # Maximus: the plate check's M rows are the [sic:] layer, listed here, NOT applied to the Greek
            ic = list(csv.DictReader(open(icf), delimiter='\t')); cnt = {v: sum(1 for r in ic if r['verdict'] == v) for v in 'RMP?'}
            cnt['M'] += C.get('m_extra', 0)        # Ambigua: p744.02 «λώγῳ» (M) was read by an image reader and is not a sheet row; PRINT-ERRORS lists it
            o.write('\n## Readings checked at the plate\n\nGreek source: our own reading of Migne\'s plates (a vision read, checked line by line against the page, then every doubtful reading '
                    'looked up again on the page image, 2026-11-06). Every reading the translators flagged '
                    f'({len(ic) + C.get("m_extra", 0)}) was looked up: {cnt["R"]} were slips in our own transcription and are corrected in the Greek without comment; {cnt["M"]} are Migne\'s{(" (" + C.get("editor", "Combefis") + "\'s)") if C.get("editor", "Combefis") else ""} own type, '
                    'wrong or irregular on the page itself (the Greek stands as printed; where the sense needs it the English follows the corrected reading); '
                    f'{cnt["P"]} are readings where the plate prints the form the translator doubted (Migne\'s text, kept); {cnt["?"]} were not settled at the plate'
                    + ((lambda cl_: f' (of them {sum(1 for r in ic if r["verdict"] == "?" and r["comment"].lower().startswith("blotted"))} are blotted marks on the {len(cl_)} columns {", ".join(cl_[:-1])} and {cl_[-1]}: not readable on our scan or on the other copies, not settled at the plate, and not counted as plate reads)')(list(C["clipped"])) if C.get('blot_clause') and C.get('clipped') else '')
                    + ((lambda cl_: f' (of them {sum(1 for r in ic if r["verdict"] == "?" and "blot" in r["comment"].lower() and r["tag"].startswith(tuple(C["clippedpage"])))} stand on the ink-blotted columns {", ".join(cl_[:-1])} and {cl_[-1]}: the hidden letters are supplied from the sense, the Septuagint and the facing Latin, not checked against the plate, and not counted as plate reads)')(list(C["clipped"])) if C.get('blotted') and C.get('clippedpage') and not C.get('clippedcols') and not C.get('blot_clause') else '')
                    + (f' (of them {sum(1 for r in ic if r["verdict"] == "?" and r["tag"].startswith(tuple(C["clippedpage"]) if isinstance(C["clippedpage"], list) else C["clippedpage"]))} stand on the clipped {"columns " + " and ".join(C["clipped"]) if isinstance(C["clippedpage"], list) else "column " + next(iter(C["clipped"]))}: not plate-checkable, supplied from another transcription, and not counted as plate reads)' if C.get('clipped') and C.get('clippedpage') and not C.get('blotted') else '')
                    + ((lambda bl_, cl_: f' (of them {sum(1 for r in ic if r["verdict"] == "?" and r["comment"].lower().startswith("blotted"))} stand on the {len(bl_)} ink-blotted columns {", ".join(bl_[:-1])} and {bl_[-1]}: the hidden letters are supplied from the sense and the facing Latin, not checked against the plate, and not counted as plate reads; the line ends of the clipped columns {", ".join(cl_[:-1])} and {cl_[-1]} were read on a second copy)')([c_ for c_ in C["clipped"] if c_ not in C["clippedcols"]], list(C["clippedcols"])) if C.get('blot_prefix') and not C.get('blot_clause') else '')
                    + ((lambda bl_, cl_: f' (of them {sum(1 for r in ic if r["verdict"] == "?" and "blotted scan" in r["comment"].lower() and int(r["tag"][1:5]) not in C.get('clip_pages', (502, 514, 516, 530)))} stand on the {len(bl_)} ink-blotted columns {", ".join(bl_[:-1])} and {bl_[-1]}, and {sum(1 for r in ic if r["verdict"] == "?" and "clipped scan" in r["comment"].lower())} on the clipped {("columns " + ", ".join(cl_[:-1]) + " and " + cl_[-1]) if len(cl_) > 1 else ("column " + cl_[0])}: the hidden letters are supplied from the sense, the transcription and the facing Latin ({C.get("witness_stop", "the transcription stops before the last four pages")}), not checked against the plate, and not counted as plate reads)')([c_ for c_ in C["clipped"] if c_ not in C["clippedcols"]], list(C["clippedcols"])) if C.get('clippedcols') and not C.get('blot_prefix') else '') + '. ' + ((C['second_copies'] + ' ') if C.get('second_copies') else '') + (
                    'No misprint is marked `[sic:]` in the English: that mark claims a defect in Migne\'s page and waits on a full-page reading of each column. ' +
                    f'The {cnt["M"]} print-error rows:\n\n'))
            o.write('| page.line | printed | read as | note |\n|---|---|---|---|\n')
            for r in csv.DictReader(open(pef), delimiter='\t'):
                cell = lambda x: (x or '').replace('|', '/').replace('\n', ' ')
                o.write(f"| {r['tag']} | {cell(r['printed'])} | {cell(r['reading'])} | {cell(r['comment'])} |\n")
            if C.get('pressvariants'):            # two clean copies of the same plate disagree: a press variant, not a misprint ([sic:] is NOT used)
                o.write('\n**Press variant** (the two copies of Migne\'s plate we hold differ; not a misprint, no `[sic:]`):\n\n')
                for pv_ in C['pressvariants']: o.write(f'- {pv_}\n')
        vf = f'{T}/verify/VERDICTS.tsv'
        if os.path.exists(vf):
            if MP: o.write('\n## Readings checked at the plate\n\nEvery reading the translators flagged was looked up on the page image '
                    '(2026-11-04). **migne** = the plate prints it (Migne\'s own text); the Greek stands as printed. '
                    'Of the 1,018 flagged readings, 648 were slips in our own transcription and are corrected in the Greek without comment; '
                    'this table lists the 368 where the plate agrees with the machine reading: 208 where Migne\'s type is itself wrong and the '
                    'English follows the corrected reading, 146 where the translator suspected a misprint but the plate prints that very form '
                    '(Migne\'s own text, so not emended), and 14 not settled at the plate. No misprint is marked `[sic:]` in the English: '
                    'that mark claims a defect in Migne\'s page and waits on a full-page reading of each column.\n\n')
            else: o.write('\n## Readings checked at the plate\n\nEvery reading the translators flagged, looked up on the page image '
                    '(2026-10-27). **migne** = the plate prints it (Migne\'s own text; a misprint carries `[sic:]` in the English where '
                    'a note marked the spot); **ours** = a slip in our transcription, corrected in the Greek; **neither** = worn type.\n\n')
            o.write('| page.line | printed | read as | kind | verdict | plate |\n|---|---|---|---|---|---|\n')
            for r in csv.DictReader(open(vf), delimiter='\t'):
                cell = lambda x: x.replace('|', '/').replace('\n', ' ')
                o.write(f"| {r['tag']} | {cell(r['printed'])} | {cell(r['reading'])} | {r['kind']} | {r['verdict']} | {cell(r['plate'])} |\n")
    if LANG and C.get('latin_acta'):                          # Maximus, Acta: eight Latin-only chunks, one image-check file each, plus the pass-2 rows that replace the `?` rows
        p2 = {}
        if os.path.exists(f'{T}/verify/LATIN-PASS2.tsv'):
            for r in csv.DictReader(open(f'{T}/verify/LATIN-PASS2.tsv'), delimiter='\t'): p2[(r['tag'], r['printed'])] = r
        nrow = []
        for cid_ in sorted(c for c in LANG):
            for r in csv.DictReader(open(f'{T}/IMAGE-CHECK-LATIN-{cid_}.tsv'), delimiter='\t'):
                if r['verdict'] == '?' and (r['tag'], r['printed']) in p2: r = dict(p2[(r['tag'], r['printed'])], chunk=cid_)
                nrow.append(r)
        cnt = {v: sum(1 for r in nrow if r['verdict'] == v) for v in 'RMP?'}
        nfill = [r for r in nrow if 'w9284' in (r['printed'] or '') + (r['reading'] or '')]
        with open(f'{edir}/cruces.md', 'a') as o:
            o.write("\n## The Latin-only pieces: readings checked at the plate\n\nThe letter to the monks of Calaris, the *Epistola* of Anastasius to Theodosius of Gangra and the *Hypomnesticon* "
                    "survive only in the Latin of Anastasius Bibliothecarius, which Migne prints without a Greek column; the Latin column is therefore the source, and it stands facing the English. "
                    f"Every reading the translators flagged ({len(nrow)}) was looked up on the page image (2026-12-07; the rows left undecided on our own scan were read again on two other copies): "
                    f"{cnt['R']} were slips in our transcription of the scan and are corrected without comment; {cnt['M']} are Migne's own type, wrong or irregular on the page itself "
                    f"(the Latin column prints it as he did; the English follows the corrected reading); {cnt['P']} are readings where the plate prints the form the translator doubted (Migne's text, kept); "
                    f"{cnt['?']} were not settled at the plate. {len(nfill)} of the rows concern words the scan had dropped and that a second printing (PL 129, Anastasius's *Collectanea*) supplied: "
                    "each was looked up at the PG plate; a supplied word the plate prints stands without its bracket, one the plate does not print was struck out. The unsettled and kept rows:\n\n")
            o.write('| page.line | the scaffold read | reading | verdict | note |\n|---|---|---|---|---|\n')
            for r in nrow:
                if r['verdict'] == 'R': continue
                cell = lambda x: (x or '').replace('|', '/').replace('\n', ' ')
                o.write(f"| {r['tag']} | {cell(r['printed'])} | {cell(r['reading'])} | {r['verdict']} | {cell(r['comment'])} |\n")
    elif LANG and C.get('stripcalls'):                        # Maximus mo-015 (Opusc. 12): Latin-only chunk of a mostly Greek work
        lf = f'{T}/IMAGE-CHECK-LATIN.tsv'
        with open(f'{edir}/cruces.md', 'a') as o:
            nrow = [r for r in csv.DictReader(open(lf), delimiter='\t')]
            cnt = {v: sum(1 for r in nrow if r['verdict'] == v) for v in 'RMP?'}
            o.write("\n## Opusculum 12 (Latin only): readings checked at the plate\n\nOpusculum 12 survives only in Anastasius's Latin, which Migne prints "
                    "without a Greek column (cols. 141-146); the Latin column is therefore the source and is translated as it stands. Every reading the translator flagged "
                    f"({len(nrow)}) was looked up on the page image (2026-11-06): {cnt['R']} were slips in our transcription of the scan and are corrected without comment; "
                    f"{cnt['P']} are readings where the plate prints the form the translator doubted (Migne's text, kept); {cnt['?']} were not settled at the plate "
                    "(a blotted word, and the line that carries Combefis's footnote 91, which is apparatus and not text). The unsettled and kept rows:\n\n")
            o.write('| page.line | the scaffold read | reading | verdict | note |\n|---|---|---|---|---|\n')
            for r in nrow:
                if r['verdict'] == 'R': continue
                cell = lambda x: (x or '').replace('|', '/').replace('\n', ' ')
                o.write(f"| {r['tag']} | {cell(r['printed'])} | {cell(r['reading'])} | {r['verdict']} | {cell(r['comment'])} |\n")
    elif LANG:                                                # Latin-only chunks: two more cruces sections (LATIN-ONLY-SPEC.md section 4)
        with open(f'{edir}/cruces.md', 'a') as o:
            o.write("\n## Migne's notes to the Latin-only orations, in English\n\nOrations I, III and VI survive in Migne only in Latin, so his Latin-column apparatus stands "
                    "in the Latin text as `[n:]` (a locator) or `[nt:]` (prose). Each prose note is listed here with a **working translation of Migne's note** "
                    "(a first reading, not yet reviewed), by column and Latin anchor word.\n\n")
            for cid_, recs in sorted(APP.get('latin', {}).items()):
                for tag, anchor, ntext, kind, *rest in recs:
                    if kind != 'nt': continue
                    pg_ = int(tag[1:5]); col_ = cmap[pg_]['colLeft'] if tag[6] == 'L' else cmap[pg_]['colRight']
                    o.write(f"- **{col_}** · Latin *{anchor}* ({cid_}) — working translation of Migne's note: {(rest[1] if len(rest) > 1 and rest[1] else '(no English recorded)')}\n")
            lf = f'{T}/verify/LATIN-OVERRIDES.tsv'
            nrow = list(csv.DictReader(open(lf), delimiter='\t'))
            cnt = {v: sum(1 for r in nrow if r['verdict'] == v) for v in 'MP?'}
            o.write("\n## Readings checked at the plate: Orations I, III, VI\n\nMigne prints these orations in Latin only. Every reading the translators flagged (949) "
                    "was looked up on the page image (2026-11-05): 910 were slips in our transcription of the scan and are corrected without comment; "
                    f"the table lists the other {len(nrow)}: {cnt['M']} where Migne's type is itself wrong (the Latin column prints it as he did; the English follows the corrected reading), "
                    f"{cnt['P']} where the plate prints the form the translator doubted (Migne's text, kept), {cnt['?']} not settled at the plate.\n\n")
            o.write('| page.line | the scaffold read | the Latin column prints | verdict |\n|---|---|---|---|\n')
            for r in nrow:
                cell = lambda x: x.replace('|', '/').replace('\n', ' ')
                o.write(f"| {r['tag']} | {cell(r['printed'])} | {cell(r['latin'])} | {r['verdict']} |\n")
    print(f'{N} chunks -> {gdir}, {ldir}, {edir}; {len(allcrux)} cruces')
    if FIGFAIL: print(f'⛔ plate figures: the injector exited {FIGFAIL} (a row skipped or malformed: read its warning above; preflight 6b fails the work until fixed)'); sys.exit(2)
