"""Use the selected dry Gap5 take as the speaker anchor for every new line."""
from pathlib import Path as P
import os,sys,hashlib,json,subprocess as sp,re
S=P(__file__).resolve().parents[1]
ref=S/'assets/Gap5.wav'
preset=json.loads((S/'assets/gap5.json').read_text(encoding='utf8'))
# time compression, stress dB, pause after phrase in milliseconds, acting cue
styles={
 'snap':(1.20,3.8,225,'Sudden alarm, sharp first consonant, cut the last word short'),
 'heated':(1.18,3.7,215,'Furious disbelief at a mistake, intensify on the last beat, no breathy onset'),
 'challenge':(1.16,3.4,255,'Rapid incredulous challenge, rising question then a short breath'),
 'drive':(1.15,3.0,210,'Race against the clock, short clipped beats, forward resonance'),
 'price':(1.05,2.8,290,'Project each digit and unit clearly in one breath, authoritative'),
 'reassure':(1.10,2.6,230,'Firm certainty, confident contrast, still projected'),
 'delight':(1.14,3.1,215,'Bright sudden discovery, punch the benefit'),
 'slam':(1.13,3.8,260,'Explosive decisive command, hard stop, full voice through final word')}
def prepare():
 root=os.getenv('MV93_VOX_HOME')
 roots=[P(root)] if root else [S/'model',P('D:/AntigravityPlugins/motion-video-9-1/skills/motion-video-9-1/library/voxcpm2-nam-bac/model'),*sorted((P.home()/'.cache/huggingface/hub/models--openbmb--VoxCPM2/snapshots').glob('*'))]
 model=next((d for r in roots for d in (r,r/'model') if all((d/f).is_file() for f in ('model.safetensors','audiovae.pth','config.json','tokenizer.json')) and (d/'model.safetensors').stat().st_size>4000000000 and (d/'audiovae.pth').stat().st_size>300000000),None)
 if not model:raise SystemExit('Set MV93_VOX_HOME to the existing VoxCPM2 model directory. See references/39-gap5.md. No download started.')
 run=os.getenv('MV93_VOX_PYTHON')
 candidates=[P(run)] if run else [P('D:/MotionVideo91-runtime/.vox/Scripts/python.exe'),P('.vox')/('Scripts/python.exe' if os.name=='nt' else 'bin/python'),P(sys.executable)]
 env=dict(os.environ,VOX=str(model.resolve()),HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',OMP_NUM_THREADS='6',MKL_NUM_THREADS='6',PYTHONDONTWRITEBYTECODE='1')
 probe="import importlib.util as u,importlib.metadata as m;assert all(u.find_spec(k) for k in ('torch','torchaudio','voxcpm','soundfile','numpy','scipy')) and m.version('voxcpm')=='2.0.3'"
 py=next((p.resolve() for p in candidates if p.is_file() and not sp.call([str(p),'-B','-c',probe],env=env,stderr=sp.DEVNULL)),None)
 if not py:raise SystemExit('Set MV93_VOX_PYTHON to VoxCPM2 Python or use setup_voice93.py. See references/39-gap5.md.')
 return py,env
def jobs(lines):
 batch={};paths=[]
 anchor=hashlib.sha256(ref.read_bytes()).hexdigest()
 if anchor!=preset['sha256']:raise ValueError('Gap5 reference changed')
 for x in lines:
  if not re.fullmatch(r'[a-zA-Z0-9_-]+',x['id']) or not x['tts'].strip() or re.search(r'[\[\]<>()]',x['tts']):raise ValueError('Invalid id or spoken commands')
  e=x.get('emotion','drive')
  if e=='snap' and len(x['tts'].split())>7:e='drive'
  d=preset['direction'].replace('panicked and breathless','urgent but steady')+'. '+styles[e][3]+'. Intense and urgent, crisp Vietnamese tones. Strong connected speech, smooth breath control. No hesitation, repeated syllables, gasping, whisper or pauses within phrases.'
  job=dict(text=x['tts'],direction=d,seed=8341+int(x.get('take',1))-1,reference_sha256=anchor,engine='VoxCPM2-Gap5-6steps-cfg2')
  key=hashlib.sha256(json.dumps(job,sort_keys=True).encode()).hexdigest()[:28]
  path='audio/'+key+'.wav';paths.append(path)
  if not P(path).exists():batch[key]=dict(job,id=key)
 return list(batch.values()),paths
def synth(batch,py,env):
 p=P('review/jobs93.json')
 p.write_text(json.dumps(batch,ensure_ascii=False,indent=2),encoding='utf8')
 if batch:sp.run([str(py),'-B','-X','utf8',str(S/'scripts/vox93.py'),str(p)],env=env,check=True)
def tighten(a):
 import numpy as np
 # Only shorten the middle of long, genuinely quiet regions. Keep protected edges.
 n=len(a)//240
 if n<20:return a
 peak=np.max(abs(a[:n*240].reshape(-1,240)),axis=1)
 silent=peak<min(.004,float(peak.max())*.012)
 edges=np.flatnonzero(np.diff(np.r_[0,silent,0])).reshape(-1,2)
 out=[];start=0
 for l,r in edges:
  if r-l<19:continue
  end=(l+6)*240;next_start=(r-6)*240
  part=a[start:end].copy();part[-72:]*=np.linspace(1,0,72)
  out.append(part);start=next_start;a[start:start+72]*=np.linspace(0,1,72)
 return np.concatenate(out+[a[start:]]) if out else a