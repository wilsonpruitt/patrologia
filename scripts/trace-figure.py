#!/usr/bin/env python3
"""Trace plate figures to SVG (PL figure machinery, Stage 0 of data/briefs/BOETHIUS-A8-BRIEF.md).

Usage: python3 scripts/trace-figure.py <textIdno> <id> [<id> ...]
       python3 scripts/trace-figure.py <textIdno> --all
       options: --signs           the inline musical signs of <idno>.signs.tsv (7748), bbox at 1200 dpi
                --scan <pdf>       override the scan (default: raw/scans/plNNN/plNNN.pdf from the work's volume)
                --threshold N      ink threshold, 0-255 (default 150, the value the 2026-12-02 figure test used)

Reads data/plate-figures/<idno>.tsv (columns: id page col bbox kind anchor_words caption_la note), renders each
row's bbox from the scan at 400 dpi (`bbox` = x0,y0,x1,y1 in PIXELS of the page rendered at 400 dpi, so a crop can
always be regenerated), cleans it to 1-bit, trims to the ink + a 20 px margin, and runs potrace:

    data/plate-figures/<idno>/<id>.svg

It is deterministic and never redraws: the SVG is the plate's own lines. For `kind = table` the trace is the witness
that stays beside the transcribed fNN.html. Needs poppler (pdftoppm), potrace and PIL; numpy is NOT used.
"""
import json, os, subprocess, sys, tempfile

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DPI = 400
MARGIN = 20
SIGNS = {'on': False}   # --signs: read <idno>.signs.tsv (one printed sign per row); bbox in pixels at 1200 dpi, thin margin, fine detail kept
DISPLAY_SCALE = 1.5   # SVG drawn at 1.5x the size Migne printed it


def die(msg):
    print(f'trace-figure: {msg}', file=sys.stderr)
    sys.exit(1)


def parse_args(argv):
    idno, ids, scan, thr, want_all = None, [], None, 150, False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--scan': scan = argv[i + 1]; i += 2; continue
        if a == '--threshold': thr = int(argv[i + 1]); i += 2; continue
        if a == '--all': want_all = True; i += 1; continue
        if a == '--signs': SIGNS['on'] = True; i += 1; continue
        if idno is None: idno = a
        else: ids.append(a)
        i += 1
    if not idno or not (ids or want_all):
        die('usage: trace-figure.py <textIdno> (<id> ... | --all) [--scan pdf] [--threshold N]')
    return idno, ids, scan, thr, want_all


def read_rows(tsv):
    rows = []
    with open(tsv, encoding='utf-8') as fh:
        lines = [l.rstrip('\n') for l in fh if l.strip() and not l.startswith('#')]
    header = lines[0].split('\t')
    want = ['id', 'page', 'col', 'bbox', 'kind', 'anchor_words', 'caption_la', 'note']
    if header[:len(want)] != want:
        die(f'{tsv}: header must be {" / ".join(want)}')
    for n, line in enumerate(lines[1:], start=2):
        cells = line.split('\t') + [''] * len(want)
        row = dict(zip(want, cells))
        row['line'] = n
        rows.append(row)
    return rows


def volume_of(idno):
    with open(os.path.join(ROOT, 'data/works.json'), encoding='utf-8') as fh:
        for w in json.load(fh)['works']:
            if any(str(t['idno']) == str(idno) for t in w.get('texts', [])):
                vols = w.get('volumes') or []
                if vols: return int(vols[0])
    die(f'text {idno} not found in data/works.json (pass --scan)')


def trace(row, scan, thr, outdir):
    try:
        x0, y0, x1, y1 = [int(v) for v in row['bbox'].split(',')]
    except ValueError:
        die(f"line {row['line']} ({row['id']}): bbox must be x0,y0,x1,y1 integers, got {row['bbox']!r}")
    if x1 <= x0 or y1 <= y0:
        die(f"line {row['id']}: empty bbox {row['bbox']}")
    page = int(row['page'])
    dpi, margin = (1200, 6) if SIGNS['on'] else (DPI, MARGIN)
    with tempfile.TemporaryDirectory() as tmp:
        prefix = os.path.join(tmp, 'crop')
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', str(dpi),
                        '-x', str(x0), '-y', str(y0), '-W', str(x1 - x0), '-H', str(y1 - y0),
                        '-gray', '-png', '-singlefile', scan, prefix], check=True)
        im = Image.open(prefix + '.png').convert('L')
        bw = im.point(lambda v: 0 if v < thr else 255, '1')
        box = ImageOps.invert(bw.convert('L')).getbbox()
        if box is None:
            die(f"{row['id']}: the crop is blank (page {page}, bbox {row['bbox']}) - the bbox is wrong")
        box = (max(0, box[0] - margin), max(0, box[1] - margin),
               min(bw.width, box[2] + margin), min(bw.height, box[3] + margin))
        bw = bw.crop(box)
        pbm = os.path.join(tmp, 'crop.pbm')
        bw.save(pbm)
        os.makedirs(outdir, exist_ok=True)
        out = os.path.join(outdir, f"{row['id']}.svg")
        # SIZE: potrace's default writes one point per pixel, i.e. ~5.5x the printed size for a 400-dpi crop, and
        # `max-width: 100%` then blows every small figure up to the full column (a two-line figure 3/4 inch high on the
        # page rendered ~10x; caught in the first built A8 page, 2026-12-02). --resolution 267 = 400 dpi / 1.5, so the
        # SVG's width/height are 1.5x the PRINTED size: figure letters come out about the height of the body text.
        subprocess.run(['potrace', '-s', '--turdsize', '8', '--alphamax', '1.0', '--opttolerance', '0.4',
                        '--resolution', str(round(dpi / DISPLAY_SCALE)), '-o', out, pbm], check=True)
    return out, bw.size


def main():
    idno, ids, scan, thr, want_all = parse_args(sys.argv[1:])
    tsv = os.path.join(ROOT, 'data/plate-figures', f"{idno}{'.signs' if SIGNS['on'] else ''}.tsv")
    if not os.path.exists(tsv): die(f'no figure rows for {idno} ({os.path.relpath(tsv, ROOT)})')
    rows = read_rows(tsv)
    by_id = {r['id']: r for r in rows}
    todo = rows if want_all else [by_id[i] if i in by_id else die(f'{i}: not a row of {os.path.basename(tsv)}') for i in ids]
    if scan is None:
        vol = volume_of(idno)
        scan = os.path.join(ROOT, f'raw/scans/pl{vol:03d}/pl{vol:03d}.pdf')
    if not os.path.exists(scan): die(f'scan not found: {scan}')
    outdir = os.path.join(ROOT, 'data/plate-figures', str(idno))
    for r in todo:
        out, size = trace(r, scan, thr, outdir)
        print(f"{r['id']}: page {r['page']} -> {os.path.relpath(out, ROOT)} ({os.path.getsize(out) / 1024:.1f} KB, crop {size[0]}x{size[1]})")


if __name__ == '__main__':
    main()
