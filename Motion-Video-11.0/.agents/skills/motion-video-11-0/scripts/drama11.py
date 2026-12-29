"""VoiceStudio 2d3d506, Fish Drama 3 only. Run client and local server in separate processes."""
import os,sys,json,hashlib,re,subprocess as sp,time,socket,urllib.request as url,urllib.error,base64,tempfile,wave,secrets
from pathlib import Path as P
DEFAULT=P('D:/MotionVideo11-runtime')
ROOT=P(os.getenv('MV11_FISH_HOME',str(DEFAULT if DEFAULT.is_dir() else P.home()/'.cache/MGV/Fish3'))).expanduser().resolve()
MODEL=ROOT/'drama-3-backbone-8bit-experts-Q2_K.gguf'
BIN=ROOT/('audiocpp_server.exe' if os.name=='nt' else 'audiocpp_server')
A=P(__file__).resolve().parents[1]/'assets'
REF=A/'Nam11.wav'
META=json.loads((A/'nam11.json').read_text('utf8'))
ENGINE='VoiceStudio-audiocpp-drama3-Q2_K-Nam11'
def prepare():
 for p in (BIN,MODEL,ROOT/'VoiceStudio/backend/engines/audiocpp/drama3.py',REF):
  if not p.is_file():raise FileNotFoundError(p)
 if MODEL.stat().st_size!=17053647360:raise ValueError('Incomplete GGUF')
 if hashlib.sha256(REF.read_bytes()).hexdigest()!=META['sha256']:raise ValueError('Changed Nam11 reference')
 return sys.executable,os.environ.copy()
def jobs(lines):
 batch={};paths=[];script=[]
 for row in lines:
  text=row['tts'].strip()
  if not text or re.search(r'[\[\]<>]',text):raise ValueError('Keep tags separate from tts')
  words=text.split()
  cues=row.get('fish11',[])
  if not cues or cues[0][0]!=0:raise ValueError('Direct the first word using fish11')
  last=-1
  for pos,tag in cues:
   if not last<pos<len(words) or not re.fullmatch(r'[a-z][a-z ,\-]{1,45}',tag):raise ValueError(cues)
   words[pos]='['+tag+'] '+words[pos];last=pos
  job=dict(text=' '.join(words),engine=ENGINE,ref=META['sha256'],seed=int(row.get('seed10',963))+int(row.get('take',1))-1)
  key=hashlib.sha256(json.dumps(job,sort_keys=True).encode()).hexdigest()[:32]
  f=P('audio')/(key+'.wav');paths.append(str(f))
  script.append(dict(id=row['id'],spoken=text,tagged=job['text'],file=str(f)))
  if f.is_file():
   try:
    with wave.open(str(f)) as w:
     if w.getnframes()<1 or not w.readframes(1):raise ValueError('Empty cache')
   except (wave.Error,EOFError,ValueError):
    batch[key]=dict(job,id=key)
  else:batch[key]=dict(job,id=key)
 P('review').mkdir(exist_ok=True)
 P('review/drama11.json').write_text(json.dumps(script,ensure_ascii=False,indent=2),'utf8')
 return list(batch.values()),paths
def route():
 devices=json.loads(sp.check_output([str(BIN),'--list-devices','--json'],timeout=40))['devices']
 gpu=[d for d in devices if d['backend']=='cuda' and d['memory']['total_bytes']>=8*1024**3 and d['memory']['free_bytes']>=7*1024**3]
 if gpu and os.getenv('MV11_DEVICE','auto')!='cpu':
  d=max(gpu,key=lambda d:d['memory']['free_bytes'])
  return 'cuda',d['index'],int(d['memory']['free_bytes']/1024**3)
 if not any(d['backend']=='cpu' for d in devices):raise RuntimeError('Need CPU portable runtime or supported CUDA GPU')
 return 'cpu',0,0
def build(folder):
 sys.path.insert(0,str(ROOT/'VoiceStudio/backend'))
 from engines.audiocpp import build_server_config,build_speech_payload
 from engines.audiocpp.drama3 import _options
 spec=json.loads((folder/'jobs.json').read_text('utf8'))
 backend,index,gb=route()
 config=build_server_config(backend=backend,device=index,model_id=spec['id'],family='fish_drama3',model_path=str(MODEL),port=spec['port'])
 config['threads']=min(4 if (os.cpu_count() or 4)<=12 else 8,config['threads'])
 opts=_options(gb,backend);opts['moe_disk_expert_read_threads']=2 if backend=='cpu' else 4
 print('VoiceStudio Drama 3',backend,index,config['threads'],'threads',len(spec['batch']),'takes',flush=True)
 config['models'][0]['session_options']=opts
 payloads=[]
 for j in spec['batch']:
  p=build_speech_payload(model_id=spec['id'],text=j['text'],ref_audio=str(REF),ref_text=META['text'],seed=j['seed'])
  p['max_tokens']=max(110,min(640,len(j['text'].split())*10+44))
  payloads.append(p)
 for name,obj in [('config',config),('requests',payloads)]:
  (folder/(name+'.json')).write_text(json.dumps(obj),'utf8')
