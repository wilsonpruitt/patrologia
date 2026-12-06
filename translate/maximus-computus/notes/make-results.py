#!/usr/bin/env python3
"""Maximus, Computus: Migne's numbered FOOT NOTES (FOOTNOTES-A/B/C.tsv, read at the plate) -> notes/result-1.jsonl in the form place.py expects
(series 'numbered', column 'greek', anchorWord, anchorLine = the checked line carrying the call). Text exactly as in the tsv. Run from ~/patrologia."""
import csv, json, re, unicodedata as ud
T = 'translate/maximus-computus'; K = 'raw/kraken/maximus-computus/checked'
SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹'
out = []
def lines(p): return open(f'{K}/p-{p:04d}.txt').read().split('\n')
def clean(w): return re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹]+', '', w).replace('-|', '').replace('|', '').strip('«»(),.·;:')
def anchor_from(a):
    m = re.match(r'(.*?)\s*[(«]', a)
    quoted = re.search(r'[(«](?:italic heading )?«?(.*?)»?\)?$', a)
    ctx = quoted.group(1) if quoted else ''
    toks = ctx.replace(' | ', ' ').split()
    for k, t in enumerate(toks):                         # the word that carries the superscript call, or the word before a bare superscript
        if any(c in SUP for c in t):
            w = clean(t) or (clean(toks[k - 1]) if k else '')
            return w
    return clean(m.group(1) if m else a.split()[0])
OVERRIDE = {('629', '78'): 'ζʹ', ('630', '79'): 'ἑκδηματικὸς', ('631', '80'): 'τέταρτον', ('631', '81'): 'ἐπίκλησιν', ('631', '82'): 'ἐπακτὴν', ('621', '62'): 'κέκτηται', ('642', '91'): 'ιαʹ', ('642', '92'): 'ξζʹ', ('644', '95'): 'ηʹ', ('646', '97'): '͵γωκζʹ', ('646', '98'): '͵γωπϛʹ'}
def rd(f): return list(csv.DictReader(open(f'{T}/{f}'), delimiter='\t'))
rows = []
for r in rd('FOOTNOTES-A.tsv'): rows.append((r['page'], r['no'], r['call_tag'], r['anchor'], r['text'], r['note']))
for r in rd('FOOTNOTES-B.tsv'):
    m = re.match(r'(p\d{4}\.\d+)', r['anchor']); rows.append((r['page'], r['number'], m.group(1) if m else '', r['anchor'], r['text'], r['note']))
for r in rd('FOOTNOTES-C.tsv'): rows.append((r['page'], r['number'], r['tag'], r['anchor'], r['text'], r['scans']))
n = 0
for page, no, tag, anchor, text, note in rows:
    if no in ('—', '') or text.startswith('(no foot note)'): continue
    no_ = '95' if (page, no) == ('644', '94 or 95') else no          # p0644: the call is «9?5» (blotted), read 95 (leaning; 94 is then absent)
    key = (page, no_)
    if key == ('644', '95'): key = ('644', '95')
    p = int(page)
    if tag and tag.startswith('p'):
        ln = int(tag.split('.')[1]); L = lines(p)[ln - 1]
    else: ln = None; L = None
    aw = OVERRIDE.get(key) or (anchor_from(anchor) if tag else None)
    if (page, no_) == ('635', '85'): aw = None
    rec = dict(page=f'p-{p:04d}', series='numbered', marker=no_, markerState='read', text=text.strip(), where='foot', column='greek')
    if aw: rec.update(anchorWord=aw, anchorLine=L)
    if (page, no_) == ('635', '85'):
        rec['text'] = 'f. ιδʹ (or ιθʹ: the last letter is uncertain on our scan)'; rec['note'] = 'no call is printed anywhere on the page: cruces page only'
    out.append(rec); n += 1
with open(f'{T}/notes/result-1.jsonl', 'w') as o:
    for r in out: o.write(json.dumps(r, ensure_ascii=False) + '\n')
print(n, 'notes ->', f'{T}/notes/result-1.jsonl')
for r in out: print(r['page'], r['marker'], r.get('anchorWord'), '|', r['text'][:40])
