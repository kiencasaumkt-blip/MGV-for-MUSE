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
def render(config,draft=False):
    n=int(config['frames'])
    if n<1:raise ValueError('frames must be positive')
    dest=Path('exports')/(Path.cwd().name+'.mp4')
    if not draft and dest.exists():raise FileExistsError('Preserve previous export with version suffix first')
    if not draft and not Path('mix.wav').is_file():raise FileNotFoundError('Run mix.py first')
    cmd=command()
    if not (CACHE/'ready').exists():setup()
    page=Path('index.html').read_text(encoding='utf-8-sig')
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
        sub=1 if draft or not config.get('blur') else int(config.get('subframes',4))
        if not 1<=sub<=16:raise ValueError('subframes must be 1..16')
        args=cmd+['render',Path(tmp.name).name,'-o',str(raw),'--width','1080','--height','1920',
              '--fps','30','--duration',str(n/30),'--subframes',str(sub),'--shutter','0.42',
              '--preset','quality','--qp','10','--crf','13']
        if config.get('workers'):args+=['--workers',str(int(config['workers']))]
        p=sp.run(args)
        if p.returncode==3:setup();p=sp.run(args)
        p.check_returncode()
    finally:
        Path(tmp.name).unlink(missing_ok=True)
    v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(raw)]))['streams'][0]
    if (int(v.get('nb_frames',0)),v['width'],v['height'],v['avg_frame_rate'])!=(n,1080,1920,'30/1'):
        raise ValueError('seek2mp4 output frame mismatch: '+str(v.get('nb_frames')))
    (review/'seek.json').write_text(json.dumps(dict(version=VERSION,frames=n,master=str(raw),seconds=round(time.monotonic()-t,2),subframes=sub,codec=v['codec_name']),indent=2))
    return raw
if __name__=='__main__':
    if '--setup' in sys.argv:setup()
    else:print(render(json.loads(Path('timeline.json').read_text(encoding='utf-8-sig')),True))
