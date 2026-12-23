#!/usr/bin/env python3
"""Check transcribed number tables against the rule each one follows (D2, data/briefs/BOETHIUS-D2-BRIEF.md).

Usage: python3 scripts/check-arith-tables.py <textIdno>        exit 1 if any cell or coverage problem

Reads data/plate-figures/<idno>.rules.tsv (columns: id row rule source), one line per ROW of a table:
  id      f12, a `table` row of data/plate-figures/<idno>.tsv whose cells are in <idno>/f12.html
  row     1-based <tr> number in f12.html
  rule    a Python expression giving the whole number expected in the n-th NUMERIC cell of that row (n = 1, 2, 3 …). Names it may use:
          n; N (how many numeric cells the row has); r(k, n) = the EXPECTED n-th number of row k of the same table; math, sum, range.
          `none` = the row follows no rule (say why in `source`); it is listed, not checked.
          `lit a b c` = the numbers the running text itself states for this row.
  source  the words of the text (with column) that give the rule

A misprint keeps the printed number and carries the right one beside it:  18 <span class="fig-read">[read 81]</span>
So a cell is right when its printed number = the rule and it has no mark, or its MARK = the rule and its printed number does not.
It never changes a file. Every numeric row of every table must have a line here: an unlisted row is reported.
"""
import csv, html, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
READ = re.compile(r'<span class="fig-read">\s*\[read (\d+)\]\s*</span>')


def rows_of(path):
    """[[(printed, mark or None), …] per <tr>]; a cell with several numbers gives several entries."""
    out = []
    for tr in re.findall(r'<tr.*?</tr>', open(path, encoding='utf-8').read(), re.S):
        nums = []
        for cell in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S):
            text = html.unescape(re.sub(r'<(?!span class="fig-read"|/span)[^>]+>', ' ', cell))
            for m in re.finditer(r'(\d+)\s*(<span class="fig-read">\s*\[read \d+\]\s*</span>)?', re.sub(r'\[read (\d+)\]', r'[read \1]', text)):
                if text[:m.start()].endswith('[read '): continue
                mk = READ.search(m.group(2)) if m.group(2) else None
                nums.append((int(m.group(1)), int(mk.group(1)) if mk else None))
        out.append(nums)
    return out


def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    idno = sys.argv[1]
    base = os.path.join(ROOT, 'data/plate-figures', idno)
    with open(base + '.tsv', encoding='utf-8') as fh:
        figs = [r for r in csv.DictReader((l for l in fh if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE)]
    with open(base + '.rules.tsv', encoding='utf-8') as fh:
        rules = {}
        for r in csv.DictReader((l for l in fh if l.strip() and not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE):
            key = (r['id'], int(r['row']))
            if key in rules: sys.exit(f'{key}: two rules')
            rules[key] = (r['rule'].strip(), (r.get('source') or '').strip())
    bad, checked, marks, unruled, used = [], 0, [], [], set()
    for f in figs:
        if f['kind'] != 'table': continue
        path = os.path.join(base, f['id'] + '.html')
        if not os.path.exists(path): bad.append(f"{f['id']}: no {f['id']}.html"); continue
        rows = rows_of(path)

        def expect(k, n, depth=0):
            rule = rules[(f['id'], k)][0]
            if depth > 40: raise ValueError('rules refer to each other in a circle')
            if rule.startswith('lit '): return int(rule.split()[n])
            return eval(rule, {'__builtins__': {}}, {'n': n, 'N': len(rows[k - 1]), 'r': lambda a, b: expect(a, b, depth + 1),
                                                     'math': math, 'sum': sum, 'range': range})
        for k, nums in enumerate(rows, start=1):
            if not nums: continue
            key = (f['id'], k)
            if key not in rules: bad.append(f"{f['id']} row {k}: no rule ({' '.join(str(a) for a, _ in nums)})"); continue
            used.add(key)
            rule = rules[key][0]
            if rule == 'none': unruled.append(f"{f['id']} row {k}: {rules[key][1] or 'NO REASON GIVEN'}"); continue
            if rule.startswith('lit ') and len(rule.split()) - 1 != len(nums):
                bad.append(f"{f['id']} row {k}: {len(nums)} numbers, the rule lists {len(rule.split()) - 1}"); continue
            for n, (got, mark) in enumerate(nums, start=1):
                try: want = expect(k, n)
                except Exception as e: bad.append(f"{f['id']} row {k}: rule {rule!r} fails: {e}"); break
                checked += 1
                where = f"{f['id']} ({f['col']}) row {k} number {n}: printed {got}"
                if mark is None and got != want: bad.append(f'{where}, the rule gives {want}: misread, or a misprint to mark')
                elif mark is not None and mark != want: bad.append(f'{where}, marked {mark}, the rule gives {want}')
                elif mark is not None and got == want: bad.append(f'{where} is right but carries a mark')
                elif mark is not None: marks.append(f'{where}, marked {mark}')
    bad += [f'{i} row {k}: a rule for a row that has no numbers' for i, k in rules if (i, k) not in used]
    for title, items in (('misprints marked', marks), ('rows without a rule', unruled), ('PROBLEMS', bad)):
        if items: print(f'{title}: {len(items)}\n  ' + '\n  '.join(items))
    print(f'{checked} numbers checked, {len(marks)} marked misprints, {len(bad)} problems')
    sys.exit(1 if bad else 0)


main()
