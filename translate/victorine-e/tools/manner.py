# MANNER.tsv: per sermon, markers of manner (per 1000 words), to look for a break in address, closing formula, sources, feasts.
import sys,re,json,collections,html
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-e')
from lib import *
t=open(SD+'patched.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
parts=re.split(r'(?=<div1>\s*<head>SERMO )',b)[1:]
M={'charissimi':r'\bchar[iy]ssim|\bcarissim','fratres':r'\bfratres\b|\bfratrum\b|\bfratribus\b','dilectissimi':r'dilectissim','closing':r'Quod nobis praestare dignetur|Quod nobis praestare dignetur|praestare dignetur','id_est':r'\bid est\b','tropolog':r'tropologic|moraliter|allegoric|anagogic','nos_1pl':r'\b(?:diximus|vidimus|dicimus|videamus|attendamus|studeamus|imitemur|habeamus|simus)\b','ego':r'\b(?:ego|mihi|mea)\b','dico':r'\b(?:dico|dixi|dicam|inquam|videtur mihi|arbitror|credo|existimo)\b','Augustinus':r'Augustin','Gregorius':r'Gregori','Hieronymus':r'Hieronym','Ambrosius':r'Ambros','Bernardus':r'Bernard','Isidorus':r'Isidor','Beda':r'\bBed[ae]\b','Philosophus':r'Philosoph|Aristot|Plato|Boeti','Aliter':r'\bAliter\b|\bAlias\b','pluralis':r'\bquaerit\b|\bquaeritur\b|\bobjicit','exemplum':r'\bexemplum\b|\bnarrat\b|\bnarravit\b|\blegitur quod\b','psalm_notes':r'<note>\(Psal'}
rows=[]
for k,p in enumerate(parts,1):
    h=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',re.search(r'<head>(.*?)</head>',p,re.S).group(1))).strip()
    plain=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<note>.*?</note>',' ',p,flags=re.S)))
    w=len(plain.split())
    c={m:len(re.findall(pat,p if m=='psalm_notes' else plain)) for m,pat in M.items()}
    rows.append((k,h,w,c))
with open(F+'MANNER.tsv','w') as o:
    o.write('no\twords\t'+'\t'.join(M)+'\n')
    for k,h,w,c in rows: o.write(f'{k}\t{w}\t'+'\t'.join(str(c[m]) for m in M)+'\n')
# blocks of 10
print('block\twords\t'+'\t'.join(f'{m}/1000' for m in M))
for b0 in range(0,100,10):
    seg=rows[b0:b0+10]; W=sum(x[2] for x in seg)
    print(f'{b0+1}-{b0+10}\t{W}\t'+'\t'.join(f"{1000*sum(x[3][m] for x in seg)/W:.1f}" for m in M))
print('closing formula present in',sum(1 for x in rows if x[3]['closing']),'of',len(rows))
print('sermons WITHOUT closing:',[x[0] for x in rows if not x[3]['closing']])
