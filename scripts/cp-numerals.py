#!/usr/bin/env python3
"""Computus (maximus-computus) only: undo kt-rules where it touched a Greek NUMERAL (numerals are data here).

kt-rules' glyph rule turns a word-final ´ ′ ’ ' ` ΄ into the elision mark ᾿ -- right for καθ᾿ κατ᾿ δι᾿, wrong for a
numeral (τπδ´ = 384 became τπδ᾿). A token is a numeral when its bare letters, read in order, form a well-formed
Greek numeral: optional thousands sign (͵ or ,) + at most one hundreds letter + one tens + one units, descending
(καθ, κατ, δι, παρ fail this test, so elisions are never touched). Such a token, followed in the RAW Kraken by a
prime-like mark, gets the numeral sign ʹ; any accent/lexical change kt-rules made to it is reverted to the raw form.
Every change is appended to ruled/CHANGES.tsv with rule 'numeral'. Run after kt-rules.py, before kt-witness.py.
A ONE-letter token + prime (δ´, τ´) is ambiguous (δ᾿ = δέ elided, or δʹ = 4): never decided here; it goes to
ruled/NUMERAL-DOUBTS.tsv, which is appended to checked/DOUBTS.tsv after kt-witness so the translator settles it.
"""
import os, re, sys, unicodedata as ud
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
K = os.path.join(ROOT, 'raw/kraken/maximus-computus')
H, T, U = 'ρστυφχψωϡ', 'ικλμνξοπϙϟ', 'αβγδεϛϚζηθ'
PRIMES = '´′’\'`΄ʹ᾿'

def bare(t):
    return ''.join(c for c in ud.normalize('NFD', t.lower()) if not ud.combining(c))

def is_numeral(tok):
    b = bare(tok).strip(PRIMES + '.,;·:)(]')
    b = b.lstrip('͵,')
    if not b or len(b) > 4: return False
    m = re.fullmatch(f'([{H}])?([{T}])?([{U}])?', b)
    return bool(m and any(m.groups()))

def main():
    rows, amb = [], []
    for f in sorted(os.listdir(os.path.join(K, 'text'))):
        if not f.endswith('.txt'): continue
        raw = open(os.path.join(K, 'text', f)).read().split('\n')
        ruledp = os.path.join(K, 'ruled', f)
        ruled = open(ruledp).read().split('\n')
        out = []
        for i, (rl, ul) in enumerate(zip(raw, ruled), 1):
            rt, ut = rl.split(' '), ul.split(' ')
            if len(rt) != len(ut): out.append(ul); continue
            new = []
            for r, u in zip(rt, ut):
                core = r.rstrip('.,;·:')
                tail = r[len(core):]
                letters = core.rstrip(PRIMES)
                if core and core[-1] in PRIMES and is_numeral(core) and bare(letters) == letters.lower() and len(letters) == 1 and core[-1] != 'ʹ':
                    amb.append((f[:-4], i, u, letters + 'ʹ', 'numeral?', f'one letter + prime: elision ({u}) or the numeral {letters}ʹ? decide by the sense and the Latin'))
                elif core and core[-1] in PRIMES and is_numeral(core) and bare(letters) == letters.lower():
                    fixed = core.rstrip(PRIMES) + 'ʹ' + tail
                    if fixed != u:
                        rows.append((f[:-4], i, u, fixed, 'numeral')); u = fixed
                new.append(u)
            out.append(' '.join(new))
        out += ruled[len(out):]
        open(ruledp, 'w').write('\n'.join(out))
    with open(os.path.join(K, 'ruled', 'CHANGES.tsv'), 'a') as o:
        o.writelines('\t'.join(map(str, r)) + '\n' for r in rows)
    with open(os.path.join(K, 'ruled', 'NUMERAL-DOUBTS.tsv'), 'w') as o:
        o.write('page\tline\tbase\tchecked\tkind\tnote\n'); o.writelines('\t'.join(map(str, r)) + '\n' for r in amb)
    print(len(rows), 'numeral restorations;', len(amb), 'one-letter ambiguities -> ruled/NUMERAL-DOUBTS.tsv')
    for r in rows[:400]: print('\t'.join(map(str, r)))

main()
