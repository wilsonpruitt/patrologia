#!/usr/bin/env python3
"""(Copied from dionysius-eh/notes/place.py for Dionysius, De divinis nominibus, 2026-12-09: paths changed only. Before that: copied from dionysius-mt/notes/place.py for Dionysius, De caelesti hierarchia, 2026-12-08: paths changed; records carry a `cycle` (1-3: the foot numbering restarts) which joins the dedupe key; `excluded` records (calls in Cordier's Latin or Pachymeres) and the title call are listed, not placed. Before that: Copied from maximus-mystagogia for Dionysius, De mystica theologia, 2026-12-08: paths changed, the `preceding` filter and the English mirror dropped (no Latin-column locators recovered; the 35 notes are all VARIAE LECTIONES keyed in the Greek). Copied from maximus-disputatio for the Mystagogia, 2026-11-15; from maximus-opuscula/notes/place.py for the Disputatio, 2026-11-14; from the Epistulae before that.) Place Migne's recovered notes (result-*.jsonl + verify overlay) -> APPARATUS.json, same shape as Dorotheus's.
- numbered notes keyed in the GREEK column -> greek["cid|cid"] = [[page, anchorWord, text], ...]; kt-to-site puts
  [n: text] after that word. Sidecar greekLines[f"{page}|{word}|{text}"] = anchorLine for picking the right
  occurrence of a repeated word (kt-to-site Dorotheus used a hard-coded nth).
- everything else (lettered scholia, NOTÆ endnotes, notes keyed in the Latin, anything with no anchor) -> unplaced[],
  listed on the cruces page with latinWord/greekWord and the translator's `en`.
Maximus (PG 91, Combefis): 8 result files, no overlay. Greek-keyed NUMBERED variants (Fr./Ven./Reg.) -> [n:] in the Greek; lettered Scripture locators (Latin column), Combefis's NOTÆ (keyed (a)…(z) in either column) and anything unanchored -> cruces.
Checks printed: anchor word found on the page in checked/; duplicates dropped; chunk of every note.
Disputatio: 3 result files; a line with "replaces": "<page>|<old text first 20 chars>" (a resume's correction) supersedes
the earlier line; p-0195 notes with work "de-anima" are dropped (another work).
Run from ~/patrologia:  python3 translate/dionysius-dn/notes/place.py"""
import csv, json, os, re, unicodedata as ud
from collections import Counter
T = 'translate/dionysius-dn'; K = 'raw/kraken/dionysius-dn/checked'
OVER = set()   # no overlay re-read for Maximus
rows = []
for k in ('1', '1b', '1c', '2', '3'):
    if not os.path.exists(f'{T}/notes/result-{k}.jsonl'): continue
    for l in open(f'{T}/notes/result-{k}.jsonl'):
        if l.strip(): rows.append(json.loads(l))
REPL = {r['replaces'] for r in rows if r.get('replaces')}
rows = [r for r in rows if r.get('replaces') or f"{r.get('page')}|{(r.get('text') or '')[:20]}" not in REPL]
rows = [r for r in rows if not (r['page'] in OVER)]

# Anchor fixes from the blind polarity read (2026-11-05): the note reader left the anchor null; the reader R1 read it at the plate.
ANCHOR_FIX = {}   # Disputatio: none yet
for r in rows:
    fx = ANCHOR_FIX.get((r.get('page'), str(r.get('marker')), r.get('text')))
    if fx and r.get('column') == 'greek': r['anchorWord'], r['anchorLine'] = fx
notes, seen, dups = [], set(), 0
excluded = [r for r in rows if r.get('excluded')]
rows = [r for r in rows if not r.get('excluded')]
for r in rows:
    if r.get('none') or any(k in r for k in ('orphanCall', 'scholionCall', 'fullWidthBody', 'crosscheck', 'callCrossCheck')) or not r.get('text'): continue   # Opuscula: calls/flags, not notes; Mystagogia: page-level cross-check records (a 'note' and no 'text') are not notes either
    key = (r['page'], r.get('cycle'), r.get('marker'), r.get('text'), r.get('anchorWord'))
    if key in seen: dups += 1; continue
    seen.add(key); notes.append(r)
