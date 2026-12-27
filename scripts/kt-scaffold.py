#!/usr/bin/env python3
"""Translation-as-plate-check scaffolds (the FitzRalph method, piloted on Dorotheus 2026-10-27).

The translator gets the RAW Kraken Greek (htr/QUEUE.md output), line-tagged, with the facing Latin column
of the same page (archive.org copyA OCR) as a witness, and reports every place the Greek is not what
the plate must say. Those reports replace the blind read + every-line check of scripts/pg-plate-api.py.

  python3 scripts/kt-scaffold.py <work> <chunk-id> <first p-NNNN:line> <last p-NNNN:line>
      e.g. dorotheus-doctrinae dd-001 p-0839:7 p-0843:4   ->  translate/<work>/<chunk-id>.md
  python3 scripts/kt-scaffold.py <work> brief <chunk-id> …  ->  translate/<work>/_briefs/<first>_<last>.md

Tags are pNNNN.LL = Kraken page file + line number in raw/kraken/<work>/text/p-NNNN.txt (identical in ruled/).
Run scripts/kt-rules.py <work> first: the scaffold then reads ruled/ (--raw for text/, --checked for checked/).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
WORKS = {  # work -> (column map, copyA djvu xml)
    'dorotheus-doctrinae': ('data/pg-column-maps/pg088.json', 'raw/scans/pg088/copyA_088_djvu.xml'),
    'moschus-pratum': ('data/pg-column-maps/pg087c.json', 'raw/scans/pg087c/copyA_087c_djvu.xml'),
    'procopius-rhetorica': ('data/pg-column-maps/pg087c.json', 'raw/scans/pg087c/copyA_087c_djvu.xml'),   # pp. 11–35 of the same volume
    'sophronius-orationes': ('data/pg-column-maps/pg087c.json', 'raw/scans/pg087c/copyA_087c_djvu.xml'),  # pp. 188–296 of the same volume
    # Maximus: NOT a Kraken base. raw/kraken/maximus-epistulae/{ruled,checked}/ = the API vision read of PG 91.363–650
    # checked once against the plate (raw/pg091/checked/, pilot 0i, CLOSED 2026-10-15); DOUBTS.tsv there = its 298 open
    # readings + the lines where a duplicate leaf's second read differs. Run with --checked so the doubts reach the scaffold.
    'maximus-epistulae': ('data/pg-column-maps/pg091.json', 'raw/pg091/091_djvu.xml'),
    'maximus-opuscula': ('data/pg-column-maps/pg091.json', 'raw/pg091/091_djvu.xml'),   # Kraken base, pp. 11–161 of the same volume (2026-11-06)
    'maximus-disputatio': ('data/pg-column-maps/pg091.json', 'raw/pg091/091_djvu.xml'),  # Kraken base, pp. 162–195 (2026-11-14)
    'maximus-mystagogia': ('data/pg-column-maps/pg091.json', 'raw/pg091/091_djvu.xml'),  # Kraken base, pp. 363–397 (2026-11-15)
    'maximus-ps59': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 431–439 (2026-11-21)
    'maximus-theopemptus': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 710–713 (2026-11-21)
    'maximus-capita-alia': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 714–744 (2026-11-21)
    'maximus-diversa-capita': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 602–709 (2026-11-22)
    'maximus-quaestiones-dubia': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 396–431 (2026-11-23)
    'maximus-oratio-dominica': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 439–458 (2026-11-28)
    'maximus-liber-asceticus': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 459–472 + 483–491 (473–482 = re-scan) (2026-11-28)
    'maximus-capita-caritate': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 492–553 (2026-11-29)
    'maximus-computus': ('data/pg-column-maps/pg019.json', 'raw/pg-djvu-xml/019-alt_djvu.xml'),  # Kraken base, PG 19 ALT scan (raw/pg-alt/019--patrologia-volumes.pdf) pp. 616–647 (2026-12-06)
    'maximus-capita-theologica': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 555–601 (2026-12-06)
    'maximus-ad-thalassium': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 125–396 (2026-12-06); pp. 147–148 + 299–316 SPLICED, see translate/maximus-ad-thalassium/SPLICE.tsv
    'maximus-ambigua': ('data/pg-column-maps/pg091.json', 'raw/pg091/091_djvu.xml'),  # Kraken base, PG 91 pp. 564–771 (2026-12-07); 14 duplicate leaves (568–573, 614–615, 702–705, 730–731) are not in ruled/ or checked/ and not in any chunk
    'maximus-acta': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 58–114 (2026-12-07); no witness; pp. 90–92 + 98–103 are LATIN-ONLY (no Greek in text/), Latin-only runs inside 70, 71, 89, 93, 97, 100, 104
    'maximus-vita': ('data/pg-column-maps/pg090.json', 'raw/pg090/090_djvu.xml'),  # Kraken base, PG 90 pp. 37–58:23 (Vita ac certamen BHG 1234, 2026-12-07); witness myriobiblos vita.html; p37 right edge clipped, p39 smeared
    # PG 3 Dionysius: no djvu XML on disk (raw/pg-djvu/003.txt has no coordinates), so no Latin witness in the scaffold; Greek side + column map only (2026-12-08)
    'dionysius-mt': ('data/pg-column-maps/pg003.json', None),  # Kraken base, PG 3 pdf pp. 499–532 (De mystica theologia), copied from raw/kraken/pg-003
    'dionysius-ch': ('data/pg-column-maps/pg003.json', None),  # Kraken base, PG 3 pdf pp. 60–185 (De caelesti hierarchia), copied from raw/kraken/pg-003 (2026-12-08)
    'dionysius-eh': ('data/pg-column-maps/pg003.json', None),  # Kraken base, PG 3 pdf pp. 185–292 (De ecclesiastica hierarchia), copied from raw/kraken/pg-003 (2026-12-08)
    'dionysius-dn': ('data/pg-column-maps/pg003.json', None),  # Kraken base, PG 3 pdf pp. 293–498 (De divinis nominibus), copied from raw/kraken/pg-003 (2026-12-09); ⚠ leaf swap pdf 321–324 (reading order 320,322,321,324,323,325), see pg003.json scanDefects
    'hesychius-p1': ('data/pg-column-maps/pg093.json', None),  # Kraken base, PG 93 pdf pp. 731-746 (Sermones) + 779-786 (Martyrium S. Longini), copied from raw/kraken/pg-093 (2026-12-27); no djvu XML for PG 93, so no Latin witness in the scaffold; files live in translate/palestine-p1/hesychius via symlink translate/hesychius-p1
    'antiochus-pandectes': ('data/pg-column-maps/pg089.json', 'raw/pg-djvu-xml/089_djvu.xml'),  # Kraken base, PG 89 pdf pp. 720-934 (Pandectes + Exomologesis), copied from raw/kraken/pg-089 (2026-12-27)
    'dionysius-ep': ('data/pg-column-maps/pg003.json', None),  # Kraken base, PG 3 pdf pp. 533–560 (Epistulae I–X), copied from raw/kraken/pg-003 (2026-12-09); Ep. XI (Latin only, p560@39–561) not ours
}

PDF_TEXT_WITNESS = {'hesychius-p1': 'raw/pg-pdf/093.pdf'}   # works whose Latin witness is the PDF text layer
SRC = None
if '--checked' in sys.argv: sys.argv.remove('--checked'); SRC = 'checked'   # plate-checked Greek (pg-plate-api.py) where it exists
if '--raw' in sys.argv: sys.argv.remove('--raw'); SRC = 'text'             # Kraken as it came, without the rule pass
work = sys.argv[1]
# Default since 2026-11-04: the rule-passed Greek (scripts/kt-rules.py) when it exists. Same files, same line
# numbers, so pNNNN.LL tags and kt-crop.py still point at the right plate line.
SRC = SRC or ('ruled' if os.path.isdir(os.path.join(ROOT, 'raw/kraken', work, 'ruled')) else 'text')
OUT = os.path.join(ROOT, 'translate', work)
os.makedirs(OUT, exist_ok=True)

if sys.argv[2] == 'brief':
    ks = sys.argv[3:]
    os.makedirs(f'{OUT}/_briefs', exist_ok=True)
    out = f'{OUT}/_briefs/{ks[0]}_{ks[-1].split("-")[-1]}.md'
    card = os.environ.get('KT_CARD', 'CARD.md')
    parts = [open(f'{OUT}/{card}').read()]
    for extra in ('GLOSSARY.md', 'MISREADS.md'):
        if os.path.exists(f'{OUT}/{extra}'): parts.append(open(f'{OUT}/{extra}').read())
    for k in ks: parts.append(f'# SCAFFOLD {k} (write: ~/patrologia/translate/{work}/{k}.en.md)\n\n' + open(f'{OUT}/{k}.md').read())
    open(out, 'w').write('\n\n---\n\n'.join(parts))
    print(out, sum(len(p.split()) for p in parts), 'words')
    sys.exit()

cid, first, last = sys.argv[2:5]
cmap_path, xml_path = WORKS[work]
_m = json.load(open(os.path.join(ROOT, cmap_path)))
cmap = {p['pdfPage']: p for p in _m['pages']}
DOUBTS = [l.rstrip('\n').split('\t') for l in open(os.path.join(ROOT, 'raw/kraken', work, 'checked', 'DOUBTS.tsv'))][1:] if SRC == 'checked' else []
SKIP = {l + 1 for l in _m.get('duplicateLeaves', [])}   # re-scanned duplicate leaves: pdf page = leaf + 1, never in the queue
regions = json.load(open(os.path.join(ROOT, 'raw/kraken', work, 'regions.json')))
xml = open(os.path.join(ROOT, xml_path)).read().split('<OBJECT ') if xml_path else None   # xml[k] = djvu page k (1-based) = pdf page k

# SPLICE.tsv (Ad Thalassium): Kraken page -> where its leaf really comes from. «ours pNNN» = our own scan's pdf page NNN
# (the djvu Latin of THAT page); «merton pNN» = raw/pg-alt/090--merton-bellarmine-1.pdf page NN (its own text layer, pdftotext -bbox).
SPLICE = {}
_sp = os.path.join(ROOT, 'translate', work, 'SPLICE.tsv')
if os.path.exists(_sp):
    for _l in open(_sp).read().split('\n')[1:]:
        _c = _l.split('\t')
        if len(_c) > 3 and _c[0].isdigit():
            _m2 = re.match(r'(ours|merton) p(\d+)', _c[2])
            if not (_m2.group(1) == 'ours' and int(_m2.group(2)) == int(_c[0])): SPLICE[int(_c[0])] = (_m2.group(1), int(_m2.group(2)))

def merton_words(n, pdf, pdffile='raw/pg-alt/090--merton-bellarmine-1.pdf'):
    import subprocess
    from PIL import Image
    t = subprocess.run(['pdftotext', '-f', str(n), '-l', str(n), '-bbox', os.path.join(ROOT, pdffile), '-'],
                       capture_output=True).stdout.decode('utf8', 'ignore')
    pw = float(re.search(r'<page width="([\d.]+)"', t).group(1))
    iw = Image.open(os.path.join(ROOT, 'raw/kraken', work, 'pages', f'p-{pdf:04d}.png')).width
    k = iw / pw
    return [(float(a) * k, float(b) * k, float(c) * k, float(d) * k, w) for a, b, c, d, w in
            re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', t)]

def latin(pdf):
    """Words of copyA's page whose centre falls in a Kraken MainText_ColLatin box, in reading order."""
    boxes = [r['box'] for r in regions.get(f'p-{pdf:04d}', []) if r['class'] == 'MainText_ColLatin']
    if xml is None and work in PDF_TEXT_WITNESS:   # no djvu XML: the volume PDF's own text layer (pdftotext -bbox), cut to Kraken's Latin boxes (hesychius-p1, 2026-12-27)
        ws = [(y1, x1, w) for x1, y1, x2, y2, w in merton_words(pdf, pdf, PDF_TEXT_WITNESS[work])
              if any(b[0] <= (x1 + x2) / 2 <= b[2] and b[1] <= (y1 + y2) / 2 <= b[3] for b in boxes)]
        rows = {}
        for y1, x1, w in sorted(ws): rows.setdefault(round(y1 / 25), []).append((x1, w))
        return '\n'.join(' '.join(w for _, w in sorted(r)) for _, r in sorted(rows.items())) + '\n(Latin from the volume PDF text layer, not a djvu OCR)'
    if xml is None: return '(no Latin witness for this work: no djvu XML on disk; read the facing Latin on the plate)'
    out = []
    src = SPLICE.get(pdf)
    if src and src[0] == 'merton':
        ws = [(y1, x1, w) for x1, y1, x2, y2, w in merton_words(src[1], pdf)
              if any(b[0] <= (x1 + x2) / 2 <= b[2] and b[1] <= (y1 + y2) / 2 <= b[3] for b in boxes)]
        rows = {}
        for y1, x1, w in sorted(ws): rows.setdefault(round(y1 / 25), []).append((x1, w))
        return '\n'.join(' '.join(w for _, w in sorted(r)) for _, r in sorted(rows.items())) + '\n(Latin from the Merton copy text layer)'
    if src: pdf = src[1]   # our own scan's page that carries this leaf: its djvu page
    for line in re.findall(r'<LINE[^>]*>(.*?)</LINE>', xml[pdf], re.S):
        ws = []
        for c, w in re.findall(r'<WORD coords="([^"]+)"[^>]*>([^<]*)</WORD>', line):
            x1, y2, x2, y1 = map(int, c.split(',')[:4])
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            if any(b[0] <= cx <= b[2] and b[1] <= cy <= b[3] for b in boxes): ws.append(w)
        if ws: out.append(' '.join(ws))
    return '\n'.join(out)

