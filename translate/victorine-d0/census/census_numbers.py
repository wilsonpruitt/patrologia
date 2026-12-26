import re,collections,sys,json
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/census')
from lib import *
from qlib import tokens
R='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d0/sweep-data/ocr/'
T=[t for t in tokens() if t['k']=='w']
NUM=r'^(?:unus|una|unum|uno|unius|duo|duae|duos|duobus|duorum|tres|tria|trium|tribus|quatuor|quattuor|quinque|sex|septem|octo|novem|decem|undecim|duodecim|tredecim|quatuordecim|quindecim|sedecim|decem|viginti|triginta|quadraginta|quinquaginta|sexaginta|septuaginta|octoginta|nonaginta|centum|centesim\w*|ducent\w*|trecent\w*|quadringent\w*|quingent\w*|sescent\w*|septingent\w*|octingent\w*|nongent\w*|mille|millia|milibus|millibus|bis|ter|quater|decies|vicies|primus|prima|primum|primo|primi|secundus|secundo|secundum|tertius|tertio|tertium|quartus|quarto|quartum|quintus|quinto|sextus|sexto|septimus|septimo|octavus|octavo|nonus|nono|decimus|decimo|undecimus|duodecimus|\w*esim[ouia]\w*|vigesim\w*|trigesim\w*|quadragesim\w*|quinquagesim\w*|sexagesim\w*|septuagesim\w*|octogesim\w*|nonagesim\w*|\w+decim)$'
UNITS=re.compile(r'^(ann|mens|dies|diebus|die|hor|cubit|stadi|pass|milli|talent|libr|capit|reg|imperat|episcop|pap|vir|homin|navi|equit|pedit|legion|cohort|ordin|gener|special|sens|part|tribu|element|decad|aetat|etat|saecul|seculi|successi|diacon|apostol|propheta|sacerdot)')
rows=[]
for i,t in enumerate(T):
    w=re.sub(r'^[^\w]+|[^\w]+$','',t['w']); lw=w.lower()
    kind=None
    if re.fullmatch(r'\d+(?:[,.]\d+)?',w): kind='arabic'
    elif re.fullmatch(r'[IVXLCDM]{2,}|[IVXLCDM]',w) and w not in ('I','V','X','L','C','D','M') or (w in('V','X','L') ): kind='roman'
    elif re.fullmatch(r'[ivxlcdm]{2,}',w) and fold(w) in ():kind=None
    elif re.match(NUM,lw) and lw not in ('primus','prima','primum','primo','primi','secundus','secundo','secundum','tertius','tertio','tertium','quartus','quarto','quartum','quintus','quinto','sextus','sexto','septimus','septimo','octavus','octavo','nonus','nono','decimus','decimo','bis','ter','una','unus','uno','unum','unius','duo') : kind='word'
    elif lw in ('duo','duae','duos','duobus','duorum','unus','una','unum','uno','bis','ter'): kind='word'
    if not kind: continue
    nxt=[re.sub(r'\W','',x['w']).lower() for x in T[i+1:i+4]]
    unit=next((x for x in nxt if UNITS.match(x)),'')
    ctx=' '.join(x['w'] for x in T[max(0,i-5):i+5])
    rows.append((t['ch'],t['col'],kind,w,unit,ctx))
# OCR presence
ocr={}
def toks(c,s):
    k=(c,s)
    if k not in ocr:
        try: d=json.load(open(f'{R}{c}/c{s:04d}.json')); ocr[k]=set(fold(re.sub(r'\W','',x['t'])) for x in d['words'])|set(re.sub(r'\W','',x['t']) for x in d['words'])
        except Exception: ocr[k]=set()
    return ocr[k]
with open(F+'../NUMBERS.tsv','w') as o:
    o.write('chunk\tcol\tkind\tnumber\tunit_after\tcontext\tOCR_a54\tOCR_g79\tchecked_on_print\n')
    for ch,col,kind,w,unit,ctx in rows:
        n=int(col[:4]); s=n if n%2 else n-1
        key=w if kind in('arabic','roman') else fold(w)
        a=key in toks('a54',s); g=key in toks('g79',s)
        chk='OCR a54+g79 agree' if a and g else ('a54 only' if a else ('g79 only' if g else 'NEITHER OCR read it: to eye'))
        o.write('\t'.join([ch,col,kind,w,unit,ctx,'y' if a else 'n','y' if g else 'n',chk])+'\n')
c=collections.Counter(r[2] for r in rows); print(len(rows),c)
