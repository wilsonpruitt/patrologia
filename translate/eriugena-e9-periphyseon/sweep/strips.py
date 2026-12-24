import sys, os, json, pickle, math
sys.path.insert(0,'.')
from an2 import PM
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
R=pickle.load(open('work/plan.pkl','rb'))
try: font=ImageFont.load_default(size=28)
except Exception: font=ImageFont.load_default()
def keyname(kind,leaf):
    if kind=='arc':
        n=PM[str(leaf)][2]; return n[1:] if n.startswith('n') else None
    return str(leaf)
def lines_for(geo,kind,ia,ib):
    est,ordn,gids,ext,anch=geo
    o0=max(0,min(len(gids)-1,int(math.floor(est[ia])))); o1=max(0,min(len(gids)-1,int(math.ceil(est[ib]))))
    if o1<o0: o0,o1=o1,o0
    reg=gids[min(len(gids)-1,max(0,int(round((est[ia]+est[ib])/2))))]//1000
    sel=[gids[o] for o in range(o0,o1+1) if gids[o]//1000==reg]
    return reg,sel,ext
def crop(kind,leaf,geo,ia,ib,scale):
    k=keyname(kind,leaf)
    if k is None or kind not in geo: return None
    reg,sel,ext=lines_for(geo[kind],kind,ia,ib)
    ys=[ext[g] for g in sel if g in ext]
    if not ys: return None
    p=f"work/crops/{kind}{k}_{['L','R'][reg]}_n1.png"
    if not os.path.exists(p): return None
    img=Image.open(p).convert('L')
    top=max(0,min(y[0] for y in ys)-18); bot=min(img.height,max(y[1] for y in ys)+18)
    c=img.crop((0,top,img.width,bot))
    if scale!=1: c=c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS)
    return c
def build(R, outdir, only=None):
    os.makedirs(outdir,exist_ok=True)
    strips=[]
    for leaf in sorted(R):
        if only and leaf not in only: continue
        d=R[leaf]; T=d['T']; geo=d['geo']; reasons=d['reasons']
        if 'lyon' not in geo: print('no lyon geo',leaf); continue
        est,ordn,gids,ext,anch=geo['lyon']
        am={i for i,j in anch}
        F=sorted(reasons)
        # runs of lyon ordinals
        want={}
        for i in F:
            e=est[i]
            if i in am: os_=[int(round(e))]
            else: os_=list(range(int(math.floor(e))-1,int(math.ceil(e))+2))
            for o in os_:
                if 0<=o<len(gids): want.setdefault(o,set()).add(i)
        runs=[];cur=[]
        for o in sorted(want):
            if cur and o==cur[-1]+1 and gids[o]//1000==gids[cur[-1]]//1000 and len(cur)<5: cur.append(o)
            else:
                if cur: runs.append(cur)
                cur=[o]
        if cur: runs.append(cur)
        assigned=set()
        for ri,run in enumerate(runs):
            lo,hi=run[0],run[-1]
            fl=[i for i in F if i not in assigned and (lo-0.01<=est[i]<=hi+0.01 or (int(round(est[i])) in run))]
            for i in fl: assigned.add(i)
            idx=[i for i in range(len(T)) if lo-0.5<=est[i]<=hi+0.5]
            if not idx: continue
            ia=max(0,idx[0]-1); ib=min(len(T)-1,idx[-1]+1)
            flset=set(fl)
            text=' '.join(('⟦%d.%d:%s⟧'%(leaf,k,T[k]['t'])) if k in flset else T[k]['t'] for k in range(ia,ib+1))
            sid='%d-%02d'%(leaf,ri+1)
            imgs={'L':crop('lyon',leaf,geo,ia,ib,1.0),'A':None,'M':None}
            strips.append(dict(sid=sid,leaf=leaf,ia=ia,ib=ib,nl=len(run),text=text,flagged=[f'{leaf}.{i}' for i in fl],
                reasons={f'{leaf}.{i}':reasons[i] for i in fl},imgs=imgs))
        miss=[i for i in F if i not in assigned]
        if miss: print('unassigned',leaf,miss[:10])
    # batches
    batches=[];cur=[];lines=0
    for s in strips:
        if cur and (lines+s['nl']>22 or len(cur)>=12): batches.append(cur);cur=[];lines=0
        cur.append(s);lines+=s['nl']
    if cur: batches.append(cur)
    idx=[]
    for bi,b in enumerate(batches):
        bid=f'B{bi+1:03d}'
        for k,suf in (('L','L'),):
            items=[(s['sid'],s['imgs'][k]) for s in b if s['imgs'][k] is not None]
            if not items: continue
            W=max(c.width for _,c in items); H=sum(34+c.height+8 for _,c in items)
            canvas=Image.new('L',(W,H),255); dr=ImageDraw.Draw(canvas); y=0
            for sid,c in items:
                dr.rectangle((0,y,W,y+30),fill=200); dr.text((6,y),'== '+sid+' ==',fill=0,font=font); y+=34
                canvas.paste(c,(0,y)); y+=c.height+8
            canvas.save(f'{outdir}/{bid}_{suf}.png')
        idx.append(dict(bid=bid,A=any(s['imgs']['A'] is not None for s in b),
            strips=[dict(sid=s['sid'],text=s['text'],flagged=s['flagged'],reasons=s['reasons'],hasA=s['imgs']['A'] is not None,hasM=s['imgs']['M'] is not None) for s in b]))
    json.dump(idx,open(f'{outdir}/batches.json','w'),ensure_ascii=False,indent=1)
    return idx
if __name__=='__main__':
    idx=build(R,sys.argv[1])
    nf=sum(len(s['flagged']) for b in idx for s in b['strips'])
    print(len(idx),'batches',sum(len(b['strips']) for b in idx),'strips',nf,'flagged')
