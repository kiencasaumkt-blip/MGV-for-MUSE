"""Check evidence and timing, then generate a shot contact sheet. Never awards artistic approval."""
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import json,sys,hashlib,subprocess as sp,math
import numpy as np
def load(name):return json.loads(Path(name).read_text(encoding='utf-8-sig'))
def local(path):
    target=Path(path).resolve()
    if not target.is_relative_to(Path.cwd().resolve()) or not target.is_file():
        raise ValueError('Missing local asset: '+path)
    return target
def validate():
    cfg=load('timeline.json');N=cfg['frames']; shots=load('shots.json')
    subjects={}
    cursor=0; visual=0;three=0;unique=set();types=set()
    if not shots:raise ValueError('Empty shot list')
    for i,s in enumerate(shots):
        a,b=s['in'],s['out']
        if not (a==cursor and a<b<=N):raise ValueError('Gap or overlap at shot '+str(i))
        cursor=b
        if not all(str(s.get(k,'')).strip() for k in ['meaning','camera','focus','action','exit','kind']):
            raise ValueError('Missing shot decision at '+str(i))
        if s['kind'] not in ['mesh','photo','footage','proof','type']:raise ValueError('Unknown shot kind')
        if s['kind']=='type':continue
        img=local(s['asset'])
        if not s.get('source') or not s.get('rights'):raise ValueError('Source/rights missing: '+img.name)
        ext=img.suffix.lower()
        if s.get('compare'):
            pair=s['compare']
            if not all(s.get(k) for k in ['subject_id','change','evidence']):raise ValueError('Comparison needs subject_id, change and evidence')
            signature=(s['subject_id'],s['change'])
            if pair in subjects and subjects[pair]!=signature:raise ValueError('Different subject or multiple uncontrolled variables: '+pair)
            subjects[pair]=signature
            local(s['evidence'])
        if s['kind']=='photo':
            if s.get('treatment') not in ('cutout','fullbleed','surface'):
                raise ValueError('No raw photo cards. Choose cutout, fullbleed or surface at '+str(i+1))
            if not all(s.get(k) for k in ('palette','anchor','integration')):
                raise ValueError('Describe the color, crop anchor and compositing for photo '+str(i+1))
            if s['treatment']=='cutout':
                with Image.open(img) as im:
                    if 'A' not in im.getbands():raise ValueError('Cutout requires RGBA: '+img.name)
                    alpha=np.array(im.getchannel('A'))
                    if (alpha<18).mean()<.025 or (alpha>220).mean()<.015:raise ValueError('Invalid alpha: '+img.name)
                    y,x=np.where(alpha>90)
                    coverage=len(x)/((int(y.max()-y.min())+1)*(int(x.max()-x.min())+1))
                    if coverage>.985:raise ValueError('Rectangular opaque card inside transparent border: '+img.name)
            if s['treatment']=='surface':local(s['surface_model'])
        if s.get('display') in ('screen','picture-frame'):
            local(s['display_content'])
            if not s.get('mapping'):raise ValueError('Screen or photo frame requires a mapped image')
        if ext in ('.png','.jpg','.jpeg','.webp','.avif'):
            with Image.open(img) as im:
                if max(im.size)<800:raise ValueError('Use a higher resolution hero: '+img.name)
                im.verify()
        elif ext not in ('.glb','.gltf','.mp4','.mov','.webm','.exr','.blend','.obj'):raise ValueError('Check asset type: '+img.name)
        if s['kind']=='mesh':
            if ext not in ('.glb','.gltf','.blend','.obj') and not s.get('geometry'):
                raise ValueError('Declare actual 3D geometry, not a plane: '+img.name)
            if s.get('geometry'):local(s['geometry'])
            three+=b-a
        if s['kind']!='proof':visual+=b-a
        unique.add(hashlib.sha256(img.read_bytes()).digest())
        types.add(s['camera'])
    fail=[]
    if cursor!=N:fail.append('End frame does not match timeline')
    if visual/N<.7:fail.append('Less than 70% illustrated hero time')
    if shots[0]['kind']=='type':fail.append('Open on the subject')
    from direction7 import audit
    audit(N,shots)
    from camera_check import check
    check(shots)
    if not three:print('Photo depth only. Reserve arcs and geometry morphs for real 3D.')
    if fail:raise ValueError(' / '.join(fail))
    print('PLAN OK',len(shots),'shots,',len(unique),'assets,',round(100*three/N),'% mesh time. Inspect pixels next.')
    return shots,N