def synth(batch,py,env):
 if not batch:print('Using cached Drama 3 audio');return
 P('audio').mkdir(exist_ok=True);P('review').mkdir(exist_ok=True)
 with (ROOT/'motion11.lock').open('a+b') as lock:
  if os.name=='nt':
   import msvcrt,ctypes as c
   lock.seek(0)
   try:msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
   except OSError:raise RuntimeError('A Motion Video Drama 3 batch is already running')
   info=(c.c_ulonglong*8)();info[0]=64
   for i in range(31):
    if not c.windll.kernel32.GlobalMemoryStatusEx(c.byref(info)) or (info[2]>=8*1024**3 and info[4]>=10*1024**3):break
    if i==0:print('Waiting for 8 GiB available RAM and 10 GiB commit headroom',flush=True)
    if i==30:raise RuntimeError('RAM pressure. Resume after other jobs finish.')
    time.sleep(10)
  else:
   import fcntl
   fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  _run(batch,py,env)
def _run(batch,py,env):
 with tempfile.TemporaryDirectory() as d,open('review/drama11.log','ab') as log:
  folder=P(d)
  with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
  name='fish-'+secrets.token_hex(8)
  (folder/'jobs.json').write_text(json.dumps(dict(id=name,port=port,batch=batch)),'utf8')
  sp.run([py,'-B',__file__,'--build',d],check=True,env=env)
  server=sp.Popen([str(BIN),'--config',str(folder/'config.json')],cwd=ROOT,stdout=log,stderr=sp.STDOUT,creationflags=getattr(sp,'BELOW_NORMAL_PRIORITY_CLASS',0)|getattr(sp,'CREATE_NO_WINDOW',0))
  base=f'http://127.0.0.1:{port}/v1/'
  local=url.build_opener(url.ProxyHandler({}))
  try:
   if os.name=='nt':
    import ctypes as c
    pri=c.c_ulong(3)
    c.windll.kernel32.SetProcessInformation(c.c_void_p(int(server._handle)),0,c.byref(pri),4)
   for _ in range(90):
    if server.poll()!=None:raise RuntimeError('See review/drama11.log')
    try:
     with local.open(base+'models',timeout=2) as r:
      if name in r.read().decode():break
    except OSError:pass
    time.sleep(1)
   else:raise TimeoutError('Drama 3 server')
   began=time.monotonic();budget=int(os.getenv('MV11_WINDOW','0'))
   for i,(j,p) in enumerate(zip(batch,json.loads((folder/'requests.json').read_text('utf8')))):
    if i and budget>0 and (time.monotonic()-began)*(1+1/i)>budget:
     print('RESUME_VOICE',len(batch)-i,'remaining. Run voice.py in the same folder.',flush=True)
     sys.exit(75)
    t=time.time()
    req=url.Request(base+'audio/speech',json.dumps(p).encode(),{'Content-Type':'application/json'})
    try:
     with local.open(req,timeout=2400) as r:data=json.load(r)
    except urllib.error.HTTPError as e:raise RuntimeError(e.read()[:900]) from e
    out=P('audio')/(j['id']+'.wav');tmp=out.with_suffix('.tmp')
    tmp.write_bytes(base64.b64decode(data['audio']))
    with wave.open(str(tmp)) as w:duration=w.getnframes()/w.getframerate()
    if duration<.2:raise ValueError('Empty take')
    tmp.replace(out);print(out,round(duration,2),round(time.time()-t,1),flush=True)
  finally:
   server.terminate();server.wait(timeout=15)
if __name__=='__main__':
 if sys.argv[1]=='--check':
  prepare()
  print('VoiceStudio Drama 3',ROOT,route())
  with tempfile.TemporaryDirectory() as tmp:
   folder=P(tmp)
   (folder/'jobs.json').write_text(json.dumps(dict(id='check',port=17862,batch=[])))
   build(folder)
 elif sys.argv[1]=='--build':build(P(sys.argv[2]))
 else:
  batch,_=jobs(json.loads(P(sys.argv[1]).read_text('utf-8-sig'))['lines'])
  synth(batch,*prepare())
