"""Loud, sample-locked stereo master. All gain trials start from original float stems."""
from pathlib import Path
import json,re,subprocess as sp
import numpy as np,soundfile as sf
TARGET=-10.3
def meter(p):
 s=sp.run(['ffmpeg','-nostdin','-hide_banner','-nostats','-i',str(p),'-vn','-af','ebur128=peak=true','-f','null','-'],check=True,stderr=sp.PIPE).stderr.decode('utf8','replace')
 return [float(re.findall(k,s)[-1]) for k in (r'I:\s+(-?[0-9.]+) LUFS',r'Peak:\s+(-?[0-9.]+) dBFS')]
def finish(mix,n):
 if mix.shape!=(n,2) or not np.isfinite(mix).all():raise ValueError('Malformed mix')
 src='audio/premix.wav'
 sf.write(src,mix,48000,subtype='FLOAT')
 before=meter(src);gain=TARGET-before[0];runs=[]
 if not -55<before[0]<10:raise ValueError('Check silent or too short master')
 for i in range(3):
  gain=float(np.clip(gain,-15,11))
  chain=f'volume={gain}dB,aresample=192000,alimiter=limit=0.805:level=false:latency=true:attack=4:release=65,aresample=48000,apad,atrim=end_sample={n}'
  sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-af',chain,'-c:a','pcm_s24le','mix.wav'],check=True)
  I,tp=meter('mix.wav');runs.append(dict(gain_db=gain,lufs=I,dbtp=tp))
  if abs(I-TARGET)<.35:break
  gain+=TARGET-I
 Path('review/master93.json').write_text(json.dumps(dict(target=TARGET,input_lufs=before[0],runs=runs,samples=n),indent=2),encoding='utf8')
 if abs(I-TARGET)>1 or tp>-1.5 or sf.info('mix.wav').frames!=n:raise ValueError('Remix required. Inspect review/master93.json')
 print('Master:',I,'LUFS',tp,'dBTP')