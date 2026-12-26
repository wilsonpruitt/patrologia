import json,sys
# print OCR text of a sheet in reading order: each gutter half, lines = words clustered by y
copy,odd=sys.argv[1],int(sys.argv[2])
d=json.load(open(f'/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5/sweep-data/ocr/{copy}/c{odd:04d}.json'))
for half in (0,1):
    ws=sorted([w for w in d['words'] if w['h']==half],key=lambda w:w['y']+w['ht']/2)
    lines=[];cur=[]
    for w in ws:
        c=w['y']+w['ht']/2
        if cur and abs(c-sum(x['y']+x['ht']/2 for x in cur)/len(cur))>14: lines.append(cur);cur=[]
        cur.append(w)
    if cur: lines.append(cur)
    print(f'--- half {half}')
    for l in lines:
        l=sorted(l,key=lambda x:x['x']); print(f"{int(l[0]['y']):5d} x{l[0]['x']:4d} "+' '.join(w['t'] for w in l))
