import sys, os, json, pickle, math, glob, csv
sys.path.insert(0,'.')
from an2 import PM
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
R=pickle.load(open('work/plan.pkl','rb'))
font=ImageFont.load_default(size=28)
def keyname(kind,leaf):
    if kind=='arc':
        n=PM[str(leaf)][2]; return n[1:] if n.startswith('n') else None
    return str(leaf)
def crop(kind,leaf,i,pad,scale):
    g=R[leaf]['geo']
    k=keyname(kind,leaf)
    if k is None or kind not in g: return None
    est,ordn,gids,ext,anch=g[kind]
    am={a for a,_ in anch}
    e=est[i]; p=pad if i not in am else max(0,pad-1)
    o0=max(0,int(math.floor(e))-p); o1=min(len(gids)-1,int(math.ceil(e))+p)
    reg=gids[min(len(gids)-1,max(0,int(round(e))))]//1000
    sel=[gids[o] for o in range(o0,o1+1) if gids[o]//1000==reg and gids[o] in ext]
    if not sel: return None
    path=f"work/crops/{kind}{k}_{['L','R'][reg]}_n1.png"
    img=Image.open(path).convert('L')
    top=max(0,min(ext[x][0] for x in sel)-16); bot=min(img.height,max(ext[x][1] for x in sel)+16)
    c=img.crop((0,top,img.width,bot))
    if scale!=1: c=c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS)
    return c
def build(items,outdir,pad=1,per=10):
    """items: list of (id, note). returns index"""
    os.makedirs(outdir,exist_ok=True)
    idx=[]
    for bi in range(0,len(items),per):
        b=items[bi:bi+per]; bid=f'C{bi//per+1:03d}'
        rec=[]
        for kind,suf,sc in (('lyon','L',1.0),('arc','A',0.65),('mich','M',1.0)):
            ims=[]
            for iid,note in b:
                leaf,i=map(int,iid.split('.'))
                c=crop(kind,leaf,i,pad,sc)
                ims.append((iid,c))
            ims2=[(a,c) for a,c in ims if c is not None]
            if not ims2: continue
            W=max(c.width for _,c in ims2); H=sum(34+c.height+8 for _,c in ims2)
            cv=Image.new('L',(W,H),255); d=ImageDraw.Draw(cv); y=0
            for a,c in ims2:
                d.rectangle((0,y,W,y+30),fill=200); d.text((6,y),'== '+a+' ==',fill=0,font=font); y+=34; cv.paste(c,(0,y)); y+=c.height+8
            cv.save(f'{outdir}/{bid}_{suf}.png'); rec.append(suf)
        idx.append(dict(bid=bid,imgs=rec,items=[dict(id=a,note=n,ctx=' '.join(('⟦%s⟧'%R[int(a.split('.')[0])]['T'][k]['t']) if k==int(a.split('.')[1]) else R[int(a.split('.')[0])]['T'][k]['t'] for k in range(max(0,int(a.split('.')[1])-6),min(len(R[int(a.split('.')[0])]['T']),int(a.split('.')[1])+7)))) for a,n in b]))
    return idx
