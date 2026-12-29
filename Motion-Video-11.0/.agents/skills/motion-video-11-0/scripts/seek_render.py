"""Makemotionvideo. Local V2 scene -> seek2mp4 master -> preset 1221 delivery."""
import os, json, sys, subprocess as sp, shutil, tempfile, re, time
from pathlib import Path
VERSION='0.2.9'
CACHE=Path(os.getenv('MAKEMOTION_SEEK_HOME',Path.home()/'.cache'/'makemotionvideo'/'seek-0.2.9'))
def command():
    node=shutil.which('node')
    if not node or tuple(map(int,sp.check_output([node,'-p','process.versions.node'],text=True).strip().split('.')[:2]))<(22,12):
        raise SystemExit('Node >=22.12 required for seek2mp4')
    CACHE.mkdir(parents=True,exist_ok=True)
    package=CACHE/'node_modules/seek2mp4'
    manifest=package/'package.json'
    if not manifest.is_file() or json.loads(manifest.read_text())['version']!=VERSION:
        sp.run([shutil.which('npm.cmd' if os.name=='nt' else 'npm'),'install','--prefix',str(CACHE),'--save-exact','--no-fund','--no-audit','seek2mp4@'+VERSION],check=True)
    return [node,str(package/'dist/cli.js')]
def setup():
    p=sp.run(command()+['setup','--json'],stdout=sp.PIPE,text=True,encoding='utf8')
    (CACHE/'setup-report.json').write_text(p.stdout,encoding='utf8')
    print(p.stdout)
    if p.returncode or not json.loads(p.stdout)['ok']:raise SystemExit('seek2mp4 setup failed. Inspect setup-report.json')
    (CACHE/'ready').write_text(VERSION)
def workers7(config):
    # Concurrent full-resolution browser contexts compete with the encoder.
    try:
        if os.name!='nt':return 1
        import ctypes
        b=ctypes.create_string_buffer(64)
        ctypes.c_uint32.from_buffer(b).value=64
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(b)):return 1
        ram=ctypes.c_uint64.from_buffer(b,16).value/2**30
        free=int(sp.check_output(['nvidia-smi','--query-gpu=memory.free','--format=csv,noheader,nounits'],timeout=3,stderr=sp.DEVNULL).splitlines()[0])
        print('Available RAM/VRAM:',round(ram,2),'GiB /',free,'MiB')
        if ram<1.5:raise SystemExit('Insufficient memory. Save project, release unused processes before render.')
        if free<4300 or ram<7 or config.get('heavy_scene'):return 1
        return min(2,_requested97(config))
    except Exception:return 1
def _requested97(config):
    if config.get("workers") not in (None,'auto',0):
        v=int(config["workers"])
        if not 1<=v<=8:raise ValueError("workers must be 1..8 or auto")
        return v
    try:
        free=int(sp.check_output(['nvidia-smi','--query-gpu=memory.free','--format=csv,noheader,nounits'],timeout=3,stderr=sp.DEVNULL).splitlines()[0])
        if os.name!='nt':return 1
        import ctypes
        buf=ctypes.create_string_buffer(64)
        ctypes.c_uint32.from_buffer(buf).value=64
        ok=ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(buf))
        ram=ctypes.c_uint64.from_buffer(buf,16).value/2**30
        return 2 if ok and ram>=4.5 and free>=2650 and (os.cpu_count() or 1)>=6 and not config.get('heavy_scene') else 1
    except Exception:return 1

