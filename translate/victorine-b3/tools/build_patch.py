import json,re,sys
sys.path.insert(0,'.')
from locate import raw,turns,locate,ROOT
loc=locate()
cur=raw
patches=[]
def apply(find,repl,col,why):
    global cur
    assert cur.count(find)==1,(col,find[:60],cur.count(find))
    cur=cur.replace(find,repl); patches.append(dict(work="11084 Hugh, De vanitate mundi (PL 176)",col=col,find=find,replace=repl,why=why))
TITLE_WHY="PLATE p703 (b54 1854; u0176, g05 agree): full-width title DE VANITATE MUNDI / ET / RERUM TRANSEUNTIUM USU / LIBRI QUATUOR, then an italic argument naming the speakers' letters D and I, stand above LIBER PRIMUS; the TEI has only the book head. The title is the section head (without a plain head before the first ## the page builder drops everything above it). Argument transcribed from b54 (docens, interrogans) with the printed gaps kept as printed: b54 prints a gap between D and I; all four copies print sianatos (broken g) for signatos - see FLAGS-S10.tsv."
apply("<head>LIBER PRIMUS</head>",
 "<head>DE VANITATE MUNDI ET RERUM TRANSEUNTIUM USU LIBRI QUATUOR,</head>\n<p><hi>In quorum duobus collocutores signatos inveni singulis litteris D I, quibus docens et interrogans satis indicantur intelligendi.</hi></p>\n        <head>LIBER PRIMUS</head>","0703",TITLE_WHY)
# the two I. label heads
for m in list(re.finditer(r'<div3 moved_from_p="true">\s*<head>I\.</head>\s*<p>\s*',cur)):
    pass
div=[m for m in re.finditer(r'<div3 moved_from_p="true">\s*<head>I\.</head>\s*<p>\s*(\S+\s+\S+\s+\S+)',cur)]
assert len(div)==2
DIVWHY="PLATE (b54): this I. is the speaker label of a turn (%s), set in the line like every other D./I.; the TEI made it a section head (div3/head), which would print I. as a heading and split the dialogue. Label and text kept, only the markup changed; paragraph opened for the turn."
for m,(col,bk) in zip(div,(("0704","I, Vere nunc fateor"),("0717","II, Quomodo intrabimus"))):
    pass
# Do both: replace div3 open, then close later
def fix_div(idx,col,desc):
    global cur
    ms=list(re.finditer(r'<div3 moved_from_p="true">\s*<head>I\.</head>\s*<p>\s*',cur))
    m=ms[0]
    find=m.group(0)+re.match(r'\S+\s+\S+',cur[m.end():]).group(0)
    # include enough to be unique
    apply(find,"<p>\nI. "+find[len(m.group(0)):],col,DIVWHY%desc)
    # close tag: first '</p>\n        </div3>' after
    j=cur.index('</div3>',cur.index('I. '+find[len(m.group(0)):]))
    pre=cur[max(0,j-300):j+7]
    mm=re.search(r'(\S[^<]{0,60}</p>\s*</div3>)\s*$',pre)
    f2=mm.group(1); 
    apply(f2,f2.replace('</div3>','').rstrip(),col,"PLATE: closes the paragraph of the turn whose I. label was a div3 head (see previous patch); </div3> removed with its opening tag.")
fix_div(0,"0704","Book I, I. Vere nunc fateor")
fix_div(1,"0717","Book II, I. Quomodo intrabimus")
json.dump(patches,open('stage1.json','w'),indent=1)
open('cur1.xml','w').write(cur)
print(len(patches))

# ---- turn paragraph splits
loc2=locate(cur)
assert len(loc2)==171
# new turn 8 and 125 now have label 'I. ' present
splits=[]
for (i,st,kind,en),(col,lab,fw) in zip(loc2,turns):
    if kind!='label' and i!=165 : print('no-label turn',i,kind)
    if kind!='label': continue
    splits.append((i,st,col,lab))
def pstart(text,st):
    # is label at start of a paragraph? look back past whitespace/pb tags
    k=st; 
    while True:
        m=re.search(r'(?:\s+|<pb[^>]*/>)$',text[:k])
        if not m: break
        k=m.start()
    return text[:k].endswith('>') and re.search(r'<p(?:\s[^>]*)?>$',text[:k]) is not None, k
SPW="PLATE (b54, %s): turn %d opens with the label %s. printed in the line; the TEI runs it on inside one long paragraph. Paragraph break before the label so that every turn is its own paragraph (words unchanged, markup only)."
# apply from the end so offsets of earlier ones stay valid? finds are text-based, order irrelevant.
n=0
for (i,st,col,lab) in splits:
    cur_loc=locate(cur)
    st=[x for x in cur_loc if x[0]==i][0][1]
    atstart,k=pstart(cur,st)
    if atstart: continue
    # break position = k' : before preceding pb tags directly adjacent to the label
    k2=st
    while True:
        m=re.search(r'(?:<pb[^>]*/>\s*)$',cur[:k2])
        if not m: break
        k2=m.start()
    # whitespace before k2
    w=k2
    while w>0 and cur[w-1] in ' \t\n': w-=1
    L=20
    while True:
        a=max(0,w-L); b=min(len(cur),st+len(lab)+3+25)
        find=cur[a:b]
        if cur.count(find)==1: break
        L+=20
    rel=w-a
    repl=find[:rel]+"</p>\n<p>"+find[k2-a:] if True else None
    # keep whitespace between w and k2 out (collapse)
    apply(find,repl,col,SPW%(col,i,lab)); n+=1
print('splits',n)
json.dump(patches,open('stage2.json','w'),indent=1)
open('cur2.xml','w').write(cur)

apply("situs loco rum, quae","situs locorum, quae","0719A","PLATE p719 (b54 1854; u0176, g05, u176 all print locorum): one word. b54 sets a small kerning gap in locorum (checked at 300 dpi: letters o-r-u-m run on, no hyphen, no line end); the TEI split it into loco rum. Space removed; no letter changed.")
note="Corrections to the Corpus Corporum TEI for 11084 (Hugh, De vanitate mundi, PL 176), applied by chunk-work.mjs BEFORE the transform. 2026-12-25 Victorine tier B third-run setup (translate/victorine-b3/SETUP.md): (1) title block from the plate (b54), (2) the two I. speaker labels that the TEI made div3 heads put back in the line, (3) a paragraph break before every speaker label (D., I., A., R.) so each turn is its own paragraph (words untouched, text identity verified by script), (4) one split word. The TEI follows the 1854 Petit-Montrouge printing; reprint-only variants (sentiatur, quando, ab iis, exilium, ...) are NOT patched: see translate/victorine-b3/FLAGS.tsv. Where b54 itself prints a fault (Adhucconvertere, the double D. at 0717) the Migne reading stays."
json.dump(dict(note=note,patches=patches),open('/Users/wilsonpruitt/patrologia/data/tei-patches/11084.json','w'),indent=4,ensure_ascii=False)
print(len(patches),'patches written')
