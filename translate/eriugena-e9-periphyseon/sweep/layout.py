import sys, subprocess, json, re, os
from PIL import Image
import numpy as np
Image.MAX_IMAGE_PIXELS=None

def vl_top(im):
    """y (full-res) of the VARIAE LECTIONES heading, via tesseract on the lower 60%."""
    W,H=im.size
    y0=int(H*0.35)
    c=im.crop((0,y0,W,H)).resize((W//3,(H-y0)//3))
    fn='work/_vl_%d.png'%os.getpid(); c.save(fn)
    out=subprocess.run(['tesseract',fn,'stdout','--psm','11','-l','lat','tsv'],capture_output=True).stdout.decode('utf-8','replace')
    best=None
    for ln in out.splitlines()[1:]:
        p=ln.split('\t')
        if len(p)<12: continue
        t=p[11]
        if re.fullmatch(r'(VARIAE|VARIA[EL]|LECTIONES\.?|LECTIONES|VAR[IL]AE|LEGTIONES|NOTAE\.?)',t.strip(',.')) and 'N' not in t[:1]:
            top=int(p[7])*3+y0
            if best is None or top<best: best=top
    return best

def clusters(mask, gap):
    """runs of True separated by < gap False"""
    idx=np.flatnonzero(mask)
    if len(idx)==0: return []
    runs=[]; s=idx[0]; p=idx[0]
    for i in idx[1:]:
        if i-p>gap: runs.append((s,p)); s=i
        p=i
    runs.append((s,p)); return runs

def find_layout(im, bottom=None, top=None):
    a=np.asarray(im)<128
    H,W=a.shape
    rows=a[:, int(W*0.08):int(W*0.92)].sum(1)
    if top is None:
        cl=clusters(rows>8, 25)
        # first cluster = running head if in the top 14% of the page
        top=None
        for s,e in cl:
            if e<0.14*H: continue
            top=s; break
        if top is None: top=cl[0][0]
        # first cluster may be header; body begins at the first cluster below 0.1H after the header cluster
    if bottom is None: bottom=int(H*0.93)
    body=a[top:bottom]
    cols=body.sum(0)
    th=max(3,0.01*(bottom-top)*0+10)
    xs=np.flatnonzero(cols>th)
    xl0,xr1=int(xs[0]),int(xs[-1])
    mid0,mid1=int(W*0.42),int(W*0.58)
    seg=cols[mid0:mid1]
    thr=0.04*(bottom-top)
    quiet=seg<thr
    runs=clusters(~quiet,0)  # runs of non-quiet; instead find longest quiet run
    best=(0,0,0); s=None
    for i,q in enumerate(quiet):
        if q and s is None: s=i
        if (not q or i==len(quiet)-1) and s is not None:
            e=i if not q else i+1
            if e-s>best[0]: best=(e-s,s,e)
            s=None
    xmid=mid0+(best[1]+best[2])//2
    return dict(top=int(top),bottom=int(bottom),xl0=xl0,xr1=xr1,xmid=int(xmid),gw=int(best[0]),W=W,H=H)

if __name__=='__main__':
    im=Image.open(sys.argv[1])
    b=vl_top(im)
    print('vl',b)
    print(find_layout(im,bottom=(b-20) if b else None))
