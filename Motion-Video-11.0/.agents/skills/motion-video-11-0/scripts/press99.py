"""Render a directed short in current working directory from a reusable scene plan."""
from web99 import *
import base64,subprocess as sp,numpy as np,os,shutil
from playwright.sync_api import sync_playwright
from master93 import finish
S=P(__file__).resolve().parents[1]
def url(p,kind):return 'data:'+kind+';base64,'+base64.b64encode(P(p).read_bytes()).decode()
from functools import lru_cache
@lru_cache(maxsize=16)
def decode(path,fx='anull'):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-af',fx,'-ar','48000','-ac','1','-f','f32le','-']),dtype='<f4')
def audio(plan,n):
 samples=n*1600
 mix=np.zeros((samples,2))
 def lay(a,offset,db,pan=0):
  a=a[max(0,-offset):];offset=max(0,offset);a=a[:max(0,samples-offset)]
  if not len(a):return
  a=a.copy();fade=min(940,len(a)//3)
  if fade:a[-fade:]*=np.linspace(1,0,fade)
  mix[offset:offset+len(a)]+=a[:,None]*np.array([1-pan,1+pan])*10**(db/20)/max(.001,np.abs(a).max())
 for take in plan['voice']:
  a=decode(take['file'],'highpass=f=85,atempo='+str(take.get('rate',1))+',acompressor=threshold=0.11:ratio=2.3:attack=8:release=90')
  if len(a)+1600*take['at']>samples+2400:raise ValueError('Voice will be cut. Lengthen the shot.')
  lay(a,take['at']*1600,take.get('db',-4))
 voice=mix.copy()
 mix.fill(0)
 bank={r['id']:r for r in load(S/'assets/sfx5/index.json')}
 logs=[]
 def cue(f,code,db,pan=0):
  b=bank['Q%03d'%code];assert b['auto'];a=decode(S/'assets/sfx5'/b['file'],'highpass=f=78')
  p=int(48*b['onset_ms'])
  if b['role']=='swipe':p=int(240+np.argmax(np.convolve(a[:34000]**2,np.ones(480),mode='valid')))
  if any(abs(f-x[0])<5 or (code==x[1] and abs(f-x[0])<180) for x in logs):
   raise ValueError(f'Respot crowded or repeated sound Q{code} at frame {f}')
  lay(a[:37000],int(f*1600-p),db,pan);logs.append([f,code,db,p])
 for i,b in enumerate(plan['beats']):
  f=b['f']
  if i and b.get('sweep11',False):cue(f,b.get('whoosh',[25,28,102][i%3]),b.get('swipeDb',-16),b['side']*.2)
  if b.get('impact11',False):cue(b.get('hit',f+3),b.get('sfx',[47,101,68,51,32,59][i%6]),b.get('level',-13.5))
  for m in b['marks10']:
   if 'sfx' in m:
    crowded=any(abs(m['frame']-x[0])<4 and x[2]>-20 for x in logs)
    cue(m['frame'],m['sfx'],min(m.get('db',-19),-23) if crowded else m.get('db',-19),b['side']*.09)
 for e in plan.get('foley',[]):cue(*e)
 # smooth, frame-level sidechain; keep attacks and use a short release
 levels=np.max(np.abs(voice.reshape(-1,1600,2)),axis=(1,2))
 duck=0.;g=[]
 for lvl in levels:
  duck=max(duck*.80,min(1.,lvl*3))
  g.append(10**(-3*duck/20))
 mix*=np.interp(np.arange(samples),np.arange(len(g))*1600+800,g)[:,None]
 mix+=voice
 output('review/spot99.json',logs);P('audio').mkdir(exist_ok=True)
 finish(mix,samples)
def render(path,preview=False):
 from delivery10 import require_voice
 require_voice()
 if P(path).name!='film99.json':raise ValueError('Use bound film99.json')
 plan=load(path);n=plan['frames'];beats=plan['beats'];files=load('assets99.json')
 binding(plan,files)
 audit([r['source'] for r in files.values()])
 if beats[0]['f']!=0 or any(b['f']-a['f']<36 for a,b in zip(beats,beats[1:])) or beats[-1]['f']>n-36:raise ValueError('Invalid shot span')
 for q in plan['captions']:
  if not 1<=len(q['words'])<=5 or not 0<=q['at']<q['end']<=n:raise ValueError('Check captions')
 plan['images']={}
 from collections import Counter
 report=[]
 for prop in ('size','light','move','anchor','join','layout','cast','soft'):
  counts=Counter(str(b.get(prop)) for b in beats)
  if len(beats)>=4 and max(counts.values())>=.79*len(beats):report.append('Review recurring '+prop+' '+str(counts))
 P('review').mkdir(exist_ok=True);output('review/repeat99.json',report)
 for line in report:print(line)
 for i,b in enumerate(beats):
  k=b['subject'];r=files[k]
  if sha(r['file'])!=r['hash']:raise ValueError('Reprocess changed photo '+k)
  if k in plan['images'] and not b.get('callback'):raise ValueError('Unmotivated duplicate '+k)
  if b['size']>1.4*r['w']:print('Check resolution at maximum zoom',k)
  if i and b['move']==beats[i-1]['move'] and b['size']==beats[i-1]['size']:print('Check repetition at',b['f'])
  plan['images'][k]=url(r['file'],'image/png')
  if b.get('secondary'):
   sid=b['secondary']['id'];plan['images'][sid]=url(files[sid]['file'],'image/png')
 fonts=S/'assets/v2/fonts'
 plan['fonts']={k:url(fonts/v,'font/ttf') for k,v in dict(pop='Poppins-ExtraBold.ttf',viet='BeVietnamPro-ExtraBold.ttf',serif='Lora-Italic.ttf',label='SpaceGrotesk.ttf',sub='Manrope.ttf').items()}
 if os.getenv('THANMD'):plan['fonts']['sub']=url(os.environ['THANMD'],'font/ttf')
 P('review').mkdir(exist_ok=True)
 dst=P(path).with_suffix('.mp4')
 if P(path).name=='film99.json':
  locked=load('review/lock99.json')
  for name,val in locked.items():
   if sha(name)!=val:raise ValueError('Changed input '+name+'; run direct99.py bind')
  if not preview:
   from stage10 import check_frames
   check_frames(plan,sha(path),sha(S/'assets/press99.js'))
   if not P('review/preview99.json').is_file() or load('review/preview99.json')!=[sha(path),sha('assets99.json'),sha(S/'assets/press99.js')]:raise ValueError('Review the current preview first')
 if not preview:
  if dst.exists():raise FileExistsError(dst)
  audio(plan,n)
 with sync_playwright() as pw:
  try:br=pw.chromium.launch(channel='chrome',headless=True,args=['--enable-gpu'])
  except Exception:br=pw.chromium.launch(headless=True,args=['--enable-gpu'])
  page=br.new_page();page.set_content('<canvas width=1080 height=1920></canvas>')
  page.add_script_tag(path=str(S/'assets/press99.js'));page.evaluate('p=>window.init99(p)',plan)
  if not preview:
   gpu=not sp.call('ffmpeg -v error -f lavfi -i color=s=1080x1920:r=30 -frames:v 1 -c:v h264_nvenc -f null -'.split())
   enc='h264_nvenc -preset p5 -rc vbr -maxrate 20M -bufsize 30M' if gpu else 'libx264 -preset veryfast'
   cmd='ffmpeg -nostdin -v error -f image2pipe -vcodec mjpeg -framerate 30 -i - -i mix.wav -vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1 -c:v '+enc+' -profile:v main -level:v 4.0 -bf 1 -b:v 15M -pix_fmt yuv420p -fps_mode cfr -video_track_timescale 30 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -ar 44100 -ac 2 -b:a 256k -movflags +faststart'
   print(enc,flush=True);credits=' | '.join(dict.fromkeys(files[b['subject']]['source']['credit']+' '+files[b['subject']]['source'].get('url','') for b in beats if files[b['subject']]['source']['kind']=='web'))
   proc=sp.Popen(cmd.split()+['-metadata','comment='+credits+' | Adapted in monochrome; CC BY-SA 4.0 where marked https://creativecommons.org/licenses/by-sa/4.0/',str(dst)],stdin=sp.PIPE)
  key={min(n-1,b['f']+j) for b in beats for j in [-5,0,6,18] if b['f']+j>=0}
  key.update(b['f']+j for b in beats[1:] for j in (-2,-1,1,2) if 0<=b['f']+j<n)
  key.update(m['frame']+j for b in beats for m in b['marks10'] for j in (-3,0,4,11) if 0<=m['frame']+j<n)
  sig=hashlib.sha256((S/'assets/press99.js').read_bytes()+br.version.encode()+P(__file__).read_bytes())
  for name in (path,'assets99.json'):sig.update(P(name).read_bytes())
  for font in plan['fonts'].values():sig.update(font.encode())
  identity=sig.hexdigest()
  meta=P('review/cache5.json')
  cache=load(meta) if meta.is_file() else {}
  hashes=cache.get('frames',{}) if cache.get('identity')==identity else {}
  reused=0
  try:
   for f in sorted(key) if preview else range(n):
    saved=P('review')/(dst.stem+'-%04d.jpg'%f)
    if f in key and saved.is_file() and hashes.get(str(f))==sha(saved):
     jpg=saved.read_bytes();reused+=1
    else:
     jpg=base64.b64decode(page.evaluate('i=>frame99(i)',f))
     if f in key:
      saved.write_bytes(jpg);hashes[str(f)]=sha(saved)
    if not preview:proc.stdin.write(jpg)
  finally:
   br.close()
   if not preview:proc.stdin.close();rc=proc.wait()
  output(meta,dict(identity=identity,frames=hashes))
  print('Reused validated JPEGs:',reused,flush=True)
  if preview:
   from stage10 import review_template
   review_template(plan,sha(path),sha(S/'assets/press99.js'))
   output('review/preview99.json',[sha(path),sha('assets99.json'),sha(S/'assets/press99.js')])
  if not preview:
   if rc:raise RuntimeError('Encoder failed')
   meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dst)]))
   v=meta['streams'][0];assert int(v['nb_frames'])==n and v['avg_frame_rate']=='30/1' and v['width']==1080 and v['height']==1920 and len(meta['streams'])==2
   output('review/'+dst.stem+'-probe.json',meta)
   print('Rendered',dst,n,sha(dst))
if __name__=='__main__':render(sys.argv[1],'--preview' in sys.argv)