def check_video(f,shots,n):
    target=Path('review');target.mkdir(exist_ok=True)
    page=Image.new('RGB',(4*3*130,math.ceil(len(shots)/4)*254),'#161616')
    pen=ImageDraw.Draw(page)
    marks={}
    for i,s in enumerate(shots):
        for j,r in enumerate((.1,.5,.9)):
            tick=s['in']+int((s['out']-s['in']-1)*r)
            marks.setdefault(tick,[]).append((i,j))
    cmd=['ffmpeg','-v','error','-i',str(f),'-vf','scale=126:224','-pix_fmt','rgb24','-f','rawvideo','-']
    borders=[];motion=[];prev=None;count=0;warnings=[];visual=[]
    with sp.Popen(cmd,stdout=sp.PIPE) as proc:
        while True:
            b=proc.stdout.read(126*224*3)
            if not b:break
            x=np.frombuffer(b,dtype='uint8').reshape(224,126,3).astype('float32')
            if prev is not None:motion.append(float(np.mean(np.abs(x-prev))))
            borders.append(np.array([np.median(x[y:y+20,i:i+12],axis=(0,1)) for y in (0,83,185) for i in (0,114)]))
            prev=x
            if count in marks:
                lum=x@np.array([.2126,.7152,.0722])
                sat=(np.max(x,axis=2)-np.min(x,axis=2))
                center=lum[48:175,22:104]
                visual.append(dict(frame=count,center_sd=round(float(center.std()),1),color_fraction=round(float((sat>32).mean()),3)))
                if center.std()<12:warnings.append('Inspect blank display or low detail at F'+str(count))
                signal=(x[:,:,0]>104)&(x[:,:,0]-x[:,:,1]>42)&(x[:,:,0]-x[:,:,2]>38)
                other=(sat>42)&~signal
                visual[-1].update(red=round(float(signal.mean()),3),other_colors=round(float(other.mean()),3),light_paper=round(float((lum>185).mean()),3))
                if other.mean()>.055 and shots[marks[count][0][0]]['kind']!='proof':warnings.append('Review unexpected hue at F'+str(count))
                if (lum>185).mean()<.19:warnings.append('Review light paper or passing foreground at F'+str(count))
                edge=np.mean(np.abs(lum[1:]-lum[:-1])>24,axis=1)
                if edge[20:-20].max()>.73:warnings.append('Inspect hard horizontal photo edge at F'+str(count))
            for i,j in marks.get(count,[]):
                xx=((i%4)*3+j)*130;yy=(i//4)*254
                page.paste(Image.frombytes('RGB',(126,224),b),(xx,yy))
                pen.text((xx,yy+227),f'{i+1:02d} / F{count}',fill='white')
            count+=1
        if proc.wait() or count!=n:raise ValueError('Unexpected decoded length: '+str(count))
    for i,s in enumerate(shots):
        d=motion[s['in']:s['out']-1]
        if len(d)>20 and np.percentile(d,75)<.65:warnings.append('Inspect near-static shot '+str(i+1))
    page.save(target/'contact.jpg',quality=92)
    changes=[]
    for j in range(4,len(borders)-4):
        delta=np.linalg.norm(borders[j+4]-borders[j-4],axis=1)
        if (delta>52).sum()>=4 and (not changes or j-changes[-1]>=12):changes.append(j)
    for j in changes:warnings.append('Inspect large color change / occlusion near F'+str(j))
    (target/'motion.json').write_text(json.dumps(dict(frames=count,border_change_candidates=changes,flags=warnings,visual=visual)))
    print(warnings[:8],'Open review/contact.jpg manually. Confirm depth, typography and occlusion.')
if __name__=='__main__':
    shots,n=validate()
    if len(sys.argv)>1:check_video(sys.argv[1],shots,n)
