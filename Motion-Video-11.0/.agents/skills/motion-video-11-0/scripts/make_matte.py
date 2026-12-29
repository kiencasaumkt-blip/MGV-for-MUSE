"""Prepare an RGBA subject for a composited shot. Local inference; no photo upload."""
import os,sys,hashlib,urllib.request,argparse,tempfile,json
from pathlib import Path
import numpy as np
from PIL import Image,ImageOps,ImageFilter
models={'isnet-general-use':(1024,'60920e99c45464f2ba57bee2ad08c919a52bbf852739e96947fbb4358c0d964a'),
        'u2netp':(320,'309c8469258dda742793dce0ebea8e6dd393174f89934733ecc8b14c76f4ddd8')}
def weights(name):
    folder=Path(os.getenv('MGV_MATTE_CACHE',Path.home()/'.cache/makemotionvideo/mattes'))
    folder.mkdir(parents=True,exist_ok=True)
    dest=folder/(name+'.onnx')
    if not dest.exists():
        with tempfile.NamedTemporaryFile(dir=folder,delete=False) as f:
            tmp=Path(f.name)
            with urllib.request.urlopen('https://github.com/danielgatis/rembg/releases/download/v0.0.0/'+dest.name,timeout=120) as r:
                for b in iter(lambda:r.read(1<<20),b''):f.write(b)
        if hashlib.sha256(tmp.read_bytes()).hexdigest()!=models[name][1]:raise ValueError('Model checksum mismatch')
        tmp.replace(dest)
    if hashlib.sha256(dest.read_bytes()).hexdigest()!=models[name][1]:raise ValueError('Invalid local weights')
    return dest
def runtime():
    import subprocess as sp
    folder=Path.home()/'.cache'/'makemotionvideo'/('ort-'+str(sys.version_info.major)+str(sys.version_info.minor))
    if folder.exists():sys.path.append(str(folder))
    try:import onnxruntime
    except ModuleNotFoundError:
        sp.run([sys.executable,'-m','pip','install','--target',str(folder),'onnxruntime'],check=True)
        sys.path.append(str(folder))
        import onnxruntime
    return onnxruntime
def mask(im,name):
    ort=runtime()
    dim=models[name][0]; opts=ort.SessionOptions();opts.intra_op_num_threads=min(5,os.cpu_count() or 2)
    session=ort.InferenceSession(str(weights(name)),sess_options=opts,providers=['CPUExecutionProvider'])
    a=np.asarray(im.resize((dim,dim),Image.Resampling.LANCZOS),dtype='float32')
    a/=max(1,float(a.max()))
    if name=='u2netp':a=(a-[.485,.456,.406])/[.229,.224,.225]
    else:a-=.5
    y=session.run(None,{session.get_inputs()[0].name:a.transpose(2,0,1)[None].astype('float32')})[0][0,0]
    y=(y-y.min())/max(1e-7,float(np.ptp(y)))
    return Image.fromarray(np.uint8(np.clip(y*255,0,255))).resize(im.size,Image.Resampling.LANCZOS)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path);ap.add_argument('target',type=Path)
    ap.add_argument('--mask',type=Path);ap.add_argument('--model',choices=models,default='isnet-general-use')
    ap.add_argument('--feather',type=float,default=.65);ap.add_argument('--inset',type=int,choices=[0,1,2],default=0)
    a=ap.parse_args()
    if a.target.exists() or a.target.suffix.lower()!='.png':raise ValueError('Choose a new PNG name')
    im=ImageOps.exif_transpose(Image.open(a.source)).convert('RGB')
    if a.mask:
        m=Image.open(a.mask).convert('L')
        if m.size!=im.size:raise ValueError('Match mask to oriented original')
    else:m=mask(im,a.model)
    if a.inset:m=m.filter(ImageFilter.MinFilter(1+2*a.inset))
    if a.feather:m=m.filter(ImageFilter.GaussianBlur(a.feather))
    arr=np.asarray(m)
    if (arr<15).mean()<.02 or (arr>220).mean()<.015:raise ValueError('Unusable silhouette. Supply a better mask or another photo.')
    im.putalpha(m);a.target.parent.mkdir(parents=True,exist_ok=True);im.save(a.target)
    print(json.dumps(dict(source=str(a.source),rgba=str(a.target),opaque=round(float((arr>220).mean()),3),bbox=m.point(lambda x:255 if x>18 else 0).getbbox())))
if __name__=='__main__':main()
