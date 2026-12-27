#!/usr/bin/env python3
"""Antiochus Monachus, Pandectes Scripturae sacrae (ap-001..045), PG 89, 1428-1856: the verify/ tables kt-to-site needs (2026-12-27;
the pattern of hs-tables.py / mt-tables.py). Source: translate/palestine-p2/ (= translate/antiochus-pandectes, a link) with the FINAL English
(never changed) and raw/kraken/antiochus-pandectes/checked/ (made by kt-apply + afterapply; never re-run kt-rules).
Writes translate/palestine-p2/verify/:
  GREEK-DROPS.tsv    whole lines that are not Greek text: Latin heading scraps ("ηΟΜiΑ xLI."), ghost lines (one or two letters, noise), the
                     ΛΟΓΟΣ lines (their text goes into the heading, see PATCHES), NOTAE, the Latin lines of the Greek column, a stray band letter alone
  GREEK-BREAKS.tsv   paragraph break before: the Prologue, each of the 130 homily headings, the Exomologesis heading, and each English paragraph
                     (placed by length inside each column and snapped to a sentence start: an ESTIMATE, see REPORT-BUILD.md)
  GREEK-BANDS.tsv    band letters: where the OCR glued one to a line, there; elsewhere the line the English [b: X] sits on (estimate)
  GREEK-PATCHES.tsv  heading lines set right from CHAPTERS.tsv; stray note letters (ᵃ ᵇ ... and * after them); glued band letters stripped;
                     the doxology moved off a line two chunks share; mixed-script words (GREEK-FIXES below)
  PRINT-ERRORS.tsv  the plate check's M rows (Migne's own misprints), for the cruces page
Run from ~/patrologia: python3 scripts/ap-tables.py"""
import csv, json, os, re, sys, difflib, unicodedata as ud, collections
nfc = lambda s: ud.normalize('NFC', s)
T = 'translate/palestine-p2/'; V = T + 'verify/'; K = 'raw/kraken/antiochus-pandectes/checked/'
os.makedirs(V, exist_ok=True)
cm = {p['pdfPage']: p for p in json.load(open('data/pg-column-maps/pg089.json'))['pages']}
gcol = lambda p: cm[p]['colRight'] if cm[p]['greekSide'] == 'right' else cm[p]['colLeft']
col2page = {gcol(p): p for p in cm}
def plines(p): return [nfc(l) for l in open(K + f'p-{p:04d}.txt').read().split('\n')]
def base(x): return ''.join(c for c in ud.normalize('NFD', x.lower()) if ud.category(c) in ('Ll', 'Lo'))
chunks = []
for i in range(1, 46):
    cid = f'ap-{i:03d}'
    r = tuple(map(int, re.search(r'range: p-(\d+):(\d+) – p-(\d+):(\d+)', open(T + cid + '.md').read()).groups())); chunks.append((cid, r))
LINES = {}          # (page, line) -> text, for every page of the work
for p in range(720, 935):
    for i, l in enumerate(plines(p), 1): LINES[(p, i)] = l
inrange = collections.OrderedDict()      # (page,line) -> [chunk ids]  (a line two chunks share is listed twice)
for cid, (fp, fl, lp, ll) in chunks:
    for p in range(fp, lp + 1):
        n = len(plines(p))
        for i in range(fl if p == fp else 1, (ll if p == lp else n) + 1): inrange.setdefault((p, i), []).append(cid)
SHARED = sorted(k for k, v in inrange.items() if len(v) > 1)
CH = list(csv.DictReader(open(T + 'CHAPTERS.tsv'), delimiter='\t'))
DROP = {}; PATCH = collections.defaultdict(list); BREAK = {}; BANDG = {}      # BANDG: (p,i) -> (letter, how)
def drop(p, i, why):
    if (p, i) in inrange and (p, i) not in DROP: DROP[(p, i)] = why
def patch(p, i, a, b, why): PATCH[(p, i)].append((a, b, why))

