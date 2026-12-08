#!/usr/bin/env python3
"""Pseudo-Dionysius, *De mystica theologia* (mt-001..005, all Greek): the verify/ tables kt-to-site needs (2026-12-08; the pattern of my-tables.py,
but every row here is read at the plate in translate/dionysius-mt/IMAGE-CHECK.tsv, so nothing is derived from the translators' OCR tables).
Writes translate/dionysius-mt/verify/:
  GREEK-DROPS.tsv   Latin title/CAPUT/SYNOPSIS lines, lone band-letter lines and the Latin locator junk (all inside the five spans)
  GREEK-BREAKS.tsv  paragraph breaks: chapter heads' italic titles, the body, Cordier's three section starts in ch. 1 (§ II p0500.4, § III p0500.21)
  GREEK-PATCHES.tsv appended rows (idempotent: rows whose source starts 'MT-TABLES' are replaced): glued note calls, band-glued strays, and the
                    plate's italics (the five chapter titles + the three Greek book titles at p0517.11/14/26) as *...*
GREEK-BANDS.tsv is left as written at setup (18 letters, 5 strip rows; checked against checked/ then). Run from ~/patrologia."""
import csv, os, re, sys, unicodedata as ud
T = 'translate/dionysius-mt'; K = 'raw/kraken/dionysius-mt/checked/'
nfc = lambda s: ud.normalize('NFC', s)
def line(p, i): return nfc(open(f'{K}p-{p:04d}.txt').read().split('\n')[i - 1].strip())

chunks = []
for r in csv.DictReader(open(f'{T}/CHUNKS.tsv'), delimiter='\t'):
    a = re.match(r'p-(\d+):(\d+)', r['first']).groups(); b = re.match(r'p-(\d+):(\d+)', r['last']).groups()
    chunks.append((r['chunk'], int(a[0]), int(a[1]), int(b[0]), int(b[1])))
inrange = {}
for c, fp, fl, lp, ll in chunks:
    for p in range(fp, lp + 1):
        n = len(open(f'{K}p-{p:04d}.txt').read().split('\n'))
        for i in range((fl if p == fp else 1), (ll if p == lp else n) + 1): inrange[(p, i)] = c

# ---- DROPS: whole lines that are not Dionysius's Greek (text checked to be the junk the image check names) ----
DROPS = [(499, 4, 'the Latin title MYSTICA THEOLOGIA'), (499, 5, 'the Latin AD TIMOTHEUM'), (499, 6, 'a lone band letter A (the band is recorded at the heading line p0499.7)'),
         (499, 8, 'the Latin CAPUT I.'), (499, 10, 'the Latin SYNOPSIS CAPITIS (Cordier)'), (500, 47, 'the Latin locators of Cordier\'s notes p, q, r under the Greek (read ".ι.")'),
         (513, 1, 'a lone band letter A (the band is recorded at the heading line p0513.2)'), (513, 3, 'the Latin CAPUT II.'), (513, 6, 'the Latin SYNOPSIS CAPITIS (Cordier)'),
         (516, 44, 'the Latin SYNOPSIS CAPITIS (Cordier)'), (520, 32, 'the Latin CAPUT IV.'), (520, 35, 'the Latin SYNOPSIS CAPITIS (Cordier)')]
for p, i, w in DROPS: assert (p, i) in inrange, (p, i)
with open(f'{T}/verify/GREEK-DROPS.tsv', 'w') as o:
    o.write('page\tline\ttext\twhy\n')
    for p, i, w in DROPS: o.write(f'p-{p:04d}\t{i}\t{line(p, i)}\t not Greek text: {w}\n'.replace('\t not', '\tnot'))

# ---- BREAKS ----
BREAKS = [(499, 7, 'chapter head (after the title block)'), (499, 9, 'chapter title'), (499, 11, 'body'), (500, 4, 'section II (Cordier)'), (500, 21, 'section III (Cordier)'),
          (513, 4, 'chapter title'), (513, 7, 'body'),
          (516, 42, 'chapter title'), (516, 45, 'body'),
          (520, 33, 'chapter title'), (520, 36, 'body'),
          (523, 41, 'chapter title'), (523, 43, 'body')]
