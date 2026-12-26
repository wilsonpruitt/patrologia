# D2: candidate proper names from the patched slice: forms, counts, columns, and glosses (interpretatur / dicitur / id est ...) verbatim.
import re,html,json,collections,sys,unicodedata
SD='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d3/sweep-data/'
s=open(SD+'patched.xml').read()
b=s[s.index('<body'):]
def fold(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    w=w.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); w=re.sub(r'[^a-z]','',w); return w.replace('ae','e').replace('oe','e')
toks=[]; col='0469C'
for part in re.split(r'(<pb n="[^"]*"/>|</p>|</head>|</item>|<p>|<head[^>]*>|<note>.*?</note>)',b,flags=re.S):
    m=re.fullmatch(r'<pb n="([^"]*)"/>',part)
    if m: col=m.group(1); continue
    if part.startswith('<note>'): continue
    if re.fullmatch(r'</p>|</head>|</item>|<p>|<head[^>]*>',part): toks.append(('¶',col)); continue
    txt=html.unescape(re.sub(r'<[^>]+>',' ',part))
    for w in txt.split(): toks.append((w,col))
json.dump(toks,open(SD+'toks.json','w'))
low=collections.Counter(); cap=collections.Counter(); mid=collections.Counter()
prev='¶'
for w,c in toks:
    if w=='¶': prev='¶'; continue
    core=re.sub(r'^[\W_]+|[\W_]+$','',w)
    if core:
        if core[0].isupper(): 
            if not re.fullmatch(r'[IVXLCDM]+',core): cap[core]+=1
        else: low[fold(core)]+=1
    prev=w
print(len(toks),len(cap))
json.dump({'low':low,'cap':cap},open(SD+'capw2.json','w'))
