# GREEK-PATCHES brief — Maximus *Ad Thalassium* (Sonnet, mechanical; coordinator Opus 2026-12-06)

The image check settled 2,936 spots on the plate; `kt-apply.py` wrote the corrections into `~/patrologia/raw/kraken/maximus-ad-thalassium/checked/p-NNNN.txt`
(one file per page, one line per printed Greek line; line N of the file = tag `pNNNN.NN`; check this on the first few rows). **139 confirmed readings could not be
matched automatically**: they are listed in `verify/NOT-FOUND.txt` (format: `NOT FOUND <tag> <printed> <reading>`). Your job: turn each into rows of
`verify/GREEK-PATCHES.tsv` so the build applies them.

**Read first:** `../IMAGE-CHECK.tsv` (columns sheet slot chunk tag printed reading kind verdict comment). For each NOT FOUND tag, the plate's reading is the
`plate=` form in its comment if there is one (underscores = spaces; a form read on Google Books starts `GB_plate=` / `GB_…plate=`), else the `reading` column.

**Patch row format** (tab-separated; header already in the file — append, never rewrite existing rows):

    page	line	from	to	source
    p-0388	51	Δρὸς	πρὸς	HAND (coordinator/plate or table, not a table row): image-check R / plate (kt-apply NOT FOUND): <tag> <one-word why>

- `from` must be an EXACT substring of that line of `checked/p-NNNN.txt` as it now stands (copy it from the file, never from the table); `to` replaces its first
  occurrence. Keep `from` as short as is unique on the line.
- A word split across a line break (`τέ-|λειον`, `προσ-|πλέξας`): one row per line, each line keeping its own half with the hyphen (`τέ-` on the first, `λειον` on the
  second), exactly as the plate divides it.
- **A lost line** (rows saying «after the head», «(after …)», a MISSING row, or a whole line given as plate=): add it as a NEW line by patching the line BEFORE it:
  `from` = the end of that line, `to` = the same text + `¶` + the restored line (¶ = line break; the build splits on it). The restored text comes from the plate= form.
  Known restorations (check each is in NOT-FOUND or already in the checked text; if neither, add it): p0137.52 Q1 opening «Τὰ πάθη αὐτὰ καθ᾿ ἑαυτὰ κακά, ἢ παρὰ τὴν»;
  p0138.53 Q2 opening «Εἰ πάντα τὰ εἴδη τὰ συμπληροῦντα τὸν κό-»; p0141.51 «Μερίζονται τοίνυν οἱ δαίμονες τὴν φαινομένην»; p0167.56 «κατὰ Πέτρον τὸν ἅγιον, καὶ πρακτικὸς»;
  p0183.01 «τῆς ὑπάρ-|ξεως αἴτιον.»; p0255.56 «Τυχὸν δέ τις τῶν σφόδρα φιλοκάλων ἐρεῖ φιλοτι-» (with «μούμενος» opening p0256.01); p0255.33 «… ἐνιδρύοντες ἐν»;
  p0326.49 «πετόμενον; καὶ τίς ὁ κλέπτης καὶ ἐπίορκος, καὶ τίς ὁ τούτου οἶκος· τίνα τὰ ξύλα, καὶ τίνες οἱ λίθοι;»; p0247.14 «ρειν τὸν κατὰ φύσιν.».
  Read the surrounding lines of the checked file to see what is there and where the restored words belong; never duplicate words already present.
- **Brackets «as printed»** (`[Fr. …]` rows): make the checked line carry the bracket exactly as the plate= form gives it (siglum included). If it already does, no row.
- **Stray «]» the plate does not print** (comment `no_bracket`): patch it out.
- **Never** a patch from a `P`, `M` or `?` row; never a word that is not in a plate= form or a reading confirmed R. If a NOT FOUND row cannot be placed (the words are
  not on that page's file at all), do not guess: list it in your report.

**Check before you finish:** run

    cd ~/patrologia && python3 -c "
    import csv
    for p in csv.DictReader(open('translate/maximus-ad-thalassium/verify/GREEK-PATCHES.tsv'),delimiter='\t'):
        L=open(f'raw/kraken/maximus-ad-thalassium/checked/{p[\"page\"]}.txt').read().split('\n')
        i=int(p['line']); line=L[i-1] if i-1<len(L) else ''
        if p['from'] not in line: print('NO', p['page'], p['line'], repr(p['from']), '|', line)
    "

(if the file's lines turn out 0-based, say so and use `L[i]`); every row must apply. Several rows on the same line apply in order: test them in order.
No other files; no web; no agents; no git. Final message: rows added, NOT FOUND rows placed / already present / unplaceable (list each unplaceable with why), and the check's output.
