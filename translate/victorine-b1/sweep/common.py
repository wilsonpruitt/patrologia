import re,json,glob,html,unicodedata,os
ROOT='/Users/wilsonpruitt/patrologia/'
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-b1/sweep-data/'
WORKS={'11533':196,'11074':176,'11071':176,'11077':176,'11060':175,'11538':196,'11540':196,'11541':196,'11090':176}
COPIES={196:['pl196-s262','pl196-u0196','pl196-g104','pl196-cur'],175:['pl175-g135','pl175-g37'],176:['pl176-u0176','pl176-g05','pl176-u176']}
def fold(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('æ','ae').replace('œ','oe').replace('ǽ','ae').replace('j','i').replace('v','u').replace('ę','e')
    s=re.sub(r'[^a-z0-9]','',s)
    return s.replace('ae','e').replace('oe','e')
def conf(s):
    s=s.replace('c','e').replace('rn','m').replace('ii','u').replace('l','t').replace('i','t').replace('h','b').replace('n','u').replace('o','e').replace('s','f')
    return s
def tei_tokens(idno,patched=None):
    t=open(ROOT+f'sources/pl/tei/{idno}.xml',encoding='utf-8').read() if patched is None else patched
    b=t[t.index('<body'):]
    toks=[]; col=None; 
    parts=re.split(r'(<pb n="[^"]*"/>)',b)
    for p in parts:
        m=re.fullmatch(r'<pb n="(\d+)([A-D]?)"/>',p)
        if m:
            col=m.group(1)+m.group(2); continue
        txt=html.unescape(re.sub(r'<[^>]+>',' ',p))
        for w in txt.split():
            toks.append({'t':w,'col':col})
    first=next(k['col'] for k in toks if k['col'])
    for k in toks:
        if not k['col']: k['col']=first
        c=int(re.match(r'\d+',k['col']).group()); k['page']=c if c%2 else c-1
    return toks
