import json,statistics,re,sys,os
S='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d0/sweep-data/ocr/'
def lines(copy,odd):
    d=json.load(open(f'{S}{copy}/c{odd:04d}.json')); out=[]
    for half in (0,1):
        ws=sorted([w for w in d['words'] if w['h']==half],key=lambda w:w['y']+w['ht']/2)
        L=[]
        for w in ws:
            yc=w['y']+w['ht']/2
            if L and abs(yc-L[-1]['y'])<=16: L[-1]['w'].append(w); L[-1]['y']=(L[-1]['y']*(len(L[-1]['w'])-1)+yc)/len(L[-1]['w'])
            else: L.append({'y':yc,'w':[w]})
        for l in L:
            l['w'].sort(key=lambda w:w['x']); l['t']=' '.join(w['t'] for w in l['w']); l['x']=l['w'][0]['x']
        out.append(L)
    return out,d['W'],d['H']
if __name__=='__main__':
    odd=int(sys.argv[1]); copy=sys.argv[2] if len(sys.argv)>2 else 'a54'
    L,W,H=lines(copy,odd)
    for h in (0,1):
        print('HALF',h)
        prev=None
        for l in L[h]:
            gap=(l['y']-prev) if prev else 0; prev=l['y']
            print(int(l['y']),int(gap),l['t'][:90])
