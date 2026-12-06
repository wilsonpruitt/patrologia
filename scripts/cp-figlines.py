#!/usr/bin/env python3
"""Computus (maximus-computus) only: put the plate's figures into the translator scaffolds as [fig:] lines.

Kraken reads the tables and wheels as noise. Run after kt-scaffold.py: in translate/maximus-computus/cp-NNN.md it
replaces each figure's noise lines (ranges below, read on the page images 2026-12-06) by the figure's own line
`[fig: fNN | ]`, placed where the plate prints the figure; a figure with no noise lines is inserted after its anchor
line. Ids and bboxes: data/plate-figures/maximus-computus.tsv. Idempotent (a regenerated scaffold is re-edited).
"""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = os.path.join(ROOT, 'translate/maximus-computus')
# page -> list of (first noise line, last noise line or None = insert after first, [ids], label)
FIGS = {
    617: [(10, 143, ['f01', 'f02'], 'wheel 1 (the laterculum), then the table (the κανόνιον): full page width, under the Latin «Ad hujus porro laterculi descriptionem …»')],
    634: [(15, 18, ['f03'], 'wheel 2 (the 532-year wheel), lower ¾ of the page')],
    635: [(1, 91, ['f04'], 'table 2 (two mirrored κανόνια), top half of the page; the Greek prose resumes «Ἔστιν οὖν ἡ τοῦ κανονίου διαγραφὴ τοιαύτη»')],
    639: [(23, None, ['f05'], 'wheel 3 (the weekday wheel of Part III), lower half of the page')],
}
for f in sorted(os.listdir(D)):
    if not re.fullmatch(r'cp-\d{3}\.md', f): continue
    t = open(os.path.join(D, f)).read()
    if '[fig: ' in t: continue
    out = []
    for line in t.split('\n'):
        m = re.match(r'p(\d{4})\.(\d{2,3}) \| ', line)
        if m:
            pg, ln = int(m.group(1)), int(m.group(2))
            hit = False
            for a, b, ids, label in FIGS.get(pg, []):
                if b is None and ln == a:
                    out.append(line)
                    out += [f'FIGURE | [fig: {i} | ]' for i in ids] + [f'       (the plate prints here: {label})']
                    hit = True
                elif b is not None and a <= ln <= b:
                    if ln == a:
                        out += [f'FIGURE | [fig: {i} | ]' for i in ids] + [f'       (the plate prints here: {label}; Kraken lines p{pg:04d}.{a:02d}–{b:02d} = its cells read as noise, removed)']
                    hit = True
            if hit: continue
        out.append(line)
    open(os.path.join(D, f), 'w').write('\n'.join(out))
    n = sum(l.startswith('FIGURE |') for l in out)
    if n: print(f, n, 'figure lines')
