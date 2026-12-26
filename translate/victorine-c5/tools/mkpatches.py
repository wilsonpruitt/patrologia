# builds data/tei-patches/11082.json from the ORIGINAL TEI (sources/pl/tei/11082.xml) and writes sweep-data/patched.xml.
# Every patch: find (matches once), replace, why. Add new entries to EXTRA (hand patches) below; tables are rebuilt by rebuild_tables.py.
import json,sys,re
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-c5/tools')
from rebuild_tables import *
ORIG=open(ROOT+'sources/pl/tei/11082.xml',encoding='utf-8').read()
P=[]
def add(col,find,replace,why):
    assert ORIG.count(find)==1,('find not unique/absent',col,find[:70],ORIG.count(find))
    P.append(dict(work='11082 Hugh of St Victor, De sacramentis Christianae fidei (PL 176.173-618B)',col=col,find=find,replace=replace,why=why))
# 1 title + first anchor
add('0173','<div1>\n        <head>PROLOGUS</head>\n<div2>\n          <head>PRAEFATIUNCULA.</head>',
 '<div1>\n<head>DE SACRAMENTIS CHRISTIANAE FIDEI.</head>\n<p><pb n="0173"/></p>\n</div1>\n\n<div1>\n<div2>\n          <head>PRAEFATIUNCULA.</head>',
 'PLATE b54 sheet 173: below the end of the preceding work (Summa sententiarum) and a heavy rule stands the full-width title DE SACRAMENTIS CHRISTIANAE FIDEI. (large caps), a short rule, then PRAEFATIUNCULA. The TEI had no title; its first head PROLOGUS is printed nowhere (the Prologue of Book I is the one at col 183). Title = plain head of a section of its own; anchor 0173 stands once, at the top (the two later bare 0173 are the same column).')
add('0173',' <hi>Hoc opere contenta</hi>' if False else '<head>HOC OPERE CONTENTA.</head>\n\n<pb n="0173"/>\n<list>','<head>HOC OPERE CONTENTA.</head>\n\n<list>','second 0173 removed: col 173 is one column; the first anchor now stands at the title (plate sheet 173).')
# 2 punctuation of the preface
add('0173','propositum habens, passim transcribenda','propositum habens), passim transcribenda','PLATE b54 173 (enlarged): the parenthesis opened at (utpote is closed after habens: habens), passim. TEI lacked the closing bracket.')
# 3 table of the Prologue
i=ORIG.find('<head>TABULA PROLOGI.'); j=ORIG.find('</div2>',i)
reg=ORIG[ORIG.find('</head>',i)+7:j]
newreg='''
<p>
<list>
<item>CAP. I. Quae sint discenda a principio.</item>
<item>CAP. II. Quae sit materia divinarum Scripturarum.</item>
<item>CAP. III. Quoniam divina Scriptura per opera
<pb n="0174"/>conditionis descendat ad narranda opera restaurationis.</item>
<item>CAP. IV. Quod tripliciter tractat de materia sua
eloquium sacrum.</item>
<item>CAP. V. Quod in sacro eloquio non solae voces sed
et res significare habent.</item>
</list>

<pb n="0175A"/>
<list>
<item>CAP. VI. Quomodo omnes artes subserviunt divinae
sapientiae.</item>
<item>CAP. VII. De numero librorum sacri eloquii.</item>
</list>
</p>
        '''
add('0173',reg,newreg,'TABLE of the Prologue restored as the plate has it (sheet 173, lower part; 175 top): left column 173: CAP. I, II, and the first line of III; right column 174 opens with the end of III ("conditionis descendat ad narranda opera restaurationis"), then IV, V; 175A: VI, VII. In our file the first line of III was lifted out in front of the list (before CAP. I) and its end left as a headless item. Stray duplicate anchor 0173 dropped.')
# 4 the two big tables
for name,s,rep in [('I','<head>TABULA PRIORIS LIBRI.</head>',None),('II','<head>TABULA LIBRI SECUNDI.</head>',{15:'CAPITULA SEXTAE DECIMAE PARTIS.'})]:
    i=ORIG.find(s)+len(s); j=ORIG.find('</div2>',i); region=ORIG[i:j]
    r=[]; W,tail=rebuild(region,r,rep)
    add('0175B' if name=='I' else '0365A',region,'\n'+render(W,tail)+'        ',
     'TABLE of Book %s restored in plate order (rebuild_tables.py). Fault of our file, same everywhere: (1) the first line of an item that straddles two bands is lifted out of the list to the start of its band as bare text, its end left as a headless item after the next anchor (%d items: %s); (2) each head CAPITULA ... PARTIS stood one band too early, in front of the last chapters of the part before it; it now stands before CAP. I of its own part (plate checked: 176A, 365B, 369, 371). %s'%(name,len(r),'; '.join(x.split('"')[1][:22] for x in r),'The head CAPITULA SEXTAE DECIMAE PARTIS. (plate 369, foot of the left column) was missing from our file and is restored. Bare anchor 0365 dropped (0365A is the band). Chapter numerals repeated as the plate prints them (Part 11 XIV twice, Part 16 V five times) are kept.' if name=='II' else ''))
EXTRA=[]
exec(open('/Users/wilsonpruitt/patrologia/translate/victorine-c5/tools/extra_patches.py').read()) if __import__('os').path.exists('/Users/wilsonpruitt/patrologia/translate/victorine-c5/tools/extra_patches.py') else None
if __name__=='__main__':
    x=ORIG
    for p in P:
        assert x.count(p['find'])==1,p['col']
        x=x.replace(p['find'],p['replace'])
    open(ROOT+'raw/scans/victorine-c5/sweep-data/patched.xml','w',encoding='utf-8').write(x)
    json.dump(dict(note='C5 setup 2026-12-26 (Sonnet): structure, tables, plate-checked letters. See translate/victorine-c5/SETUP.md.',patches=P),open(ROOT+'data/tei-patches/11082.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(len(P),'patches')