# ---------- numerals ----------
def grnum(n):
    ones = 'ΑΒΓΔΕϚΖΗΘ'; tens = 'ΙΚΛΜΝΞΟΠϞ'; hund = 'ΡΣΤΥΦΧΨΩϠ'
    return (hund[n // 100 - 1] if n >= 100 else '') + (tens[(n % 100) // 10 - 1] if (n % 100) >= 10 else '') + (ones[n % 10 - 1] if n % 10 else '') + 'ʹ'
LATSCRAP = re.compile(r'^[^\sΑ-Ωα-ωἀ-῾]{0,3}[A-Za-zΗΟΜΙΑΠΚηοiιΑΒμλνhHnDΣσΧxXΓ]{1,9}[ .]{0,2}[A-Za-zΙΧxXLlvVΣσiIΕ]{0,12}\.?»?$')
print('shared lines:', SHARED)

# ---------- headings: ΛΟΓΟΣ line + title line; the Latin scraps and ghost lines around them ----------
LOGOS = re.compile(r'^[λΛlLΡ][οΟoO][γΓΣΕΤςcΟο]?')
def find_heading(n, p, l):
    """the ΛΟΓΟΣ line near CHAPTERS' first line"""
    cand = []
    for pp, a, b in ((p, max(1, l - 4), l + 5), (p - 1, len(plines(p - 1)) - 3, len(plines(p - 1)))):
        for i in range(a, b + 1):
            t = LINES.get((pp, i), '')
            if LOGOS.match(t) and len(t) < 20 and not re.search(r'[a-zά-ώ]{4}', t[3:]): cand.append((pp, i))
    return [c for c in cand if c[0] == p] or cand

AMENRE = re.compile(r'[ΑἈ]μ[ήὴηὰ]|μήν|μὴν|Ἀμην|Αμην')
HEADS = {}      # n -> dict(logos=(p,i), title=(p,i), scraps=[(p,i)], ghosts=[(p,i)])
for r in CH:
    n = int(r['number'])
    if n in (0, 131): continue
    p, l = map(int, re.match(r'p(\d+):(\d+)', r['first_page:line']).groups())
    (hp, hi), = find_heading(n, p, l)
    tl = None
    ctitle = re.sub(r' \(.*$', '', r['greek_title_as_printed'])
    for i in range(hi + 1, hi + 6):
        b_ = base(LINES.get((hp, i), ''))
        if b_.startswith(('περι', 'πεοι', 'περ')) or difflib.SequenceMatcher(None, b_[:len(base(ctitle))], base(ctitle)).ratio() >= 0.7: tl = (hp, i); break
    assert tl, (n, hp, hi)
    scraps = []; i = hi - 1
    while i >= 1 and len(LINES[(hp, i)]) <= 24 and not AMENRE.search(LINES[(hp, i)]): scraps.append((hp, i)); i -= 1
    HEADS[n] = dict(logos=(hp, hi), title=tl, scraps=scraps, ghosts=[(hp, j) for j in range(hi + 1, tl[1])])

# ---------- apply the headings ----------
TITLEFIX = {30: 'Περὶ ψιθυρισμοῦ.', 46: 'Περὶ τοῦ μὴ μεγαλοφρονεῖν παρ᾿ ἑαυτῷ.'}          # the plate's title where the machine's line is not a word (ψυθυρισμοῦτ, Πεοὶ): CHAPTERS.tsv read on a contact sheet
def numeral_text(n): return 'ΛΟΓΟΣ ΠΡΩΤΟΣ' if n == 1 else 'ΛΟΓΟΣ ' + grnum(n)           # 123: Migne prints ΡΚΒʹ again; kept, the English note says so
for n, h in HEADS.items():
    lp, li = h['logos']; tp, ti = h['title']
    why = f'heading of homily {n}'
    drop(lp, li, f'{why}: the ΛΟΓΟΣ line ({LINES[(lp, li)]!r}); its text is set right in the title line'); 
    for (sp, si) in h['scraps']: drop(sp, si, f'{why}: Latin heading scrap / ghost before the ΛΟΓΟΣ line')
    for (gp, gi) in h['ghosts']: drop(gp, gi, f'{why}: Latin heading scrap / ghost between ΛΟΓΟΣ and the title')
    t = LINES[(tp, ti)]
    newt = TITLEFIX.get(n, t)
    patch(tp, ti, t, f'{numeral_text(n)}. {newt}', f'{why}: ΛΟΓΟΣ + numeral (by sequence; Migne prints ΡΚΒʹ for 123) set before the title' + (f'; title from CHAPTERS.tsv, the line read {t!r}' if n in TITLEFIX else ''))

# ---------- ghost lines (every one looked at on the plate: sheets of 2026-12-27, REPORT-BUILD.md) ----------
# page 731: a column of one-letter lines that is not on the plate (noise from the gutter); page-final fragments below the last Greek line are the foot notes' first marks
GHOST = {(731, i) for i in (6, 10, 14, 17, 20, 24, 27, 30, 32, 34, 36, 38, 39, 41, 42, 45, 67, 68)}
GHOST |= {(732, 34), (773, 27), (773, 32), (773, 34), (773, 36), (817, 37), (817, 39)}                                         # left-margin noise, plate seen (773, 817)
GHOST |= {(726, 51), (729, 40), (760, 55), (763, 39), (808, 47), (856, 52), (888, 54), (906, 53), (907, 45), (910, 56), (926, 54)}   # page-final fragments (text continues on the next page's first line)
GHOST |= {(873, 1)}                                                                                                             # Latin running head "HOMILIA XCIX. DE VISITATIONE." inside the Greek column
for k in sorted(GHOST): drop(k[0], k[1], f'ghost / Latin scrap / page-foot fragment: {LINES[k]!r}')
drop(913, 52, 'NOTAE: the heading of the editor\'s note block (not Greek text)')
# lines two chunks share (CHUNKS ranges meet on one line): see SHARED above. 754:9, 834:37 are Latin scraps (dropped as heading scraps/ghosts);
# 763:35 is hom 26's ΛΟΓΟΣ line (dropped; its numeral goes before the title); the doxologies 819:39 and 884:7 belong to the homily that ends there:
# the word Ἀμήν is moved up onto the line before (one line each, nothing lost, nothing doubled) and the shared line dropped.
for (p, i) in ((819, 39), (884, 7)):
    drop(p, i, f'doxology on a line two chunks share: Ἀμήν moved to p{p}.{i-1:02d}')
    patch(p, i - 1, LINES[(p, i - 1)], LINES[(p, i - 1)].rstrip() + ' Ἀμήν.', f'Ἀμήν moved up from the shared line p{p}.{i:02d} ({LINES[(p, i)]!r})')

# ---------- line cleaning: stray note letters, glued band letters ----------
SUPER = re.compile(r'\s*[ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻ]\*?')
GCLASS = {'Α': 'A', 'Β': 'B', 'B': 'B', 'Σ': 'C', 'ʃ': 'C', '𐅵': 'C', 'Ο': 'D', 'Π': 'D', 'Ν': 'D', 'Μ': 'D'}
WINDOW = {'A': (1, 3), 'B': (10, 20), 'C': (20, 36), 'D': (36, 50)}
END_RE = re.compile(r'(?:(?<=\s)|(?<=[\-,.·;»])|(?<=[\u1f00-\u1fff\u03ac-\u03ce]))([ΑΒΣΟΠΝΜB])\s*$')
START_RE = re.compile(r'^([ΑΒΣΟΠΝΜB])(?=\s|«)\s?')
GLYPH_RE = re.compile(r'[ʃ𐅵]+')
EVID = collections.defaultdict(list)       # page -> [(line, letter, how)]
KEPTCAP = []                               # capitals at a line end/start that were NOT taken for band letters (listed in the report)
STRIPS = []                                # (p, i, kind, removed)
FINAL = {}                                 # (p,i) -> cleaned text (before heading merge, Amen move, mixed-script fixes)
for (p, i), cids in inrange.items():
    if (p, i) in DROP: continue
    t = LINES[(p, i)]
    t2 = SUPER.sub('', t)
    if t2 != t: STRIPS.append((p, i, 'note letter', ''.join(SUPER.findall(t)).strip())); t = t2
    g_ = GLYPH_RE.search(t)
    if g_:
        if WINDOW['C'][0] + 4 <= i <= WINDOW['C'][1]: EVID[p].append((i, 'C', 'glyph ' + g_.group(0)))
        STRIPS.append((p, i, 'band glyph' + (' (C)' if WINDOW['C'][0] + 4 <= i <= WINDOW['C'][1] else ', outside the C window: no band taken'), g_.group(0))); t = (t[:g_.start()] + t[g_.end():]).rstrip()
    for rx, kind in ((END_RE, 'end'), (START_RE, 'start')):
        m = rx.search(t)
        if not m: continue
        cl = GCLASS[m.group(1)]; lo, hi = WINDOW[cl]
        if lo <= i <= hi:
            EVID[p].append((i, cl, f'glued at line {kind}: {m.group(1)}')); STRIPS.append((p, i, f'band letter ({cl}) glued at line {kind}', m.group(1)))
            t = (t[:m.start()] if kind == 'end' else t[m.end():]).strip(); break
        else: KEPTCAP.append((p, i, kind, m.group(1), LINES[(p, i)][-30:] if kind == 'end' else LINES[(p, i)][:30]))
    FINAL[(p, i)] = t
print('stripped', len(STRIPS), 'band evidence', sum(len(v) for v in EVID.values()), 'kept capitals', KEPTCAP)

# ---------- heading merge + Amen move into the line texts ----------
TEXT = dict(FINAL)                         # (p,i) -> text as it will stand (before mixed-script fixes and paragraph marks)
for n, h in HEADS.items():
    tp, ti = h['title']; t = TEXT[(tp, ti)]
    TEXT[(tp, ti)] = f'{numeral_text(n)}. {TITLEFIX.get(n, t)}'
for (p, i) in ((819, 39), (884, 7)): TEXT[(p, i - 1)] = TEXT[(p, i - 1)].rstrip() + ' Ἀμήν.'
HEADLINE = {HEADS[n]['title']: n for n in HEADS}; HEADLINE[(720, 24)] = 0; HEADLINE[(931, 22)] = 131
ORDER = [k for k in inrange if k not in DROP and LINES[k].strip()]       # a page file ends in a blank line after its last Greek line: not a line
# band evidence from the ghost lines "α"/"Α" at the top of a page (the band letter A read as a line of its own)
for (p, i), why_ in DROP.items():
    if LINES[(p, i)] in ('α', 'Α') and i <= 3:
        nxt = next((k for k in ORDER if k[0] == p and k[1] > i), None)
        if nxt: EVID[p].append((nxt[1], 'A', f'ghost line {LINES[(p, i)]!r} at p{p}.{i:02d} (band letter read as a line)'))

# ---------- the English: sentences, paragraphs, anchors, bands ----------
NOTEREF = re.compile(r'\[\^\d+\]')
def eng_paragraphs():
    out = []
    for cid, _ in chunks:
        body = re.sub(r'^title:.*\n', '', open(T + cid + '.en.md').read().partition('\n## Notes')[0].lstrip()); body = re.sub(r'^---\s*\n', '', body.lstrip()).strip()
        for par in body.split('\n\n'):
            if par.strip(): out.append((cid, par.strip()))
    return out
def clean_markers(par):
    """-> (clean text, [(offset, 'col'|'band', value)])"""
    marks = []; out = ''; pos = 0
    for m in re.finditer(r'\[\^\d+\]|\[(\d{4})\]\s*|\[b: ([A-D])\]\s*', par):
        out += par[pos:m.start()]; pos = m.end()
        if m.group(1): marks.append((len(out), 'col', m.group(1)))
        elif m.group(2): marks.append((len(out), 'band', m.group(2)))
    out += par[pos:]
    return out, marks
ESENT = re.compile(r'(?<=[.?!])[»”’\]\)]*\s+(?=[A-Z«“‘(\[\d])')
def split_e(text):
    out = []; s = 0
    for m in ESENT.finditer(text):
        out.append((s, m.start() + len(text[m.start():m.end()].rstrip()))); s = m.end()
    out.append((s, len(text))); return out
def nlet(s): return sum(c.isalpha() for c in s)

def split_g(text):
    """sentence spans of a Greek stream: after . ; ! (and a closing »), when the next word opens with a capital or «"""
    out = []; s = 0; n = len(text); i = 0
    while i < n:
        c = text[i]
        if c in '.;!' :
            j = i + 1
            while j < n and text[j] in '»”': j += 1
            k = j
            while k < n and text[k] == ' ': k += 1
            if k > j and k < n and (text[k] == '«' or ud.category(text[k]) == 'Lu' and text[k].isalpha()):
                out.append((s, j)); s = k; i = k; continue
        i += 1
    out.append((s, n)); return out

# ---------- the Greek stream of each piece ----------
def greek_stream(keys):
    """join kept lines (hyphen-aware); returns text and [(start, key)]"""
    txt = ''; starts = []
    for k in keys:
        t = TEXT[k].strip()
        if not t: continue
        if txt.endswith('-') and not txt.endswith(' -'): txt = txt[:-1]
        elif txt: txt += ' '
        starts.append((len(txt), k)); txt += t
    return txt, starts
PIECES = []        # (n, heading key, [body keys])
heads_sorted = sorted(((k, n) for k, n in HEADLINE.items()), key=lambda x: ORDER.index(x[0]))
for idx, (hk, n) in enumerate(heads_sorted):
    a = ORDER.index(hk); b = ORDER.index(heads_sorted[idx + 1][0]) if idx + 1 < len(heads_sorted) else len(ORDER)
    PIECES.append((n, hk, ORDER[a + 1:b]))
assert [x[0] for x in PIECES] == list(range(0, 132)), [x[0] for x in PIECES][:5]
EPARS = eng_paragraphs()
HEADRE = re.compile(r'^(\d{1,3})\. [A-Z]'); 
EPIECES = []       # per piece: list of paragraphs (index into EPARS)
cur = None
for pi_, (cid, par) in enumerate(EPARS):
    c_, _m = clean_markers(par)
    mh = HEADRE.match(c_)
    isprol = c_.startswith('PROLOGUE OF ANTIOCHUS'); ispray = c_.startswith('ON PRAYER AND CONFESSION')
    if (mh and len(c_) < 160 and not re.search(r'[a-z]{3}', re.sub(r'\[\^\d+\]', '', c_))) or isprol or ispray:
        cur = {'n': 0 if isprol else 131 if ispray else int(mh.group(1)), 'head': pi_, 'body': []}; EPIECES.append(cur)
    else: cur['body'].append(pi_)
assert [e['n'] for e in EPIECES] == list(range(0, 132)), [e['n'] for e in EPIECES][:5]
print('pieces ok:', len(PIECES), len(EPIECES))

# ---------- Gale-Church alignment of the sentences of each piece (English paragraph starts -> Greek break places; English bands -> Greek lines) ----------
import math
def Phi(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
BEADS = [(1, 1, 0.0), (1, 0, 5.0), (0, 1, 5.0), (2, 1, 2.6), (1, 2, 2.6), (2, 2, 4.4), (3, 1, 5.0), (1, 3, 5.0), (3, 2, 6.0), (2, 3, 6.0)]
PAGE_PENALTY = 3.0
col_page = lambda col: col2page[int(col)]
curpage = [None]
ESENTS = {}      # piece n -> list of dict(letters, page, para(local idx), pstart(bool), text)
EBANDS = {}      # piece n -> [(letter, sentence idx, fraction, page)]
for e in EPIECES:
    n = e['n']; sents = []; bands = []
    # the heading paragraph: only the page anchors in it matter
    _c, hm = clean_markers(EPARS[e['head']][1])
    for off, kind, val in hm:
        if kind == 'col': curpage[0] = col_page(val)
    hb = [(v, off) for off, kind, v in hm if kind == 'band']
    for li, pi_ in enumerate(e['body']):
        c_, marks = clean_markers(EPARS[pi_][1])
        spans = split_e(c_); par_start_page = curpage[0]
        pageat = lambda off, incl=True: next((col_page(v) for o, k_, v in reversed(marks) if k_ == 'col' and (o <= off)), par_start_page)
        for si, (a, b) in enumerate(spans):
            sents.append(dict(letters=nlet(c_[a:b]), page=pageat(a), para=li, pstart=(si == 0), text=c_[a:b]))
            for mi, (off, kind, val) in enumerate(marks):
                if kind == 'band' and a <= off <= b and not (off == b and si + 1 < len(spans)):
                    pgb = next((col_page(v) for o, k_, v in reversed(marks[:mi]) if k_ == 'col'), par_start_page)      # the columns BEFORE this band in the text (a band may stand right before the next anchor)
                    bands.append((val, len(sents) - 1, (off - a) / max(1, b - a), pgb))
        cols_ = [col_page(v) for o, k_, v in marks if k_ == 'col']
        if cols_: curpage[0] = cols_[-1]
    ESENTS[n] = sents; EBANDS[n] = bands; EBANDS[(n, 'head')] = hb
GRK = {}
for n, hk, keys in PIECES:
    txt, starts = greek_stream(keys); spans = split_g(txt)
    def keyat(pos):
        k = None
        for st, kk in starts:
            if st <= pos: k = (st, kk)
            else: break
        return k
    GRK[n] = dict(text=txt, starts=starts, spans=spans, sents=[dict(letters=nlet(txt[a:b]), page=keyat(a)[1][0], a=a, b=b) for a, b in spans])
rat_e = sum(s['letters'] for v in ESENTS.values() for s in v); rat_g = sum(s['letters'] for v in GRK.values() for s in v['sents'])
CRATIO = rat_e / rat_g
print('english/greek letters ratio', round(CRATIO, 3), 'greek sentences', sum(len(v['sents']) for v in GRK.values()), 'english sentences', sum(len(v) for v in ESENTS.values()))
def bead_cost(G, E, gi, gj, ei, ej, pri):
    lg = sum(x['letters'] for x in G[gi:gj]); le = sum(x['letters'] for x in E[ei:ej])
    if lg == 0 and le == 0: return 99
    if lg == 0 or le == 0: base_ = 7.0 + pri
    else:
        z = (le - lg * CRATIO) / math.sqrt(lg * CRATIO * 6.8)
        base_ = -math.log(max(2 * (1 - Phi(abs(z))), 1e-4)) + pri
    pen = 0
    if gj > gi and ej > ei: pen = PAGE_PENALTY * abs(G[gi]['page'] - E[ei]['page'])
    return base_ + pen
def align(G, E):
    m, k = len(G), len(E); INF = 1e18
    D = [[INF] * (k + 1) for _ in range(m + 1)]; B = [[None] * (k + 1) for _ in range(m + 1)]; D[0][0] = 0
    for i in range(m + 1):
        for j in range(k + 1):
            if D[i][j] >= INF: continue
            for dg, de, pri in BEADS:
                i2, j2 = i + dg, j + de
                if i2 > m or j2 > k: continue
                c = D[i][j] + bead_cost(G, E, i, i2, j, j2, pri)
                if c < D[i2][j2]: D[i2][j2] = c; B[i2][j2] = (i, j)
    beads = []; i, j = m, k
    while (i, j) != (0, 0):
        pi_, pj_ = B[i][j]; beads.append((pi_, i, pj_, j)); i, j = pi_, pj_
    return beads[::-1], D[m][k]
ALIGN = {}
tot_cost = 0
for n in range(0, 132):
    ALIGN[n], c = align(GRK[n]['sents'], ESENTS[n]); tot_cost += c
print('aligned all pieces; mean cost per bead', round(tot_cost / sum(len(v) for v in ALIGN.values()), 2))


def clause_starts(txt, a, b):
    out = []; i = a
    while i < b - 1:
        if txt[i] in '.;·:!»':
            j = i + 1
            while j < b and txt[j] in '»”': j += 1
            k = j
            while k < b and txt[k] == ' ': k += 1
            if k > j and k < b and (txt[k] == '«' or (txt[k].isalpha() and ud.category(txt[k]) == 'Lu')): out.append(k); i = k; continue
        i += 1
    return out

# ---------- paragraph breaks and band lines from the alignment ----------
def line_of(n, pos):
    """key of the Greek line that holds stream position pos of piece n, and the offset inside the line's contribution"""
    st = GRK[n]['starts']; k = st[0]
    for a, kk in st:
        if a <= pos: k = (a, kk)
        else: break
    return k[1], pos - k[0]
BREAKS = {}      # key -> why ; whole-line breaks
MIDBREAK = collections.defaultdict(list)     # key -> [offset in the line text]
RATIOS = []; CLAUSE = []
for n in range(0, 132):
    pn, hk, keys = PIECES[n]
    if n > 0: BREAKS[hk] = f'heading {n}'
    if keys: BREAKS[keys[0]] = f'body of {n} after its heading'
    G = GRK[n]; E = ESENTS[n]; al = ALIGN[n]
    where = {}
    for bi, (gi, gj, ei, ej) in enumerate(al):
        for j in range(ei, ej): where[j] = bi
    paras = sorted({j for j, s_ in enumerate(E) if s_['pstart'] and s_['para'] > 0})
    for j in paras:
        bi = where[j]; gi, gj, ei, ej = al[bi]
        if ei == j: g = gi; pos = G['sents'][g]['a'] if 0 < g < len(G['sents']) else None
        elif gj > gi:        # the English splits what the Greek keeps in one sentence: the nearest clause boundary to the proportional place
            ga, gb = G['sents'][gi]['a'], G['sents'][gj - 1]['b']
            phi = sum(x['letters'] for x in E[ei:j]) / max(1, sum(x['letters'] for x in E[ei:ej])); target = ga + phi * (gb - ga)
            cands = [p_ for p_ in clause_starts(G['text'], ga, gb) if p_ > ga]
            best = min(cands, key=lambda p_: abs(p_ - target)) if cands else None
            if best is not None and abs(best - target) <= 0.35 * (gb - ga): pos = best; CLAUSE.append((n, j))
            else: pos = G['sents'][gj]['a'] if gj < len(G['sents']) else None
        else: pos = G['sents'][gj]['a'] if gj < len(G['sents']) else None
        if pos is None or pos <= 0: continue
        k, off = line_of(n, pos)
        if off <= 0: BREAKS.setdefault(k, f'paragraph (English para of homily {n})')
        else: MIDBREAK[k].append(off)
print('whole-line breaks', len(BREAKS), '| mid-line breaks', sum(len(v) for v in MIDBREAK.values()), '| clause-level (inside a Greek sentence):', len(CLAUSE))

# ---------- bands ----------
BANDS = {}          # key -> (letter, how)
BANDLOG = []        # (page, letter, how, detail)
posidx = {k: i for i, k in enumerate(ORDER)}
def band_key(n, ei_sent, frac):
    G = GRK[n]; E = ESENTS[n]; al = ALIGN[n]
    bi = next(b for b, (gi, gj, ei, ej) in enumerate(al) if ei <= ei_sent < ej); gi, gj, ei, ej = al[bi]
    if gj == gi: pos = G['sents'][gi]['a'] if gi < len(G['sents']) else G['sents'][-1]['b'] - 1
    else:
        ga, gb = G['sents'][gi]['a'], G['sents'][gj - 1]['b']
        phi = (sum(x['letters'] for x in E[ei:ei_sent]) + frac * E[ei_sent]['letters']) / max(1, sum(x['letters'] for x in E[ei:ej])); pos = ga + phi * (gb - ga)
    k, off = line_of(n, int(pos)); st = G['starts']
    # nearest line start
    cand = [(abs(a - pos), kk) for a, kk in st]
    return min(cand)[1]
PAGEBANDS = collections.defaultdict(list)       # page -> [(letter, est key or fixed key)]
for n in range(0, 132):
    pn, hk, keys = PIECES[n]
    for letter, off in EBANDS[(n, 'head')]:
        PAGEBANDS[hk[0]].append([letter, hk, 'heading line (the English band stands on the heading)'])
    for letter, sj, frac, pg in EBANDS[n]:
        k = band_key(n, sj, frac)
        if pg is not None and pg != k[0]:       # the estimate fell across a page break: the band stands on the page the English puts it on (its nearest end)
            kp = [x for x in ORDER if x[0] == pg]
            if kp: BANDLOG.append((pg, letter, 'ESTIMATE CLAMPED TO THE ENGLISH PAGE', f'estimate {k}')); k = kp[-1] if k[0] > pg else kp[0]
        PAGEBANDS[k[0]].append([letter, k, 'estimated from the English'])
CONFL = []
for p in sorted(set(PAGEBANDS) | set(EVID)):
    eng = PAGEBANDS.get(p, []); ev = list(EVID.get(p, []))
    for (li, letter, how) in sorted(ev):
        key = (p, li)
        if key not in posidx: BANDLOG.append((p, letter, 'EVIDENCE LINE NOT KEPT', how)); continue
        match = next((b for b in eng if b[0] == letter and (b[2].startswith('estimated') or b[2].startswith('heading'))), None)
        if match:
            d = abs(posidx[match[1]] - posidx[key]); match[1] = key; match[2] = f'letter glued to the line in the OCR ({how}); English band matched'
            if d > 4: CONFL.append((p, letter, d))
        else:
            eng.append([letter, key, f'letter glued to the line in the OCR ({how}); no [b: {letter}] in the English on this page']); BANDLOG.append((p, letter, 'EVIDENCE WITHOUT ENGLISH BAND', how))
    PAGEBANDS[p] = eng
for p, lst in PAGEBANDS.items():
    for letter, key, how in sorted(lst, key=lambda b: posidx[b[1]]):
        if key in BANDS and BANDS[key][0] != letter: BANDLOG.append((p, letter, 'TWO BANDS ON ONE LINE', f'{BANDS[key][0]} and {letter} at {key}'))
        BANDS[key] = (letter, how)
print('bands placed', len(BANDS), '| of them glued evidence:', sum('glued' in v[1] for v in BANDS.values()), '| estimated:', sum(v[1] == 'estimated from the English' for v in BANDS.values()), '| conflicts >4 lines:', CONFL)
print(collections.Counter(b[2] for b in BANDLOG))

# ---------- words with Latin letters or mixed scripts left in the Greek ----------
def is_lat(c): return c.isalpha() and c.isascii()
def mixed_tokens():
    out = []
    for k in ORDER:
        t = TEXT[k]
        for m in re.finditer(r'\S+', t):
            w = m.group(0)
            if any(is_lat(c) for c in w) or any(ud.name(c, '').startswith(('LATIN', 'CYRILLIC', 'MODIFIER')) and not c.isascii() for c in w if c.isalpha()):
                out.append((k, w))
    return out

# ---------- Greek fixes: Latin letters / stray marks (each looked at in context; the ones marked * also on the plate crop) ----------
FIXES = [   # (page, line, from, to, why)
 (728, 28, ' ᵠ.', '.', 'stray note letter'),
 (739, 21, 'ἡʹ δόξα', 'ἡ δόξα', 'stray prime'),
 (783, 30, 'ἐπι-y', 'ἐπι-', 'stray Latin y after the hyphen'),
 (801, 56, 'vοὺς', 'νοὺς', 'Latin v for ν (ὀρφα-|νοὺς)'),
 (805, 19, 'εʹ͂ μπροσθεν', 'ἔμπροσθεν', 'ἔμπροσθεν mangled by the OCR'),
 (812, 24, ' ἐν- or ἀν-', ' ἀν-', 'OCR junk "ἐν- or" before ἀν-|έχεσθε (context only; crop not read)'),
 (814, 1, 'Aἔνοχος ἔσταιεἰς', 'ἔνοχος ἔσται εἰς', 'Latin A is the band letter glued on; ἔσται|εἰς split'),
 (818, 3, 'xρι-', 'Χρι-', 'Latin x for Χ (Χρι-|στῷ)'),
 (830, 33, 'Aυτῷ', 'Αὐτῷ', 'Latin A'),
 (832, 40, 'αi̓ῶναs. Αμήν.', 'αἰῶνας. Ἀμήν.', 'Latin i, s and a combining mark'),
 (848, 29, ' δέʹ·', ' δέ·', 'stray prime'),
 (864, 16, 'vαι τὸν', 'ναι τὸν', 'Latin v (γνῶ-|ναι)'),
 (866, 2, '.»Aυτῷ', '.» Αὐτῷ', 'Latin A; run-together words'),
 (866, 26, 'λήψεταtαὐτό', 'λήψεται αὐτό', 'Latin t between words'),
 (869, 14, '«Mακάριοι', '«Μακάριοι', 'Latin M'),
 (909, 49, ' ο, x', '', 'trailing note marks; the plate line ends at ἰδίων'),
 (909, 54, '-;«Ἡ i-', '-', 'trailing junk after πλη-'),
 (923, 31, ' P.', '', 'band letter C glued at the line end (read as P)'),
 (924, 16, 'xαὶ', 'καὶ', 'Latin x'),
 (927, 8, 'Εi γὰρ', 'Εἰ γὰρ', 'Latin i'),
 (928, 53, 'Πνεύμαʹ', 'Πνεύματι', 'mangled line end (plate shows Πνεύμα..., right edge clipped)'),
 (934, 39, 'vων. Αμήν.', 'νων. Ἀμήν.', 'Latin v'),
 (777, 36, 'Ἀμήνι', 'Ἀμήν.', 'stray ι for the full stop; plate read'),
 (858, 24, 'ὑπόκεινταν', 'ὑπόκεινται', 'plate read'),
 (858, 25, 'Θεοῦ καγὰραφρονῶν', 'Θεοῦ καταφρονῶν', 'plate read'),
]
FIXLOG = []
for p, i, a, b, why in FIXES:
    k = (p, i)
    if k not in TEXT: FIXLOG.append((k, a, 'LINE NOT KEPT')); continue
    if a not in TEXT[k]: FIXLOG.append((k, a, 'NOT FOUND in ' + TEXT[k])); continue
    TEXT[k] = TEXT[k].replace(a, b, 1); FIXLOG.append((k, a, why))
# Latin-letter 'Αμήν'-type leftovers: the Amen forms are Greek letters; report what still has Latin letters
LEFT = [(k, w) for k, w in mixed_tokens() if any(is_lat(c) for c in w)]
print('fixes applied', sum(1 for f in FIXLOG if f[2] != 'LINE NOT KEPT' and not f[2].startswith('NOT')), 'of', len(FIXES), '| problems:', [f for f in FIXLOG if f[2].startswith(('NOT', 'LINE'))], '| Latin letters still in Greek:', LEFT)

# ---------- lexicon scan: Greek forms the PG-wide frequency list (raw/greek-lexicon.tsv) has never or hardly seen ----------
def lexkey(w):
    w = ud.normalize('NFD', w.lower()).replace('\u0300', '\u0301')
    w = re.sub('[’᾿ʼ´΄\']', '’', ud.normalize('NFC', w)); return w.strip('’') if not w.endswith('’') else w
LEX = {}
if os.path.exists('raw/greek-lexicon.tsv'):
    for l in open('raw/greek-lexicon.tsv'): a_, _, n_ = l.rstrip('\n').partition('\t'); LEX[a_] = int(n_)
TOKRE = re.compile(r"[Ͱ-Ͽἀ-῿̀-ͯ]+[’᾿'´]?")
OWN = collections.Counter(); WHERE = {}
for k in ORDER:
    for w in TOKRE.findall(TEXT[k]):
        kk = lexkey(w.strip('-')); OWN[kk] += 1; WHERE.setdefault(kk, (k, w))
SUSP = sorted(((LEX.get(kk, 0) - OWN[kk], OWN[kk], kk) for kk in OWN if len(kk) > 3 and LEX.get(kk, 0) - OWN[kk] <= 1 and kk[0].islower() and (OWN[kk] <= 2)))
print('lexicon scan: forms', len(OWN), '| unseen elsewhere in PG (count minus ours <=1):', len(SUSP))

# ---------- glued words: a token the PG list has never seen that splits into two frequent words ----------
def _b(w): return ''.join(c for c in ud.normalize('NFD', w.lower()) if ud.category(c) != 'Mn')
LB = collections.Counter()
for k_, v_ in LEX.items(): LB[_b(k_)] += v_
FUNC = {_b(x) for x in 'καὶ γὰρ δὲ μὴ οὐ τὰς τὰ τῆς τοῦ τὸν τὴν τῶν τοῖς τῷ ἐν εἰς ἐπὶ ἐπ ὡς ὅτι ἀλλὰ ἢ αὐτοῦ αὐτὸν αὐτῆς αὐτῷ ὑμῖν ἡμῖν σου μου ἐστὶν ἐστι εἶπον πάλιν αὖθις ἕως ἐκ ἐξ πρὸς παρὰ κατὰ μετὰ ἐφ ἀπὸ ὑπὲρ διὰ ἵνα ὁ οἱ ἡ'.split()}
GLUEOK = set('Καὶπάλιν καὶσύζυγος καὶἐσθίειν Φαρισαῖοιεἶπον στόματιαὐτοῦ τὰςψυχὰς ἀληθείαςἕως ἁγιάζεταιτὴν μεγάλησου καὶκακία δοθήσεταιὑμῖν αὕτηἐστὶν καὶοὐκ θυσίανκαὶ δίδωμιὑμῖν φωτίζεταιἐκ Καὶαὖθις γὰρδύναταί γὰρφησὶν ἀποστῆναιτῆς μουεἰς'.split())
def split_glued(w):
    core = re.sub(r"^[^\wͰ-Ͽἀ-῿]+|[^\wͰ-Ͽἀ-῿᾿’]+$", '', w)
    if core not in GLUEOK: return None
    best = None
    for j in range(2, len(core) - 1):
        a_, b_ = core[:j], core[j:]
        fa, fb = LB.get(_b(lexkey(a_)), 0), LB.get(_b(lexkey(b_)), 0)
        okA = _b(a_) in FUNC and fb >= 20 and len(b_) >= 3; okB = _b(b_) in FUNC and fa >= 20 and len(a_) >= 4
        if (okA or okB) and (best is None or min(fa, fb) > best[0]): best = (min(fa, fb), a_, b_)
    return best
GLUE = []
for k in ORDER:
    new = []
    for w in TEXT[k].split(' '):
        s_ = split_glued(w)
        if s_ and w.replace(s_[1] + s_[2], s_[1] + ' ' + s_[2]) != w:
            GLUE.append((k, w, s_[1] + ' ' + s_[2], s_[0])); w = w.replace(s_[1] + s_[2], s_[1] + ' ' + s_[2], 1)
        new.append(w)
    TEXT_GLUED = ' '.join(new)
    if TEXT_GLUED != TEXT[k]: TEXT[k] = TEXT_GLUED
print('glued words split:', len(GLUE))

# ---------- further run-together words from the suspect list, set apart by hand (each from its context) ----------
MANUAL = {'κάμνονταἐπισκεψώμεθα': 'κάμνοντα ἐπισκεψώμεθα', 'εὐλαβεῖσθαιπρεσβύτας': 'εὐλαβεῖσθαι πρεσβύτας', 'καὶσφόδραβαρύτατος': 'καὶ σφόδρα βαρύτατος',
  'ἀντιστήσεταιοὐδεὶς': 'ἀντιστήσεται οὐδεὶς', 'εἰσακουσθήσεταιὁ': 'εἰσακουσθήσεται ὁ', 'σπλαγχνίζεταιἐπὶ': 'σπλαγχνίζεται ἐπὶ', 'ἡμῶνσυγκατάβασιν': 'ἡμῶν συγκατάβασιν',
  'ἀπηγόρευταιπαρὰ': 'ἀπηγόρευται παρὰ', 'μαρσίππῳσταθμία': 'μαρσίππῳ σταθμία', 'ἐκκαυθήσεταιπυρ': 'ἐκκαυθήσεται πυρ', 'ἕναεὐλαβούμενος': 'ἕνα εὐλαβούμενος',
  'θυσιαστηριοτοῦ': 'θυσιαστηρίου τοῦ', 'ἐπελεύσεταιἐπ᾿': 'ἐπελεύσεται ἐπ᾿', 'Οἱμακαρίζοντες': 'Οἱ μακαρίζοντες', 'ἐπικέκληταιἐπ᾿': 'ἐπικέκληται ἐπ᾿',
  'ἐστερημένηκαὶ': 'ἐστερημένη καὶ', 'λυπεῖσθαικαθ᾿': 'λυπεῖσθαι καθ᾿', 'ἀκούομενπαρ᾿': 'ἀκούομεν παρ᾿', 'χείληἄφρονος': 'χείλη ἄφρονος'}
MANLOG = []
for k in ORDER:
    t = TEXT[k]
    for a_, b_ in MANUAL.items():
        if a_ in t: t = t.replace(a_, b_); MANLOG.append((k, a_, b_))
    TEXT[k] = t
print('manual run-together splits:', len(MANLOG), 'of', len(MANUAL), 'tokens;', 'not found:', [a_ for a_ in MANUAL if not any(a_ == m[1] for m in MANLOG)])

# ---------- write the tables ----------
RAW = {}
def rawline(p, i):
    if p not in RAW: RAW[p] = open(f'{K}p-{p:04d}.txt', encoding='utf-8').read().split('\n')
    return RAW[p][i - 1].strip()
CALLRE = re.compile(r'\s*\([^()\s]{1,3}\)|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
os.makedirs(V, exist_ok=True)
# continuation of a wrapped heading (title ends in a hyphen): the paragraph break after the heading moves one line down
for n, hk, keys in PIECES:
    if n and keys and TEXT[hk].rstrip().endswith('-') and keys[0] in BREAKS and BREAKS[keys[0]].startswith('body of'):
        BREAKS.pop(keys[0]); 
        if len(keys) > 1: BREAKS[keys[1]] = f'body of {n} after its wrapped heading'
FINALTEXT = {}
for k in ORDER:
    t = TEXT[k]
    for off in sorted(MIDBREAK.get(k, []), reverse=True):
        if 0 < off < len(t): t = t[:off].rstrip() + '¶' + t[off:].lstrip()
    FINALTEXT[k] = t
with open(f'{V}/GREEK-DROPS.tsv', 'w') as o:
    o.write('page\tline\ttext\twhy\n')
    for (p, i), why in sorted(DROP.items()):
        if (p, i) in inrange: o.write(f'p-{p:04d}\t{i}\t{rawline(p, i)}\t{why}\n')
npatch = 0
with open(f'{V}/GREEK-PATCHES.tsv', 'w') as o:
    o.write('page\tline\tfrom\tto\tsource\n')
    for k in ORDER:
        base_ = CALLRE.sub('', rawline(*k)).strip()
        if ud.normalize('NFC', base_) != FINALTEXT[k]:
            o.write(f'p{k[0]:04d}\t{k[1]}\t{base_}\t{FINALTEXT[k]}\tap-tables.py (heading/ghost/glue/Latin-letter/paragraph work; see REPORT-BUILD.md)\n'.replace('p' + f'{k[0]:04d}', f'p-{k[0]:04d}', 1)); npatch += 1
with open(f'{V}/GREEK-BREAKS.tsv', 'w') as o:
    o.write('page\tline\tcaput\ty\tdrop\n')
    for k, why in sorted(BREAKS.items()):
        if k in posidx: o.write(f'p-{k[0]:04d}\t{k[1]}\t{why}\t\t\n')
with open(f'{V}/GREEK-BANDS.tsv', 'w') as o:
    o.write('page\tline\tletter\thow\tstrip_from\tstrip_to\n')
    for k, (letter, how) in sorted(BANDS.items()): o.write(f'p-{k[0]:04d}\t{k[1]}\t{letter}\t{how}\t\t\n')
# PRINT-ERRORS.tsv is written by kt-apply (148 M rows, 2026-12-27 14:42): not touched here
ic = list(csv.DictReader(open(T + 'IMAGE-CHECK.tsv'), delimiter='\t'))
print('written: drops', len(DROP), 'patches', npatch, 'breaks', sum(1 for k in BREAKS if k in posidx), 'bands', len(BANDS), 'M rows', sum(1 for r in ic if r['verdict'] == 'M'))
