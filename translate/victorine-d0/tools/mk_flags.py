# FLAGS from sweep-data/flags.tsv by the C5 noise rules R1,R2,R4,R5,R7,R8 (R3,R6 too); the "nonword(plate OCR agrees)" rows go to NAMES-RARE (not flags)
import sys,csv,json,re,collections,os
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/sweep')
from common import *
VOC=json.load(open(S+'vocab.json')); VOC={k:v for k,v in VOC.items() if v>=3}
rows=list(csv.DictReader(open(S+'flags.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
drop=collections.Counter(); out=[]; rare=[]
cnt=collections.Counter(r['type'] for r in rows)
for r in rows:
    t=r['type']; tei,b,u=r['tei'],r['a54'],r['g79']; bk,uk,tk=fold(b),fold(u),fold(tei); rule=None
    if t.startswith('a54-differs') or t=='negative':
        if (tk in ('cap','pars') or re.fullmatch(r'[IVXLC]+[).,]*',tei)) and t!='negative': rule='R1 head/numeral'
        if not rule and b not in ('(absent)','=') and bk and bk not in VOC and (u=='=' or uk==tk or uk not in VOC or u=='(absent)'): rule='R2 plate OCR non-word, reprint no real alternative'
        if not rule and b=='(absent)' and (u=='=' or uk==tk): rule='R3 plate OCR missed word, reprint agrees'
        if not rule and b not in ('(absent)','=') and bk and len(bk)<=2 and tk!=bk and tk.startswith(bk[:1]) and u=='=': rule='R4 one/two-letter fragment'
        if not rule and b not in ('(absent)','=') and bk and (tk.startswith(bk) or tk.endswith(bk)) and len(bk)<len(tk) and u=='=': rule='R5 prefix/suffix fragment'
    elif t.startswith('g79-differs'):
        if u=='(absent)': rule='R6 reprint OCR missed word, plate agrees'
        elif uk and uk not in VOC: rule='R7 reprint non-word, plate agrees'
        elif uk and (tk.startswith(uk) or tk.endswith(uk)) and len(uk)<len(tk) and len(uk)<=3: rule='R8 reprint short fragment'
    elif t.startswith('nonword(plate OCR agrees)'):
        rare.append(r); continue
    if rule: drop[rule]+=1; continue
    out.append(r)
out.sort(key=lambda r:(int(r['page']),int(r['tokidx'])))
with open('/Users/wilsonpruitt/patrologia/translate/victorine-d0/FLAGS-RAW.tsv','w') as f:
    f.write('id\tcolumn\tsheet\tour_word\ta54_ocr\tg79_ocr\ttype\tcontext\ta54xy\tg79xy\n')
    for i,r in enumerate(out,1): f.write('\t'.join([f'F{i:04d}',r['col'],r['page'],r['tei'],r['a54'],r['g79'],r['type'],r['ctx'],r['a54xy'],r['g79xy']])+'\n')
print(len(rows),cnt,'\n',drop,'\nkept',len(out),'rare',len(rare))
