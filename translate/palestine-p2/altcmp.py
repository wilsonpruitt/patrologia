# line-end damage, our copy vs the second copy, even pages: share of last words that are no known form -> ALT-COMPARE.tsv
import re,glob,unicodedata as ud,collections,csv
K='raw/kraken/antiochus-pandectes/ruled/p-%04d.txt'; A='raw/kraken/antiochus-alt/text/p-%04d.txt'
b=lambda w:''.join(c for c in ud.normalize('NFD',w.lower()) if 'α'<=c<='ω').replace('ς','σ')
lex=set()
for f in glob.glob('src/greek/*/*.md'): lex|={b(w) for w in open(f).read().split()}
I=collections.Counter()
for p in range(720,935):
    for l in open(K%p): I.update(b(w) for w in l.split()[1:-1])
lex|={w for w,n in I.items() if n>2}
def miss(f):
    e=n=0
    for l in open(f):
        w=l.split()
        if len(w)>=5 and re.search('[α-ω]',l) and not w[-1].endswith('-') and b(w[-1]): n+=1; e+=b(w[-1]) not in lex
    return e/max(n,1),n
out=[]
for r in csv.DictReader(open('translate/palestine-p2/ALT-PAGES.tsv'),delimiter='\t'):
    p=int(r['pdf_page'])
    if p%2 or r['alt_pdf_page']=='LACKING': continue
    o,n=miss(K%p); a,m=miss(A%int(r['alt_pdf_page'])); out.append((p,int(r['alt_pdf_page']),o,a,n,m))
with open('translate/palestine-p2/ALT-COMPARE.tsv','w') as f:
    f.write('pdf_page\talt_page\tours_bad_ends\tsecond_bad_ends\tours_lines\tsecond_lines\n')
    for x in out: f.write('%d\t%d\t%.2f\t%.2f\t%d\t%d\n'%x)
g=lambda k:sum(x[k] for x in out)/len(out)
print('mean ours %.3f second %.3f'%(g(2),g(3)))
print('second better by .15+:',[x[0] for x in out if x[2]-x[3]>=.15]); print('ours better by .15+:',[x[0] for x in out if x[3]-x[2]>=.15])
print('bad in both (>.3):',[x[0] for x in out if min(x[2],x[3])>.3]); print('line mismatch',[(x[0],x[4],x[5]) for x in out if abs(x[4]-x[5])>12])
