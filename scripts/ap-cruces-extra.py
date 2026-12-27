#!/usr/bin/env python3
"""Pandect build, post-step: run AFTER kt-to-site.py antiochus-pandectes (which rewrites cruces.md) and BEFORE build-work-page-pg.mjs.
Appends the IMAGE-CHECK.tsv rows whose comment begins '[UNCERTAIN' (25: readings the plate does not settle; the text carries the
reading in the verdict column) as a table in src/english/antiochus-pandectes/cruces.md. Idempotent."""
import csv, re
F = 'src/english/antiochus-pandectes/cruces.md'
rows = [r for r in csv.DictReader(open('translate/palestine-p2/IMAGE-CHECK.tsv'), delimiter='\t') if r['comment'].startswith('[UNCERTAIN')]
s = open(F).read().replace("Translators' notes (kt method, 2026-10-27)", "Translators' notes (kt method, 2026-12-27)").replace('looked up on the page image (2026-10-27)', 'read on the page image (2026-12-27)').replace('looked up on the page image \n(2026-10-27)', 'read on the page image (2026-12-27)'); s = re.split(r'\n## Readings not settled at the plate\n', s)[0].rstrip('\n') + '\n'
cell = lambda x: (x or '').replace('|', '/').replace('\n', ' ')
s += ('\n## Readings not settled at the plate\n\nThese %d readings could not be settled on the plate: the letters are worn or blotted in both copies we hold. '
      'The Greek carries the reading in the third column, supplied from the sense, the parallel passage or the facing Latin; the note says on what ground.\n\n'
      '| page.line | printed | read as | note |\n|---|---|---|---|\n') % len(rows)
for r in rows: s += f"| {r['tag']} | {cell(r['printed'])} | {cell(r['reading'])} | {cell(re.sub(r'^\[UNCERTAIN[^\]]*\]\s*', '', r['comment']))} |\n"
open(F, 'w').write(s); print(len(rows), 'uncertain rows listed in', F)