def render(config,draft=False):
    n=int(config['frames'])
    if n<1:raise ValueError('frames must be positive')
    dest=Path('exports')/(Path.cwd().name+('-CapCut-base' if config.get('capcut_base') else '')+'.mp4')
    if not draft and dest.exists():raise FileExistsError('Preserve previous export with version suffix first')
    if not draft and not Path('mix.wav').is_file():raise FileNotFoundError('Run mix.py first')
    cmd=command()
    if not (CACHE/'ready').exists():setup()
    page=Path('index.html').read_text(encoding='utf-8-sig')
    # Do not snap temporal samples at the boundary of an old blur interval.
    temporal=not draft and Path('paper7.json').is_file()
    shutter97=.42
    if temporal:
        art=json.loads(Path('paper7.json').read_text(encoding='utf-8-sig'))
        import math
        fast97=any(math.dist(a['aim'],b['aim'])/max(1,b['f']-a['f'])>42 for s in art.get('world95',[]) for a,b in zip(s['keys'],s['keys'][1:]))
        shutter97=.16 if fast97 else .36
        config=dict(config,blur=[[0,n-1]],subframes=min(4,max(3 if fast97 else 2,int(config.get('subframes',2)))))
        page=page.replace('<head>','<head><script>window.__mvTemporal71=true;</script>',1)
    if config.get('capcut_base'):
        page=page.replace('</body>','<style>.mgv-subtitles6{visibility:hidden!important;opacity:0!important}</style></body>',1)
    if '</body>' not in page:raise ValueError('Close the body tag in index.html')
    # Positive shutter offsets stay in the current frame. Keep text on whole-frame time.
    bridge="""<script>
    (() => {
      const total=TOTAL, spans=BLUR;
      let start;
      const init=new Promise(resolve=>{start=resolve});
      if(window.__v2Ready) start();
      else Object.defineProperty(window,'__v2Ready',{configurable:true,get(){return !!this.__mgvLoaded},set(v){this.__mgvLoaded=v;if(v)start()}});
      const prior=window.ready;
      window.ready=Promise.all([prior,init,document.fonts.ready]).then(async()=>{
        await document.fonts.ready;
        await Promise.all([...document.images].map(img=>img.decode()));
        if(typeof window.__seekToFrame!=='function') throw Error('Missing __seekToFrame');
        await window.__seekToFrame(0,0)
      });
      window.seek=async(t)=>{
        await window.ready;
        const x=Math.min(total-.00001,Math.max(0,t*30)),i=Math.min(total-1,Math.floor(x+1e-6));
        const m=spans.some(([a,b])=>i>=a&&i<=b);
        return window.__seekToFrame(m?x:i,i);
      };
    })();
    </script>""".replace('TOTAL',str(n)).replace('BLUR',json.dumps(config.get('blur',[])))
    review=Path('review'); review.mkdir(exist_ok=True)
    raw=review/('draft-seek.mp4' if draft else 'master-seek.mp4')
    if raw.exists():raw=raw.with_name(raw.stem+'-'+str(time.time_ns())+'.mp4')
    with tempfile.NamedTemporaryFile(mode='w',encoding='utf8',dir='.',suffix='.html',prefix='mgv-',delete=False) as tmp:
        tmp.write(page.replace('</body>',bridge+'</body>',1))
    t=time.monotonic()
    try:
        sub=1 if draft or not config.get('blur') else int(config.get('subframes',3))
        if not 1<=sub<=16:raise ValueError('subframes must be 1..16')
        args=cmd+['render',Path(tmp.name).name,'-o',str(raw),'--width','1080','--height','1920',
              '--fps','30','--duration',str(n/30),'--subframes',str(sub),'--shutter',str(shutter97),
              '--preset','quality','--qp','10','--crf','13']
        workers=workers7(config)
        gpu95=False
        try:
            report=json.loads((CACHE/'setup-report.json').read_text(encoding='utf-8-sig'))
            caps=' '.join(v.get('summary','') for v in report['checks'] if v.get('status')=='ok')
            gpu95=os.name=='nt' and report['ok'] and 'Direct NVENC' in caps and 'NVIDIA GPU' in caps and os.getenv('SEEK2MP4_BACKEND','').lower() not in ('cpu','webgl')
            if gpu95:
                free=int(sp.check_output(['nvidia-smi','--query-gpu=memory.free','--format=csv,noheader,nounits'],timeout=3).splitlines()[0])
                if free<3100 or config.get('heavy_scene'):workers=1
        except Exception:workers=1
        if gpu95:args+=['--encoder','nvenc']
        print('Render preference:', 'D3D11 + NVENC' if gpu95 else 'auto',workers,'workers')
        args+=['--workers',str(workers)]
        p=sp.run(args)
        if p.returncode==3:setup();p=sp.run(args)
        if p.returncode and workers>1:
            print('Retry with 1 worker. Same quality and sampling.')
            workers=1;args[-1]='1'
            raw=raw.with_name(raw.stem+'-retry-'+str(time.time_ns())+'.mp4')
            args[args.index('-o')+1]=str(raw)
            p=sp.run(args)
        if p.returncode and gpu95:
            print('NVENC master failed. Retry automatic encoder at identical quality.')
            args[args.index('--encoder')+1]='auto'
            raw=raw.with_name('master-auto-'+str(time.time_ns())+'.mp4')
            args[args.index('-o')+1]=str(raw)
            p=sp.run(args)
        p.check_returncode()
    finally:
        Path(tmp.name).unlink(missing_ok=True)
    v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(raw)]))['streams'][0]
    if (int(v.get('nb_frames',0)),v['width'],v['height'],v['avg_frame_rate'])!=(n,1080,1920,'30/1'):
        raise ValueError('seek2mp4 output frame mismatch: '+str(v.get('nb_frames')))
    (review/'seek.json').write_text(json.dumps(dict(encoderPreference=args[args.index("--encoder")+1] if "--encoder" in args else "auto",version=VERSION,workers=workers,frames=n,master=str(raw),seconds=round(time.monotonic()-t,2),subframes=sub,shutter=shutter97,continuous=temporal,codec=v['codec_name']),indent=2))
    return raw
if __name__=='__main__':
    if '--setup' in sys.argv:setup()
    else:print(render(json.loads(Path('timeline.json').read_text(encoding='utf-8-sig')),True))
