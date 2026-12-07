# GREEK-PATCHES brief — Maximus *Ambigua* (Sonnet, mechanical; coordinator Opus 2026-12-07)

The image check settled 2,008 spots on the plate; `kt-apply.py` wrote the corrections into `~/patrologia/raw/kraken/maximus-ambigua/checked/p-NNNN.txt`
(one file per page, one line per printed Greek line; line N of the file = tag `pNNNN.NN`; check this on the first few rows). **180 confirmed readings could not be
matched automatically**: they are listed in `verify/NOT-FOUND.txt` (format: `NOT FOUND <tag> <printed> <reading>`). Your job: turn each into rows of
`verify/GREEK-PATCHES.tsv` so the build applies them.

**Read first:** `../IMAGE-CHECK.tsv` (columns sheet slot chunk tag printed reading kind verdict comment). For each NOT FOUND tag, the plate's reading is the
`plate=` form in its comment if there is one (underscores = spaces; a form read on another copy carries a prefix (`BIM plate=`, `HARV plate=`, `DUP plate=`, `R2 BIM plate=`); underscores are already spaces in IMAGE-CHECK.tsv), else the `reading` column.

**Patch row format** (tab-separated; header already in the file — append, never rewrite existing rows):

    page	line	from	to	source
    p-0388	51	Δρὸς	πρὸς	HAND (coordinator/plate or table, not a table row): image-check R / plate (kt-apply NOT FOUND): <tag> <one-word why>

- `from` must be an EXACT substring of that line of `checked/p-NNNN.txt` as it now stands (copy it from the file, never from the table); `to` replaces its first
  occurrence. Keep `from` as short as is unique on the line.
- A word split across a line break (`τέ-|λειον`, `προσ-|πλέξας`): one row per line, each line keeping its own half with the hyphen (`τέ-` on the first, `λειον` on the
  second), exactly as the plate divides it.
- **A lost line** (rows saying «after the head», «(after …)», a MISSING row, or a whole line given as plate=): add it as a NEW line by patching the line BEFORE it:
  `from` = the end of that line, `to` = the same text + `¶` + the restored line (¶ = line break; the build splits on it). The restored text comes from the plate= form.
  Known restorations (check each is in NOT-FOUND or already in the checked text; if neither, add it), all read on the plate or BIM: p0673.06–07 «αὐτοὺς ἢ / ἀκολουθία τοῦ λόγου λέγειν βιάζεται καὶ μηδαμοῦ / εἶναι»;
  p0673.17 «μηδαμῶς / ὂν εἰσάγει. Θεὸν γὰρ ἡμεῖς εἶναί φαμεν, καὶ μηδα- / μοῦ τυγχάνειν» (a whole line the OCR dropped); p0673.24–25 «μένον τὸ φθειρόμενον τοῦτο πρᾶγμα, καὶ ἀληθέστε-»;
  p0673.40–41 «καὶ πάντων τῶν μὴ τοιούτων οἷος αὐτὸς ἦν ὁ διδά-»; p673 line 2 opens «οὗ τί γένοιτ᾿ ἂν ἀτοπώτερον;» (the OCR dropped «οὗ»: add it); p0672.51 «καὶ οὐδὲν» (a negative the translator left as […]);
  p0742.17 «ἀρετῆς ἕξιν τε καὶ ποιότητα σταυροῦταί τε καὶ»; p0742.50–51 «ἀφαιρε-|τικὴν ἀοριστίαν» (the OCR line there is Latin-column leak: replace it); «τοῦ Μονογενοῦς.» (MISSING row, reader I sheet 051 slot 8); p0726.22 «οὐ φέροντας.»;
  p0599 foot «Οὐκ οἶμαι τῆς ἀνθρωπίνης αὐτὸν γενέσεως ἐνταῦ-» (confirmed printed; the last line of the Greek column).
  Read the surrounding lines of the checked file to see what is there and where the restored words belong; never duplicate words already present.
- **Brackets «as printed»** (`[Fr. …]` rows): make the checked line carry the bracket exactly as the plate= form gives it (siglum included). If it already does, no row.
- **Stray «]» the plate does not print** (comment `no_bracket`): patch it out.
- **Never** a patch from a `P`, `M` or `?` row; never a word that is not in a plate= form or a reading confirmed R. If a NOT FOUND row cannot be placed (the words are
  not on that page's file at all), do not guess: list it in your report.

**Check before you finish:** run

    cd ~/patrologia && python3 -c "
    import csv
    for p in csv.DictReader(open('translate/maximus-ambigua/verify/GREEK-PATCHES.tsv'),delimiter='\t'):
        L=open(f'raw/kraken/maximus-ambigua/checked/{p[\"page\"]}.txt').read().split('\n')
        i=int(p['line']); line=L[i-1] if i-1<len(L) else ''
        if p['from'] not in line: print('NO', p['page'], p['line'], repr(p['from']), '|', line)
    "

(if the file's lines turn out 0-based, say so and use `L[i]`); every row must apply. Several rows on the same line apply in order: test them in order.
No other files; no web; no agents; no git. Final message: rows added, NOT FOUND rows placed / already present / unplaceable (list each unplaceable with why), and the check's output.