(fp, fl), (lp, ll) = [(int(s.split(':')[0][2:]), int(s.split(':')[1])) for s in (first, last)]
parts, words = [], 0
for pdf in range(fp, lp + 1):
    f = os.path.join(ROOT, 'raw/kraken', work, SRC, f'p-{pdf:04d}.txt')
    if not os.path.exists(f):
        if pdf in SKIP: continue
        sys.exit(f'missing {f}')
    lines = open(f).read().split('\n')
    a = fl if pdf == fp else 1
    b = ll if pdf == lp else len(lines)
    m = cmap[pdf]
    gcol = m['colRight'] if m['greekSide'] == 'right' else m['colLeft']
    lcol = m['colLeft'] if m['greekSide'] == 'right' else m['colRight']
    body = [f'p{pdf:04d}.{i:02d} | {lines[i-1]}' for i in range(a, b + 1) if lines[i - 1].strip()]
    words += sum(len(lines[i - 1].split()) for i in range(a, b + 1))
    note = '' if (a == 1 and b == len(lines)) else f' · lines {a}–{b} only'
    if pdf in SPLICE:
        _s = SPLICE[pdf]
        note += (f' · ⚠ SPLICED leaf: image = MERTON pdf p{_s[1]} (raw/pg-alt/090--merton-bellarmine-1.pdf; pencil marks are Merton\'s, never Migne\'s)'
                 if _s[0] == 'merton' else f' · ⚠ SPLICED leaf: image = our pdf p{_s[1]} (raw/pg-pdf/090.pdf), NOT p{pdf}')
    dz = [d for d in DOUBTS if d[0] == f'p-{pdf:04d}' and a <= int(d[1]) <= b]
    dtxt = ('\nOpen doubts from the plate check on this page (settle where the English depends on it; log in the OCR table):\n' +
            '\n'.join(f'- p{pdf:04d}.{int(d[1]):02d}: kept `{d[3]}` (blind read `{d[2]}`): {d[5] if len(d) > 5 else ""}' for d in dz) + '\n') if dz else ''
    parts.append(f'## p-{pdf:04d} · Greek col {gcol} · Latin col {lcol}{note}\n\n```\n' + '\n'.join(body) +
                 f'\n```\n\nLatin column {lcol} (whole page, archive.org OCR — a witness, not a source):\n\n> ' +
                 latin(pdf).replace('\n', '\n> ') + '\n' + dtxt)
head = f'chunk: {cid}\nwork: {work}\nsource: {SRC}\nrange: {first} – {last}\ngreek_words: {words}\n\n'
open(f'{OUT}/{cid}.md', 'w').write(head + '\n'.join(parts))
print(f'{OUT}/{cid}.md', words, 'Greek words')
