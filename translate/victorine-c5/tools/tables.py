#!/usr/bin/env python3
"""tables.py (S119): do the tables of 11082 still say what the chapter heads say?

  python3 translate/victorine-c5/tools/tables.py          report (exit 1 if anything is to be looked at)
  python3 translate/victorine-c5/tools/tables.py --list   also print the known differences (print of the list against print of the head)

It reads the English on disk: heads in src/english/11082/0003-0172 (the italic heads without a
numeral in 0129, 0162, 0169 too), tables in 0000, 0001, 0002, 0075, 0076. It writes nothing there.
Only WORDS are compared: punctuation, capitals, italics, guillemets, column anchors and [..] markers are not
(the table keeps the punctuation of its own print).
Known differences stand in tables-exceptions.json: key, the head as it stood when the item was
translated, the table's own English. If such a head changes, the item is reported to be looked at again;
mend the table by hand, then run --accept KEY to store the new pair.
Keys: book.part.numeral, "#2" for the second item with the same numeral: 2.16.V#3. Prologue: P.III.
"""
import json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ENG = os.path.join(ROOT, 'src', 'english', '11082')
EXCF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tables-exceptions.json')
NUM = 'ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE THIRTEEN FOURTEEN FIFTEEN SIXTEEN SEVENTEEN EIGHTEEN'.split()
# heads without a numeral that the tables count under a repeated one: (file, place among the lines wholly in italics)
SUB = {'2.11.XIV#2': (129, 0), '2.11.XIV#3': (129, 1), '2.16.V#2': (162, 0), '2.16.V#3': (162, 1),
       '2.16.V#4': (162, 2), '2.16.V#5': (162, 3), '2.18.XV#2': (169, 0)}
# A head that is a bare numeral (1.2.I) is compared with the caption of its part.

def read(n):
    with open(os.path.join(ENG, '%04d.md' % n), encoding='utf-8') as f:
        return f.read().split('\n')

def clean(s):
    s = re.sub(r'\[\d{4}[A-D]?\]\s?', '', s)
    while re.search(r'\[[^\[\]]*\]', s):
        s = re.sub(r'\s?\[[^\[\]]*\]', '', s)
    return re.sub(r'\s+', ' ', re.sub(r'[*«»]', '', s)).strip()

def words(s):
    return re.findall(r"[^\W_]+(?:'[^\W_]+)?", clean(s).lower().replace('’', "'"))

def heads():
    d, book, part, cap = {}, 'P', None, ''
    for n in list(range(3, 74)) + list(range(77, 173)):
        for l in read(n):
            if not l.startswith('## ') or l.rstrip().endswith('(cont.)'):
                continue
            h = l[3:].strip()
            if h.startswith('BOOK ONE'): book = '1'; continue
            if h.startswith('BOOK TWO'): book = '2'; continue
            m = re.match(r'PART ([A-Z]+)\.\s*(.*)', h)
            if m: part, cap = NUM.index(m[1]) + 1, m[2]; continue
            m = re.match(r'\[?CHAP\. ([IVXL]+)[.,\]]*\s*(.*)', h)
            if m:
                k = 'P.' + m[1] if book == 'P' else '%s.%d.%s' % (book, part, m[1])
                d[k] = (n, clean(m[2]) or cap)
    for k, (n, i) in SUB.items():
        it = [l for l in read(n) if re.match(r'\*[^*]+\*\s*(\[\d{4}[A-D]\])?$', l.strip())]
        d[k] = (n, clean(it[i]) if i < len(it) else '(NOT FOUND)')
    return d

def tables():
    out = {}
    for n, book in ((0, 'P'), (1, '1'), (2, '1'), (75, '2'), (76, '2')):
        part = part if n in (2, 76) else None
        for l in read(n):
            m = re.match(r'\*CHAPTERS OF PART ([A-Z]+)', l)
            if m: part = NUM.index(m[1]) + 1
            m = re.match(r'- CHAP\. ([IVXL]+)\. (.*)', l)
            if m:
                k = 'P.' + m[1] if book == 'P' else '%s.%d.%s' % (book, part, m[1])
                b, i = k, 2
                while k in out: k = '%s#%d' % (b, i); i += 1
                out[k] = (n, clean(m[2]))
    return out

def main():
    H, T = heads(), tables()
    X = json.load(open(EXCF, encoding='utf-8')) if os.path.exists(EXCF) else {}
    if '--accept' in sys.argv:
        for k in sys.argv[sys.argv.index('--accept') + 1:]:
            X[k] = {'head': H[k][1], 'table': T[k][1]}
        json.dump(X, open(EXCF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    bad = known = 0
    for k, (n, t) in T.items():
        if k not in H:
            bad += 1; print('NO HEAD       %s (%04d) %s' % (k, n, t)); continue
        hn, h = H[k]
        if k in X:
            if words(h) != words(X[k]['head']) or words(t) != words(X[k]['table']):
                bad += 1
                print('LOOK AGAIN    %s\n   head  %04d now  %s\n              then %s\n   table %04d now  %s\n              then %s'
                      % (k, hn, h, X[k]['head'], n, t, X[k]['table']))
            else:
                known += 1
                if '--list' in sys.argv: print('known         %s\n   head  %04d %s\n   table %04d %s' % (k, hn, h, n, t))
        elif words(h) != words(t):
            bad += 1; print('DO NOT AGREE  %s\n   head  %04d %s\n   table %04d %s' % (k, hn, h, n, t))
    for k in H:
        if k not in T: bad += 1; print('NOT IN TABLE  %s (%04d) %s' % (k, H[k][0], H[k][1]))
    print('%d table items, %d heads: %d agree word for word, %d known differences of the print, %d to look at'
          % (len(T), len(H), len(T) - known - bad, known, bad))
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main())
