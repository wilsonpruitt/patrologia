import sys, os, json, re, subprocess, csv
os.environ['OMP_THREAD_LIMIT']='1'
from PIL import Image, ImageFilter
from multiprocessing import Pool
sys.path.insert(0,'.')
import layout as L
Image.MAX_IMAGE_PIXELS=None
def tess(path, psm='6', tsv=False):
    args=['tesseract',path,'stdout','--psm',psm,'-l','lat']
    if tsv: args.append('tsv')
    return subprocess.run(args,capture_output=True).stdout.decode('utf-8','replace')
def regions(im, lay):
    pad=40
    return {'L':im.crop((max(0,lay['xl0']-pad),lay['top'],lay['xmid'],lay['bottom'])),
            'R':im.crop((lay['xmid'],lay['top'],min(im.width,lay['xr1']+pad),lay['bottom']))}
def prep(kind,key):
    if kind=='arc':
        im=Image.open(f'arc/n{key}.jpg').convert('L')
    else:
        im=Image.open(f'{kind}/PA{key}.png').convert('L')
        im=im.resize((im.width*4,im.height*4),Image.LANCZOS)
    b=L.vl_top(im)
    lay=L.find_layout(im,bottom=(b-20) if b else None)
    return lay,regions(im,lay)
def variants(c,kind):
    if kind=='arc':
        return {'n1':c,'n07':c.resize((int(c.width*.7),int(c.height*.7)),Image.LANCZOS),
                'n05':c.resize((int(c.width*.5),int(c.height*.5)),Image.LANCZOS),
                'bin':c.point(lambda v:255 if v>140 else 0)}
    v={'n1':c,'sh':c.filter(ImageFilter.UnsharpMask(3,120,3)),'n08':c.resize((int(c.width*.8),int(c.height*.8)),Image.LANCZOS)}
    return v
def job(a):
    kind,key=a
    out=f'work/ocr/{kind}_{key}.json'
    if os.path.exists(out): return out
    lay,regs=prep(kind,key)
    res={'layout':lay,'passes':{}}
    for rn,c in regs.items():
        name=f'{kind}{key}_{rn}'; P={}; paths=[]
        for k,v in variants(c,kind).items():
            p=f'work/crops/{name}_{k}.png'; v.save(p); paths.append((k,p))
            if k=='n1': P['n1_tsv']=tess(p,'6',True)
            P[k]=tess(p,'6')
        vp=[p for k,p in paths if k in ('n1','n07','sh')]
        subprocess.run(['./vision']+vp,capture_output=True)
        for k,p in paths:
            f=p+'.vis.txt'
            if k in ('n1','n07','sh') and os.path.exists(f): P['vis_'+k]=open(f).read()
        res['passes'][rn]=P
    json.dump(res,open(out,'w')); return out
if __name__=='__main__':
    rows=[r for r in csv.reader(open('/Users/wilsonpruitt/patrologia/translate/eriugena-e9-periphyseon/PAGE-MAP.tsv'),delimiter='\t')][1:]
    jobs=[]
    for r in rows:
        c=int(r[0].split('/')[0])
        if c<523 or c>int(os.environ.get("MAXC","619")): continue
        if r[2].startswith('n') and os.path.exists(f'arc/n{r[2][1:]}.jpg') and os.path.getsize(f'arc/n{r[2][1:]}.jpg')>50000: jobs.append(('arc',int(r[2][1:])))
        for k in ('lyon','mich','prin'):
            if os.path.exists(f'{k}/PA{c}.png') and os.path.getsize(f'{k}/PA{c}.png')>12000: jobs.append((k,c))
    done=0
    with Pool(4) as p:
        for o in p.imap_unordered(job,jobs): print(o,flush=True)
