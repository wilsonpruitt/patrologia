#!/usr/bin/env python3
"""Scaffolds for a LATIN-ONLY stretch of a PG volume (Migne prints no Greek column), kt method.

The source is the archive.org copyA OCR (djvu xml) of Migne's Latin, cut to Kraken's MainText_ColLatin boxes
(regions.json), column by column: left column top to bottom, then the right. Running heads and
Marginalia_Footnote regions are left out (the notes are read in the apparatus step). Every line is tagged
pNNNN.L.LL / pNNNN.R.LL (page, column, line) and its djvu box is written to <chunk>.lines.tsv so the image
check can crop the plate line. Built 2026-11-05 for Sophronius Or. I, III, VI (PG 87.3).

    python3 scripts/kt-scaffold-latin.py <work> <chunk-id> <page>[:ymin[:ymax]] …
      e.g. sophronius-orationes so-019 215 216 217 218 219 220:0:4440
      a page spec may bound the y range (plate pixels) to cut a piece that starts or ends mid-page.
Brief: python3 scripts/kt-scaffold.py <work> brief <ids…> (same as the Greek; it only concatenates files).
"""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
WORKS = {'sophronius-orationes': ('data/pg-column-maps/pg087c.json', 'raw/scans/pg087c/copyA_087c_djvu.xml'),
         'maximus-opuscula': ('data/pg-column-maps/pg091.json', 'raw/pg091/091_djvu.xml'),
         'maximus-acta': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml')}   # Acta Latin-only pieces, 2026-12-07   # Opusc. 12, Latin only (pdf 87–88), 2026-11-06
work, cid, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
cmap_path, xml_path = WORKS[work]
cmap = {p['pdfPage']: p for p in json.load(open(os.path.join(ROOT, cmap_path)))['pages']}
regions = json.load(open(os.path.join(ROOT, 'raw/kraken', work, 'regions.json')))
xml = open(os.path.join(ROOT, xml_path)).read().split('<OBJECT ')
OUT = os.path.join(ROOT, 'translate', work)

def words(pdf):
    out = []
    for c, w in re.findall(r'<WORD coords="([^"]+)"[^>]*>([^<]*)</WORD>', xml[pdf]):
        x1, y2, x2, y1 = map(int, c.split(',')[:4])
        out.append(((x1 + x2) / 2, (y1 + y2) / 2, x1, y1, x2, y2, w))
    return out

PAD = 70   # Kraken's column boxes start a few px BELOW the first line's centre: unpadded, the first line of a column
           # lost words (so-021 p0274, 2026-11-05). Running heads sit ~150 px above the box and stay out.
parts, rows, nwords = [], [], 0
for spec in specs:
    # Several y-segments on one page (added 2026-12-07 for the Maximus Acta; specs without a comma and without :f behave exactly
    # as before): pdf:lo:hi[:f],lo:hi[:f],...  Each comma group is read as its own L-then-R block, in the order given (so a heading
    # band that sits between two two-column runs keeps its place); line numbers run on per page and side, so tags stay unique.
    # A group ending :c is column-aware but ignores Kraken's boxes (use it where a box starts below the column's first lines).
    # A group ending :f is a FULL-WIDTH band (a heading or note Kraken did not class as column text): everything in lo..hi is read
    # as one L block, Kraken's boxes ignored. Other groups only use boxes that overlap their own y range.
    segs = None; legacy = False
    if ',' in spec or spec.endswith((':f', ':c')):
        gs = spec.split(',')
        pdf = int(gs[0].split(':')[0]); gs[0] = gs[0].split(':', 1)[1]
        segs = []
        for g in gs:
            t = g.split(':'); segs.append((int(t[0]), int(t[1]), t[2] if len(t) > 2 else ''))
        f = [str(pdf)]; ymin = min(x[0] for x in segs); ymax = max(x[1] for x in segs)
    else:
        f = spec.split(':'); pdf = int(f[0])
        ymin = int(f[1]) if len(f) > 1 else 0; ymax = int(f[2]) if len(f) > 2 else 10 ** 6
        segs = [(ymin, ymax, '')]; legacy = True
    boxes = sorted([r['box'] for r in regions[f'p-{pdf:04d}'] if r['class'] == 'MainText_ColLatin'], key=lambda b: b[0])
    W = words(pdf); m = cmap[pdf]; mid = (boxes[0][0] + boxes[-1][2]) / 2 if boxes else 2000
    cbx = [b for b in boxes if b[2] - b[0] < 2500]
    if cbx and not legacy: mid = (min(b[0] for b in cbx) + max(b[2] for b in cbx)) / 2   # column gutter for the new specs (legacy specs keep the old mid)
    block = []; cnt = {'L': 0, 'R': 0}
    cb = [b for b in boxes if b[2] - b[0] < 2500]
    for lo, hi, mode in segs:
        flat = mode == 'f'
        for side, col in (('L', m['colLeft']), ('R', m['colRight'])):
            if mode == 'c':          # column-aware, Kraken's boxes ignored (they start below the first lines of some columns)
                x0, x1, xm = min(b[0] for b in cb), max(b[2] for b in cb), mid
                bs = [[x0 - 40, lo, xm, hi]] if side == 'L' else [[xm, lo, x1 + 40, hi]]
                ws = [w for w in W if bs[0][0] <= w[0] <= bs[0][2] and lo <= w[1] <= hi]
            elif flat:
                if side == 'R': continue
                bs = [[600, lo, 4400, hi]]
                ws = [w for w in W if 560 <= w[0] <= 4440 and lo <= w[1] <= hi]
            else:
                bx = boxes if legacy else [b for b in boxes if b[3] > lo and b[1] < hi]      # new specs: only boxes that overlap this band
                bs = [b for b in bx if ((b[0] + b[2]) / 2 < mid) == (side == 'L') and b[2] - b[0] < 2500]
                full = [b for b in bx if b[2] - b[0] >= 2500]           # a full-width Latin band (p-0272): read once, as L
                if side == 'L': bs += full
                ws = [w for w in W if any(b[0] - 40 <= w[0] <= b[2] + 40 and b[1] - PAD <= w[1] <= b[3] + PAD for b in bs) and lo <= w[1] <= hi]
            if flat and len(ws) > 8:                                  # a band can be skewed: pick the slope that gives the tightest line clusters
                best = None
                for k in range(-30, 31):
                    sl = k * 0.002
                    ys_ = sorted(w[1] - sl * (w[0] - 2400) for w in ws); cl = [[ys_[0]]]
                    for y_ in ys_[1:]:
                        if y_ - cl[-1][-1] > 30: cl.append([y_])
                        else: cl[-1].append(y_)
                    cost = sum(sum((y_ - sum(c) / len(c)) ** 2 for y_ in c) for c in cl)
                    if best is None or cost < best[0]: best = (cost, sl)
                SL = best[1]
            else: SL = 0
            ws.sort(key=lambda w: w[1] - SL * (w[0] - 2400)); lines = []
            for w in ws:                                              # group into lines by y
                if lines and abs((w[1] - SL * (w[0] - 2400)) - (lines[-1][-1][1] - SL * (lines[-1][-1][0] - 2400))) < (16 if flat else 35): lines[-1].append(w)
                else: lines.append([w])
            if not lines: continue
            block.append(f'### column {col} ({side})' + (' · full-width band' if flat else '') + '\n\n```')
            for ln in lines:
                cnt[side] += 1
                ln.sort(key=lambda w: w[0]); t = ' '.join(w[6] for w in ln); tag = f'p{pdf:04d}.{side}.{cnt[side]:02d}'
                block.append(f'{tag} | {t}'); nwords += len(ln)
                rows.append((tag, min(w[2] for w in ln), min(min(w[3], w[5]) for w in ln), max(w[4] for w in ln), max(max(w[3], w[5]) for w in ln), t))
            block.append('```\n')
    rng = '' if legacy and len(f) == 1 else (f' · y {ymin}–{ymax} only' if legacy else ' · y ' + ', '.join(f'{lo}–{hi}' + ({'f': ' (band)', 'c': ' (cols)'}.get(fl, '')) for lo, hi, fl in segs))
    parts.append(f'## p-{pdf:04d} · Latin cols {m["colLeft"]}/{m["colRight"]}' + rng + '\n\n' + '\n'.join(block))
head = f'chunk: {cid}\nwork: {work}\nsource: copyA djvu OCR (Latin only; no Greek printed)\npages: {" ".join(specs)}\nlatin_words: {nwords}\n\n'
open(f'{OUT}/{cid}.md', 'w').write(head + '\n'.join(parts))
with open(f'{OUT}/{cid}.lines.tsv', 'w') as fh:
    fh.write('tag\tx1\ty1\tx2\ty2\ttext\n')
    for r in rows: fh.write('\t'.join(map(str, r)) + '\n')
print(f'{OUT}/{cid}.md', nwords, 'Latin words')
