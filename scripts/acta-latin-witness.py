#!/usr/bin/env python3
"""Align a Latin-only Acta scaffold (ac-012..) against PL 129 TEI 9284 (Anastasius, Collectanea) word by word.

    python3 scripts/acta-latin-witness.py ac-012 [--write]

Reads translate/maximus-acta/<cid>.md (+ .lines.tsv). The witness is a DIFFERENT printing (PL 129), never Migne's PG plate.
Writes verify/LATIN-WITNESS-<cid>.tsv (tag, scaffold, 9284, kind) and, with --write, fills dropped lines/words into the
scaffold as inline [w9284: ...] (the .md only; the .lines.tsv stays 1:1 with the tags). Prints match %.
Kinds: dropped-line, dropped-word (both filled), OCR, furniture, real-variant? (a real difference or a printing difference), boundary? (witness
material beside the chunk edge, not filled), witness-extra? (witness run >=4 words not at a gap in the scaffold: another text, not filled).
"""
import json, re, sys, difflib, unicodedata, os
R = '/Users/wilsonpruitt/patrologia'
T = f'{R}/translate/maximus-acta'
cid = sys.argv[1]; WRITE = '--write' in sys.argv
import html
_x = open(f'{R}/sources/pl/tei/9284.xml').read(); _x = _x[_x.index('<body'):]
segs, _cur = [], None
for _t in re.split(r'(<pb n="[^"]*"/>)', _x):
    _m = re.match(r'<pb n="([^"]*)"/>', _t)
    if _m: _cur = _m.group(1)
    else: segs.append((_cur, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', _t))).strip()))
if not segs: sys.exit('no witness')

def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    w = w.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace('v', 'u').replace('z', 'ae')
    return re.sub(r'[^a-z]', '', w)

# ---- witness tokens with their pb ----
W, WPB = [], []
for pb, t in segs:
    for w in t.split():
        n = norm(w)
        if n: W.append((n, w)); WPB.append(pb)
Wn = [x[0] for x in W]

# ---- scaffold tokens ----
lines = [l.rstrip('\n').split('\t') for l in open(f'{T}/{cid}.lines.tsv')][1:]
geo = {r[0]: r for r in lines}
S = []          # (norm, raw, tag)
order = []
md = open(f'{T}/{cid}.md').read()
for m in re.finditer(r'^(p\d{4}\.[LR]\.\d+) \| (.*)$', md, re.M): order.append((m.group(1), m.group(2)))
carry = None
for i, (tag, text) in enumerate(order):
    toks = text.split()
    if carry and toks:
        toks[0] = carry[0] + toks[0]; S.append((norm(toks[0]), toks[0], carry[1])); toks = toks[1:]; carry = None
    elif carry: carry = carry
    if toks and toks[-1].endswith('-') and len(toks[-1]) > 2 and i + 1 < len(order):
        carry = (toks[-1][:-1], tag); toks = toks[:-1]
    for w in toks:
        n = norm(w)
        S.append((n, w, tag))
S = [s for s in S if s[0] or True]
Sn = [s[0] for s in S]

def align_run(S):
    Sn = [x[0] for x in S]
    # ---- locate the witness window by 4-gram anchors ----
    G = {}
    for i in range(len(Wn) - 3): G.setdefault(tuple(Wn[i:i+4]), []).append(i)
    hits = []
    for j in range(len(Sn) - 3):
        k = tuple(Sn[j:j+4])
        if '' in k: continue
        if k in G and len(G[k]) == 1: hits.append((j, G[k][0]))
    if not hits: sys.exit('no anchors')
    # keep a monotone chain: use the median-offset cluster
    offs = [h[1] - h[0] for h in hits]
    med = max(offs, key=lambda o: sum(1 for x in offs if abs(x - o) <= 40))
    good = [h for h in hits if abs((h[1] - h[0]) - med) <= 40]
    first, last = min(good), max(good)
    a = max(0, first[1] - first[0] - 25); b = min(len(Wn), last[1] + 4 + (len(Sn) - last[0]) + 25)
    sm = difflib.SequenceMatcher(None, Sn, Wn[a:b], autojunk=False)
    ops = sm.get_opcodes()
    matched = sum(i2 - i1 for tag, i1, i2, j1, j2 in ops if tag == 'equal')

    # ---- geometry: where did the scaffold lose a line? ----
    def ycent(r): return (int(r[2]) + int(r[4])) / 2
    gaps = set()          # tags AFTER which (or at whose top) a line is missing
    bycol = {}
    for r in lines: bycol.setdefault(r[0][:7], []).append(r)
    for col, rs in bycol.items():
        ys = [ycent(r) for r in rs]
        d = [ys[i+1] - ys[i] for i in range(len(ys) - 1)]
        pitch = sorted(d)[len(d) // 2] if d else 90
        for i, g in enumerate(d):
            if g > 1.55 * pitch: gaps.add(rs[i][0])          # a line missing after rs[i]
        gaps.add(('top', col))
    rows, fills = [], {}
    def lev_close(x, y): return difflib.SequenceMatcher(None, x, y).ratio() >= 0.5
    n_ops = len(ops)
    eq = [k for k, o in enumerate(ops) if o[0] == 'equal']
    first_eq, last_eq = (eq[0], eq[-1]) if eq else (0, -1)
    def eqlen(k): return (ops[k][2] - ops[k][1]) if 0 <= k < len(ops) and ops[k][0] == 'equal' else 0
    for oi, (op, i1, i2, j1, j2) in enumerate(ops):
        wj1, wj2 = a + j1, a + j2
        if op == 'equal': continue
        if oi < first_eq or oi > last_eq:           # beside the chunk edge: the window overshoots the scaffold here
            rows.append((S[min(i1, len(S) - 1)][2], ' '.join(S[k][1] for k in range(i1, i2)), ' '.join(W[k][1] for k in range(wj1, wj2)), 'boundary?')); continue
        sc = ' '.join(S[k][1] for k in range(i1, i2)); wt = ' '.join(W[k][1] for k in range(wj1, wj2))
        tag = S[i1][2] if i1 < len(S) else S[-1][2]
        if op == 'replace':
            pairs = [(Sn[k], Wn[wj1 + (k - i1)]) for k in range(i1, i2) if (k - i1) < (j2 - j1)]
            close = all(lev_close(x, y) for x, y in pairs) and abs((i2 - i1) - (j2 - j1)) <= 1
            kind = 'OCR' if close else 'real-variant?'
            if not close and (i2 - i1) <= 2 and all(len(S[k][1]) <= 2 or not S[k][0] for k in range(i1, i2)): kind = 'furniture'
            rows.append((S[i1][2], sc, wt, kind))
        elif op == 'delete':
            furn = all((len(S[k][0]) <= 2 or re.fullmatch(r'\(?[a-z]\)?|\d+|[ivxl]+', S[k][1].strip('[]().,;:*')) or not S[k][0]) for k in range(i1, i2))
            rows.append((S[i1][2], sc, '', 'furniture' if furn else ('OCR' if i2 - i1 <= 2 else 'real-variant?')))
        elif op == 'insert':
            n = j2 - j1
            before = S[i1 - 1][2] if i1 > 0 else None; after = S[i1][2] if i1 < len(S) else None
            edge = i1 == 0 or i1 >= len(S)
            ctx = eqlen(oi - 1) >= 3 and eqlen(oi + 1) >= 3        # a fill needs three matched words on each side
            # does the insert sit where the scaffold is missing a line?
            at_gap = False
            if before and before in gaps: at_gap = True
            if after and after not in (before,) and (before is None or before[:7] != after[:7]): at_gap = True   # column break
            if edge: kind = 'boundary?'
            elif n >= 4 and at_gap and ctx: kind = 'dropped-line'
            elif n <= 3 and ctx: kind = 'dropped-word'
            elif n <= 3: kind = 'real-variant?'
            else: kind = 'witness-extra?'
            tg = after if (kind == 'dropped-line' and before is None) else (before or after)
            if kind == 'dropped-line' and after and before and before[:7] != after[:7]: tg = before   # end of column
            rows.append((tg, '', wt, kind))
            if kind in ('dropped-line', 'dropped-word'): fills.setdefault(tg, []).append((S[i1 - 1][1] if i1 > 0 else '', bool(kind == 'dropped-line' and i1 < len(S) and S[i1][2] == tg and (i1 == 0 or S[i1 - 1][2][:7] != tg[:7])), wt, kind))

    return Sn, a, b, matched, rows, fills

# split the scaffold into runs wherever the page number jumps by more than one (Hippolytus fragments sit between)
runs, cur = [], []
for x in S:
    if cur and int(x[2][1:5]) - int(cur[-1][2][1:5]) > 1: runs.append(cur); cur = []
    cur.append(x)
runs.append(cur)
Sn = [x[0] for x in S]; tot = len(Sn); matched = 0; rows = []; fills = {}; info = []
for run in runs:
    _Sn, a, b, mt, rw, fl = align_run(run)
    matched += mt; rows += rw
    for k, v in fl.items(): fills.setdefault(k, []).extend(v)
    info.append((a, b))
print(f'{cid}: scaffold {tot} tokens, witness window {sum(b-a for a,b in info)}, matched {matched} = {100*matched/tot:.1f}% of scaffold, '
      f'{100*matched/sum(b-a for a,b in info):.1f}% of window; pb {', '.join(WPB[a]+'..'+WPB[min(b, len(WPB)-1)] for a,b in info)}; rows {len(rows)} '
      + ' '.join(f'{k}={sum(1 for r in rows if r[3]==k)}' for k in ('OCR','furniture','real-variant?','dropped-line','dropped-word','boundary?','witness-extra?')))
with open(f'{T}/verify/LATIN-WITNESS-{cid}.tsv', 'w') as fh:
    fh.write('tag\tscaffold\t9284\tkind\n')
    for r in rows: fh.write('\t'.join(r) + '\n')
if WRITE and fills:
    # insert fills into the .md as inline [w9284: ...]; dropped words after the line's matching token, lines at the end of the preceding line
    # (or the start of a column's first line)
    new = md
    for tag, fl in fills.items():
        for prevraw, coltop, wt, kind in fl:
            m = re.search(r'^(' + re.escape(tag) + r' \| )(.*)$', new, re.M)
            if not m: continue
            ins = f'[w9284: {wt}]'
            if coltop:
                body = ins + ' ' + m.group(2)                  # column top
            else:
                txt = m.group(2); pos = txt.rfind(prevraw) if prevraw and kind == 'dropped-word' else -1
                body = (txt[:pos + len(prevraw)] + ' ' + ins + txt[pos + len(prevraw):]) if pos >= 0 else txt + ' ' + ins
            new = new[:m.start()] + m.group(1) + body + new[m.end():]
    open(f'{T}/{cid}.md', 'w').write(new)
    print('filled', sum(len(v) for v in fills.values()))
