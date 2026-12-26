# D2: NUMBERS-raw.tsv from the patched slice: every number word (cardinal, ordinal, multiplicative, symbolic), column, 7 words before / 9 after, the unit that follows.
import re,json,unicodedata,collections
SD='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d2/sweep-data/'; F='/Users/wilsonpruitt/patrologia/translate/victorine-d2/'
toks=json.load(open(SD+'toks.json')); ws=[t[0] for t in toks]
def fold(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    w=w.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); return re.sub(r'[^a-z]','',w)
CARD=r'duo|duae|duorum|duarum|duobus|duabus|tres|tria|trium|tribus|quatuor|quattuor|quinque|sex|septem|octo|novem|decem|undecim|duodecim|tredecim|quatuordecim|quindecim|sedecim|sexdecim|septendecim|octodecim|novemdecim|undeviginti|viginti|triginta|quadraginta|quinquaginta|sexaginta|septuaginta|octoginta|nonaginta|centum|ducenti|trecenti|quadringenti|quingenti|sexcenti|septingenti|octingenti|nongenti|mille|millia|milia|unus|una|unum|unius|uni|uno|unam|unos|unas'
ORD=r'primus|prima|primum|primi|primae|secundus|secunda|secundi|secundae|tertius|tertia|tertium|tertii|tertio|quartus|quarta|quartum|quarti|quintus|quinta|quintum|sextus|sexta|sextum|septimus|septima|septimum|septimo|octavus|octava|octavum|nonus|nona|nonum|decimus|decima|decimum|undecimus|duodecimus|duodecima|centesimus|centesima|vicesimus|tricesimus'
MULT=r'bis|ter|quater|quinquies|sexies|septies|octies|decies|centuplum|centuplus|duplex|duplicem|duplici|duplicia|duplicis|triplex|triplicem|triplici|triplicis|quadruplex|quadruplum|quadruplicem|septuplex|septuplum|binarius|binarium|binario|ternarius|ternarium|ternario|quaternarius|quaternarium|quinarius|quinarium|quinario|senarius|senarium|senario|septenarius|septenarium|septenario|octonarius|octonarium|octonario|novenarius|novenarium|novenario|denarius|denarium|denario|denarii|undenarius|undenarium|duodenarius|septeni|septena|septenae|septenis|duodeni|duodena|bina|bini|terna|terni|quaterna|quaterni|quina|quini|dena|deni'
rx=re.compile('^(?:'+CARD+'|'+ORD+'|'+MULT+')$')
cls=lambda f:'multiplicative/symbolic' if re.match('^(?:'+MULT+')$',f) else ('ordinal' if re.match('^(?:'+ORD+')$',f) else ('one (unus)' if re.match(r'^un',f) and f not in('undecim','undeviginti') else 'cardinal'))
rows=[]
for i,(w,c) in enumerate(toks):
    if w=='¶': continue
    f=fold(w)
    if rx.match(f):
        a=' '.join(x for x in ws[max(0,i-7):i] if x!='¶'); b=' '.join(x for x in ws[i+1:i+10] if x!='¶')
        unit=' '.join(x for x in ws[i+1:i+3] if x!='¶')
        rows.append((c,w.strip('.,;:()'),cls(f),unit,a+' [['+w+']] '+b))
with open(F+'NUMBERS-raw.tsv','w') as o:
    o.write('column\tword as printed in our file\tclass\tunit (next two words)\tcontext\n')
    for r in rows: o.write('\t'.join(r)+'\n')
print(len(rows),collections.Counter(r[2] for r in rows))