# DN 2 leaf swap (2026-12-09, apparatus verifier): reading order is pdf 320, 322, 321, 324, 323, 325 (pg003.json readKey).
# Chunk ranges in CHUNKS.tsv are in reading order (dn-003 = 318,319,320,322,321; dn-004 = 324,323,325,326), so pages are
# compared through their reading-order position, not their pdf number.
_ORD = {320: 320, 322: 321, 321: 322, 324: 323, 323: 324}
def RO(p): return _ORD.get(p, p)
chunks = []
for r in csv.DictReader(open(f'{T}/CHUNKS.tsv'), delimiter='\t'):
    f_, l_ = r['first'].split(':'), r['last'].split(':')   # Latin-only chunks carry a bare page: whole pages
    chunks.append((r['chunk'], RO(int(f_[0][2:])), int(f_[1]) if len(f_) > 1 else 0, RO(int(l_[0][2:])), int(l_[1]) if len(l_) > 1 else 999))
def cids_for(page): page = RO(page); return [c for c, fp, fl, lp, ll in chunks if fp <= page <= lp]
def cid_at(page, line): page = RO(page); return next((c for c, fp, fl, lp, ll in chunks if (page, line) >= (fp, fl) and (page, line) <= (lp, ll)), None)
def toks(x): return [base(w) for w in x.split() if base(w)]
def find_line(page, anchor_line, word):
    """the checked line of `page` that best matches the note's anchorLine (token overlap), requiring the anchor word on it"""
    if not anchor_line: return None
    A = set(toks(re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹*]+', ' ', anchor_line))); best = (0, None)
    L = open(f'{K}/p-{page:04d}.txt').read().split('\n')
    for i, l in enumerate(L, 1):
        ov = len(A & set(toks(l)))
        if ov > best[0] and (base(word) in base(l)): best = (ov, i)
    return best[1] if best[0] >= min(2, len(A)) and best[0] >= 1 else None   # a one-word anchorLine (e.g. p0486 «ὑπεστραμμένων.») matches on 1 token
def base(x): return ''.join(c for c in ud.normalize('NFD', x.lower()) if ud.category(c) in ('Ll', 'Lu', 'Lo'))
pagetext = {}
def onpage(page, word):
    t = pagetext.setdefault(page, base(open(f'{K}/p-{page:04d}.txt').read()))
    return base(word) in t
app = {'greek': {}, 'greekLines': {}, 'unplaced': []}; miss_anchor = []; nolines = []
notes.sort(key=lambda n: (n['page'], n.get('where') != 'foot'))
for n in notes:
    page = int(n['page'][2:]); cids = cids_for(page)
    w, txt = n.get('anchorWord'), (n.get('text') or '')
    if n.get('series') == 'numbered' and n.get('column') == 'greek' and w and txt.strip():
        if not onpage(page, w): miss_anchor.append((n['page'], n.get('marker'), w))
        ln = find_line(page, n.get('anchorLine'), w)
        cid = cid_at(page, ln) if ln else None
        key_ = cid or '|'.join(cids)                       # located -> ONE chunk; else both candidates (kt-to-site places once)
        app['greek'].setdefault(key_, []).append([page, w, txt.strip()])
        app['greekLines'][f'{page}|{w}|{txt.strip()}'] = {'line': ln, 'anchorLine': n.get('anchorLine')}
        if not ln: nolines.append((n['page'], n.get('marker'), w))
        continue
    u = {k: v for k, v in n.items()}
    if n.get('column') == 'latin' and w: u['latinWord'] = w
    elif w: u['greekWord'] = w
    u['chunks'] = cids
    app['unplaced'].append(u)
app['english'] = {}
app['excluded'] = excluded
json.dump(app, open(f'{T}/notes/APPARATUS.json', 'w'), ensure_ascii=False, indent=1)
print('excluded', [(e['page'], e['marker'], e['reason'][:40]) for e in excluded])
print('notes', len(notes), '(dropped exact duplicates:', dups, ')')
print('greek placed-candidates', sum(len(v) for v in app['greek'].values()), '| unplaced', len(app['unplaced']),
      Counter(u.get('series') for u in app['unplaced']))
print('numbered Greek notes whose anchor word is NOT in checked/ for that page:', len(miss_anchor))
for m in miss_anchor: print('  ', m)
print('Greek notes whose line could not be located (placed by word, in the first chunk that has it):', len(nolines)); [print('  ', m) for m in nolines[:12]]
print('notes on pages in no chunk:', [n['page'] for n in notes if not cids_for(int(n['page'][2:]))])
