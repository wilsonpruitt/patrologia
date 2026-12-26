import sys,os,re,json,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/sweep')
from notes_zones import *
from common import fold,S
VOC=json.load(open(S+'vocab.json'))
def sim(a,b): return difflib.SequenceMatcher(None,a,b).ratio()
def g79_zone(odd,h,first,last):
    L,W,H=lines('g79',odd); ls=L[h]
    def best(txt,lo=0):
        bi=None;bs=0
        for i,l in enumerate(ls[lo:],lo):
            s=sim(fold(l['t'])[:25],fold(txt)[:25])
            if s>bs: bs,bi=s,i
        return bi,bs
    i0,s0=best(first); i1,s1=best(last,i0 or 0)
    if i0 is None or i1 is None or i1<i0: return [],0
    return ls[i0:i1+1],min(s0,s1)
def joinlines(texts):
    out=[]
    for t in texts:
        t=t.strip()
        if out and out[-1].endswith('-') and t and t[0].islower(): out[-1]=out[-1][:-1]+t
        else: out.append(t)
    return out
def tok(s): return s.split()
if __name__=='__main__':
    res={}
    for odd in sorted(ZONES):
        za=getz('a54',odd)
        for h,ls in za:
            a_lines=[l['t'] for l in ls]
            gl,sc=g79_zone(odd,h,a_lines[0],a_lines[-1])
            g_lines=[l['t'] for l in gl]
            res[f'{odd}:{h}']=dict(a=a_lines,g=g_lines,score=sc)
            print(odd,h,len(a_lines),len(g_lines),round(sc,2),file=sys.stderr)
    json.dump(res,open('/private/tmp/claude-501/s/826141793762/scratchpad/d0-setup/notes_zones.json','w'))
