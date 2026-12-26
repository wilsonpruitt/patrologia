import json,sys,os,difflib,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from notes_extract import lines
ZONES={ # sheet: [(half,y0,y1)] in a54 pixel y; zones listed from OCR runs and the key list
193:[(0,2290,3130),(1,2295,3100)],195:[(0,2500,3100),(1,2500,3100)],197:[(0,2390,3110),(1,2390,3100)],
199:[(0,2400,3100),(1,2400,3100)],201:[(0,2310,3110),(1,2310,3080)],203:[(0,1400,1620),(1,1400,1620)],
209:[(0,2980,3100),(1,2970,3080)],211:[(0,2640,3090),(1,2640,3090)],213:[(0,2570,3060),(1,2570,3090)],
215:[(0,1170,1300),(1,1170,1270)],227:[(0,2840,3080),(1,2845,3080)],229:[(0,2990,3090),(1,2990,3090)],
231:[(0,2930,3070),(1,2930,3070)],233:[(0,2810,3080),(1,2810,3080)],235:[(0,2440,3080),(1,2460,3080)],
237:[(0,3035,3100),(1,3035,3100)],239:[(0,985,1080),(1,985,1080)],269:[(0,3000,3095),(1,3000,3095)]}
def getz(copy,odd,zones=None):
    L,W,H=lines(copy,odd); out=[]
    for h,y0,y1 in ZONES[odd]:
        out.append((h,[l for l in L[h] if y0<=l['y']<=y1]))
    return out
if __name__=='__main__':
    odd=int(sys.argv[1]); copy=sys.argv[2]
    for h,ls in getz(copy,odd):
        print('HALF',h,len(ls))
        for l in ls: print(int(l['y']),l['t'])
