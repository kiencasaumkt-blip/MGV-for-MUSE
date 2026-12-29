"""Vietnamese speech. All processing BEFORE alignment except gain. No global pitch scaling."""
import numpy as np, re, json, hashlib
from pathlib import Path
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def trim_silence(a,phrase):
 # 24k mono, remove only the centre of confirmed low-energy runs.
 x=np.asarray(a,dtype=np.float32);frames=x[:len(x)//240*240].reshape(-1,240)
 if len(frames)<20:return x,[]
 peak=np.max(abs(frames),axis=1);rms=np.sqrt(np.mean(frames**2,axis=1))
 quiet=(peak<max(.00015,.012*max(peak))) & (rms<max(.00008,.0036*max(peak)))
 limits=np.flatnonzero(np.diff(np.r_[0,quiet,0])).reshape(-1,2)
 parts=[];log=[];last=0
 for l,r in limits:
  if l==0 or r==len(frames) or r-l<21:continue
  # Keep a little air on either side. Preserve intentional pauses when marked.
  ms=(l+r)*5
  if any(lo<=ms<=hi for lo,hi in phrase.get('breath_ms',[])):continue
  keep=16 if phrase.get('emotion') in ('price','reassure') else 13
  left=(l+keep//2)*240;right=(r-keep+keep//2)*240
  if right-left<720:continue
  part=x[last:left].copy();part[-96:]*=np.linspace(1,0,96);parts.append(part)
  x=x.copy();x[right:right+96]*=np.linspace(0,1,96);last=right
  log.append([int(l*10),int(r*10),int(keep*10)])
 parts.append(x[last:])
 return np.concatenate(parts),log
def contour(a,phrase):
 # small phrase-level gain rides, no change in samples or lexical tones
 curves={'challenge':[0,-.4,.5,1.25],'snap':[1.2,.7,-.1,-.5],'heated':[0,.8,1.3,0],'drive':[0,.35,.7,.4],'reassure':[.7,.3,.2,-.5],'price':[0,.6,.5,.1],'slam':[0,.4,1.4,.5],'delight':[0,1.15,.5,.7]}
 y=np.interp(np.linspace(0,3,len(a)),np.arange(4),curves[phrase['emotion']])
 return np.float32(a*10**(y/20))
def balance(a):
 # normalize active speech, not each peak. Soft clip only rare overs.
 e=a[:len(a)//240*240].reshape(-1,240);active=e[np.max(abs(e),axis=1)>.018*np.max(abs(e))]
 if not len(active):raise ValueError('No active speech')
 gain=.167/max(1e-6,float(np.sqrt(np.mean(active**2))))
 y=a*gain;v=np.abs(y)
 return np.float32(np.sign(y)*np.where(v<.76,v,.76+.18*np.tanh((v-.76)/.18)))
def require_voice():
 m=json.loads(Path('review/voice9.json').read_text('utf8'))
 if m.get('engine')!='VoiceStudio-audiocpp-drama3-Q2_K-Nam11' or m['speaker']!='Nam11' or m['voice_hash']!=digest('audio/voice.wav') or m['cue_hash']!=digest('cues.json') or m['config_hash']!=digest('voice.json'):raise ValueError('Changed voice. Run voice.py.')
 bad=[r['id'] for r in m['lines'] if r['status']!='directed' or r.get('clipped') or r.get('unexpected_pause')]
 if bad:raise ValueError('Retake or correct word_ms and stress for '+str(bad))
 cues=json.loads(Path('cues.json').read_text('utf-8-sig'))['lines']
 suspect=[(l['id'],w['text']) for l in cues for w in l['subtitle_words'] if set(w['method'])&{'review','substitution','forced'}]
 if suspect:raise ValueError('Check full pronunciation and correct timestamps after listening: '+str(suspect))
 from subtitle_words import norm
 spoken={l['id']:norm(l['speech']) for l in cues}
 path=Path('review/listen10.json')
 if not path.exists():raise ValueError('Listen to real audio; create review/listen10.json according to 03 in director10')
 log=json.loads(path.read_text('utf-8-sig'))
 if log.get('hash')!=m['voice_hash']:raise ValueError('Listen to this take')
 for row in m['lines']:
  note=log.get('lines',{}).get(row['id'],{})
  if norm(note.get('heard',''))!=spoken[row['id']] or len(note.get('expression','').strip())<8 or note.get('retake') is not False:raise ValueError('Missing listening evidence '+row['id'])
 return m
