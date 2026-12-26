import re,html,collections,sys
sys.path.insert(0,'.')
ROOT='/Users/wilsonpruitt/patrologia/'
def fold(s):
    import unicodedata
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); return re.sub(r'[^a-z]','',s).replace('ae','e').replace('oe','e')
def rom(s):
    v={'I':1,'V':5,'X':10,'L':50,'C':100}; t=0
    for i,c in enumerate(s):
        n=v[c]; t+= -n if i+1<len(s) and v[s[i+1]]>n else n
    return t
PS=collections.defaultdict(list)
for l in open(ROOT+'sources/vulgate/clementine-flat.txt',encoding='utf-8'):
    ref,txt=l.rstrip('\n').split('\t',1)
    m=re.match(r'Ps (\d+):(\d+)',ref)
    if m: PS[int(m.group(1))].append((int(m.group(2)),[fold(x) for x in txt.split() if fold(x)],txt))
t=open(ROOT+'raw/scans/victorine-c3/sweep-data/patched.xml',encoding='utf-8').read()
parts=re.split(r'(?=<div1>)',t[t.index('<body'):])
rows=[]
for d in parts:
    h=re.search(r'<head>(.*?)</head>',d,re.S)
    if not h: continue
    head=h.group(1).strip(); m=re.search(r'PSALMUM ([IVXLC]+)',head)
    cols=re.findall(r'<pb n="(\d+[A-D]?)"/>',d)
    c0=cols[0] if cols else '?'
    if not m: rows.append((head,c0,'-','', '', '')); continue
    n=rom(m.group(1))
    # italic lemma paragraph openers: <p> ... <hi>text</hi>
    lem=[]
    for pm in re.finditer(r'<p>\s*(?:<pb n="[^"]*"/>\s*)?<hi>(.*?)</hi>',d,re.S):
        lem.append(html.unescape(re.sub(r'<[^>]+>',' ',pm.group(1))))
    seen=[]
    for L in lem:
        q=[fold(x) for x in L.split() if fold(x)]
        if len(q)<2: continue
        best=(0,None)
        for ps in (n,):
            for v,w,txt in PS.get(ps,[]):
                s=sum(1 for x in q if x in w)/max(1,len(q))
                if s>best[0]: best=(s,(ps,v,txt))
        seen.append((L.split(),best))
    first=seen[0] if seen else None
    cover=[f"{b[1][0]}:{b[1][1]}({b[0]:.2f})" for L,b in seen if b[1] and b[0]>=0.6]
    rows.append((head,c0,str(n),' '.join(first[0][:12]) if first else '', ' '.join(sorted(set(cover),key=lambda x:int(x.split(':')[1].split('(')[0]))), str(len(seen))))
with open('CENSUS-VERSES.tsv','w') as o:
    o.write('head\tfirst_col\tpsalm_by_numeral\tlemma_in_its_own_wording(first 12 words)\tverses_matched(psalm:verse(share of lemma words in Clementine verse))\tn_lemma_paragraphs\n')
    for r in rows: o.write('\t'.join(r)+'\n')
for r in rows: print(r[0][:42],r[1],r[2],'|',r[3][:50],'|',r[4][:70])
