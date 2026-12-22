"""Portable 1080x1920 renderer for the V2 seek contract. Run in a project directory."""
import functools,http.server,threading,json,io,sys,os,subprocess as sp,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
import numpy as np
from PIL import Image
class Local(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.mjs':'text/javascript','.ttf':'font/ttf'}
    def log_message(self,*args):pass
cfg=json.loads(Path('timeline.json').read_text(encoding='utf-8-sig'))
N=int(cfg['frames'])
cuts=sorted(set([0,N]+cfg['cuts']))
assert cuts[0]==0 and cuts[-1]==N and N>0
mode=sys.argv[1] if len(sys.argv)>1 else 'style'
if mode=='all':
    from seek_render import render
    from artcheck import validate,check_video
    sample=Path(__file__).resolve().parents[1]/'assets/v2'
    is_demo=all(Path(k).is_file() and Path(k).read_bytes()==(sample/k).read_bytes() for k in ('index.html','app.js','timeline.json'))
    if is_demo and '--draft' not in sys.argv:raise SystemExit('V2 is a visual reference. Use --draft for this demo or build your own project with v5 audio.')
    if not is_demo and '--draft' not in sys.argv:
        if not Path('shots.json').is_file():raise SystemExit('Write shots.json per references/12-run.md before final render.')
        shots,_=validate()
        from text_sync import verify
        verify()
    master=render(cfg,'--draft' in sys.argv)
    if '--draft' in sys.argv:sys.exit(0)
    Path('exports').mkdir(exist_ok=True)
    dst='exports/'+Path.cwd().name+'.mp4'
    if Path(dst).exists():raise FileExistsError('Keep the previous export under a versioned name, then encode again.')
    # Preset 1221. Target average video rate, no padding on simple scenes.
    sp.run(['ffmpeg','-n','-v','error','-i',str(master),'-i','mix.wav','-map','0:v:0','-map','1:a:0',
            '-t',str(N/30),'-vf','setsar=1,format=yuv420p,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709',
            '-c:v','libx264','-profile:v','main','-level:v','4.0','-preset','medium',
            '-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709','-refs','3','-bf','1','-b_strategy','0','-b:v','15M','-pix_fmt','yuv420p',
            '-fps_mode','cfr','-video_track_timescale','30','-color_range','tv',
            '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
            '-c:a','aac','-profile:a','aac_low','-ar','44100','-ac','2','-b:a','256k',
            '-movflags','+faststart+use_metadata_tags','-metadata','bitrate=15000000',
            '-metadata','maxrate=0',dst],check=True)
    report=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',dst]))
    Path('exports/ffprobe.json').write_text(json.dumps(report,indent=2))
    video=next(s for s in report['streams'] if s['codec_type']=='video')
    audio=next(s for s in report['streams'] if s['codec_type']=='audio')
    expected_video=dict(codec_name='h264',codec_tag_string='avc1',profile='Main',level=40,
        width=1080,height=1920,sample_aspect_ratio='1:1',field_order='progressive',
        pix_fmt='yuv420p',color_range='tv',color_space='bt709',color_primaries='bt709',
        color_transfer='bt709',r_frame_rate='30/1',avg_frame_rate='30/1',
        time_base='1/30',nb_read_frames=str(N))
    expected_audio=dict(codec_name='aac',profile='LC',sample_rate='44100',channels=2,channel_layout='stereo')
    issues=[]
    for stream,expected in ((video,expected_video),(audio,expected_audio)):
        for key,value in expected.items():
            if stream.get(key)!=value:
                issues.append(f"{stream['codec_type']}.{key}: {stream.get(key)} != {value}")
    if abs(float(audio['duration'])-N/30)>=.06:
        issues.append('Audio duration differs from timeline by at least 60 ms')
    pts=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                         'packet=pts','-of','csv=p=0',dst],text=True)
    if sorted(int(t.split(',')[0]) for t in pts.splitlines() if t.strip())!=list(range(N)):
        issues.append('Expected one video frame every 1/30 s starting at zero')
    if issues:raise RuntimeError('1221 export check failed: '+' | '.join(issues))
    if not is_demo:check_video(dst,shots,N)
    print('MP4',dst,'frames',N,'target video bps',15000000,'actual video bps',video.get('bit_rate'))
    sys.exit(0)
if mode=='style':seq=cfg['style']
elif mode=='range':
    a,b=map(int,sys.argv[2:4]);assert 0<=a<=b<N;seq=range(a,b+1)
else:raise ValueError('style | range START END | all [--draft]')
folder=Path('review' if mode=='style' else 'frames')
folder.mkdir(exist_ok=True)
def samples(f):
    if '--draft' in sys.argv or not any(a<=f<=b for a,b in cfg['blur']):return [f]
    lo=max(x for x in cuts if x<=f);hi=min(x for x in cuts if x>f)
    return [max(lo,min(hi-.001,f+((i+.5)/6-.5)*.4)) for i in range(6)]
x=np.arange(256,dtype='float32')/255
lut=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Local)
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
 with sync_playwright() as pw:
    opts=dict(headless=True,args=['--enable-webgl','--enable-unsafe-swiftshader','--force-color-profile=srgb'])
    if os.getenv('NEON_CHROME'):opts['executable_path']=os.getenv('NEON_CHROME')
    elif Path('C:/Program Files/Google/Chrome/Application/chrome.exe').is_file():opts['channel']='chrome'
    browser=pw.chromium.launch(**opts)
    p=browser.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('response',lambda r:errors.append(str(r.status)+' '+r.url) if r.status>=400 and 'favicon' not in r.url else None)
    p.goto('http://127.0.0.1:'+str(server.server_port)+'/index.html',wait_until='load')
    if errors:raise RuntimeError(errors)
    p.wait_for_function('window.__v2Ready && !!window.__seekToFrame',timeout=60000)
    p.evaluate('async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))}')
    for f in seq:
        assert 0<=f<N
        times=samples(f);acc=None
        for t in times:
            p.evaluate('async ([t,f])=>{await window.__seekToFrame(t,f);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}',[t,f])
            if errors:raise RuntimeError(errors)
            png=p.screenshot(type='png')
            if len(times)>1:
                a=lut[np.asarray(Image.open(io.BytesIO(png)).convert('RGB'))]
                if acc is None:acc=a
                else:acc+=a
        dst=folder/f'{f:05d}.png'
        if acc is None:dst.write_bytes(png)
        else:
            z=acc/len(times)
            rgb=np.where(z<.0031308,z*12.92,1.055*z**(1/2.4)-.055)
            Image.fromarray(np.clip(rgb*255+.5,0,255).astype('uint8')).save(dst,compress_level=2)
        if f%30==0:print('frame',f,'/',N,flush=True)
    browser.close()
finally:server.shutdown();server.server_close()
