import sys, os, json, subprocess
os.environ['OMP_THREAD_LIMIT']='1'
from PIL import Image, ImageFilter
from multiprocessing import Pool
sys.path.insert(0,'.')
from sweep2 import tess
def job(col):
    out=f'work/ocr/lyonx_{col}.json'
    if os.path.exists(out): return out
    lay=json.load(open(f'work/ocr/lyon_{col}.json'))['layout']
    im0=Image.open(f'lyon/PA{col}.png').convert('L')
    res={'layout':lay,'passes':{'L':{},'R':{}}}
    for sc in (3,5,6):
        im=im0.resize((im0.width*sc,im0.height*sc),Image.LANCZOS)
        f=sc/4.0; pad=40
        bx={'L':(max(0,lay['xl0']-pad),lay['top'],lay['xmid'],lay['bottom']),'R':(lay['xmid'],lay['top'],min(lay['W'],lay['xr1']+pad),lay['bottom'])}
        for rn,b in bx.items():
            c=im.crop(tuple(int(v*f) for v in b))
            vs={f's{sc}':c}
            if sc==5: vs['s5sh']=c.filter(ImageFilter.UnsharpMask(3,150,3)); vs['s5b']=c.point(lambda v:255 if v>150 else 0)
            for k,v in vs.items():
                p=f'work/crops/lyonx{col}_{rn}_{k}.png'; v.save(p)
                res['passes'][rn][k]=tess(p,'6')
                if k in ('s3','s5'):
                    subprocess.run(['./vision',p],capture_output=True)
                    fp=p+'.vis.txt'
                    if os.path.exists(fp): res['passes'][rn]['vis_'+k]=open(fp).read()
    json.dump(res,open(out,'w')); return out
if __name__=='__main__':
    cols=list(range(523,620,2))
    with Pool(5) as p:
        for o in p.imap_unordered(job,cols): print(o,flush=True)