D = {(p, i) for p, i, _ in DROPS}
for p, i, _ in BREAKS: assert (p, i) in inrange and (p, i) not in D, (p, i)
with open(f'{T}/verify/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for p, i, c in BREAKS: o.write(f'p-{p:04d}\t{i}\t{c}\t\t\n')

# ---- PATCHES (appended after the setup's rows; applied in file order by kt-to-site's patched()) ----
pf = f'{T}/verify/GREEK-PATCHES.tsv'
rows = [r for r in csv.DictReader(open(pf), delimiter='\t') if not r['source'].startswith('MT-TABLES')]
NEW = [
 # note calls and glued glyphs the image check read as such (IMAGE-CHECK.tsv, verdict R)
 (499, 20, 'δὲvα,', 'δὲ,', 'IMAGE-CHECK R p0499.20: vα is the note call 72 (plate δὲ⁷²,)'),
 (500, 23, '(γέλιον', 'γέλιον', 'IMAGE-CHECK R p0500.23: band C in the gutter; no bracket on the plate'),
 (513, 9, 'αὐτὸ τὸ»', 'αὐτὸ τὸ', 'IMAGE-CHECK P p0513.09: the » is call 92 (the plate prints αὐτὸ τὸ; the English follows variant 92 in the note)'),
 (513, 16, 'δὲ»,', 'δὲ,', 'IMAGE-CHECK R p0513.16: the » is call 93'),
 (516, 42, 'ιδε,Τίνες', 'Τίνες', 'IMAGE-CHECK R p0516.42: heading, italic title'),
 (516, 46, ',ριώτατα', 'ριώτατα', 'IMAGE-CHECK R p0516.46: κυ-|ριώτατα, stray comma'),
 (517, 3, 'τί»', 'τί', 'IMAGE-CHECK R p0517.03: the » is call 99'),
 (520, 43, 'ἐστιν»,', 'ἐστιν,', 'IMAGE-CHECK R p0520.43: the » is call 7'),
 # the plate's italics: the five chapter titles
 (499, 9, 'Τίς ὁ θεῖος γνόφος.', '*Τίς ὁ θεῖος γνόφος.*', 'plate italic: chapter 1 title'),
 (513, 4, 'Πῶς δεῖ', '*Πῶς δεῖ', 'plate italic: chapter 2 title (opens)'),
 (513, 5, 'πάντων αἰτίῳ, καὶ ὑπὲρ πάντα.', 'πάντων αἰτίῳ, καὶ ὑπὲρ πάντα.*', 'plate italic: chapter 2 title (closes)'),
 (516, 42, 'Τίνες αἱ', '*Τίνες αἱ', 'plate italic: chapter 3 title (opens)'),
 (516, 43, 'τικαί.', 'τικαί.*', 'plate italic: chapter 3 title (closes)'),
 (520, 33, 'Ὅτι οὐδὲν', '*Ὅτι οὐδὲν', 'plate italic: chapter 4 title (opens)'),
 (520, 34, 'ὑπεροχὴν αἴτιος.', 'ὑπεροχὴν αἴτιος.*', 'plate italic: chapter 4 title (closes)'),
 (523, 41, 'Ὅτι οὐδὲν', '*Ὅτι οὐδὲν', 'plate italic: chapter 5 title (opens)'),
 (523, 42, 'ὑπεροχὴν αἴτιος.', 'ὑπεροχὴν αἴτιος.*', 'plate italic: chapter 5 title (closes)'),
 # the three Greek book titles, italic on the plate
 (517, 11, 'Περὶ θείων ὀνομάτων', '*Περὶ θείων ὀνομάτων*', 'plate italic: book title'),
 (517, 14, 'Συμβολικῇ θεολογίᾳ', '*Συμβολικῇ θεολογίᾳ*', 'plate italic: book title'),
 (517, 26, 'Συμβολικῆς θεολογίας', '*Συμβολικῆς θεολογίας*', 'plate italic: book title'),
]
for p, i, a, b, w in NEW: assert (p, i) in inrange, (p, i)
with open(pf, 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for r in rows: o.write('\t'.join([r['page'], r['line'], r['from'], r['to'], r['source']]) + '\n')
    for p, i, a, b, w in NEW: o.write('\t'.join([f'p-{p:04d}', str(i), a, b, 'MT-TABLES ' + w]) + '\n')
print('drops', len(DROPS), '| breaks', len(BREAKS), '| patches', len(rows), '+', len(NEW))
