"""Nam11 direction, timing and sample-locked stress."""
import os,sys,subprocess as sp,json,re,hashlib,venv
from pathlib import Path as P
os.environ.update(OPENBLAS_NUM_THREADS='1',HF_HUB_DISABLE_XET='1',HF_HUB_DOWNLOAD_TIMEOUT='120')
import numpy as np,soundfile as sf
from align92 import Aligner
from delivery10 import trim_silence,contour,balance
from subtitle_words import absolute,align_line,need_force,norm,parts
from direct9 import sha,load,dump,check
from gap93 import styles
from drama11 import prepare,jobs,synth,MODEL
def direct(a,subs,x,style):
 t=np.arange(len(a))/24000
 level=np.zeros_like(t)
 target=norm(x.get('stress',''));ranges=[]
 if target:
  for i in range(len(subs)):
   z=''
   for j in range(i,len(subs)):
    z+=norm(''.join(subs[j]['source']))
    if z==target:ranges.append((i,j));break
    if len(z)>=len(target):break
 k=x.get('occurrence',1)-1
 if not (0<=k<len(ranges)) or (len(ranges)>1 and 'occurrence' not in x):return a,'check stress'
 i,j=ranges[k]
 if any(set(w['method'])&{'review','substitution','forced'} for w in subs[i:j+1]):return a,'check alignment'
 lo,hi=subs[i]['start'],subs[j]['end']
 if hi-lo<.055:return a,'check duration'
 def ramp(v):u=np.clip(v,0,1);return u*u*(3-2*u)
 shape=ramp((t-lo+.045)/.09)*ramp((hi+.05-t)/.10)
 level=style[1]*shape-1.1*ramp((t-lo+.18)/.05)*(1-ramp((t-lo+.09)/.055))
 return a*10**(level/20),'directed'
def main():
 py,env=prepare()
 if '--setup' in sys.argv:
  sp.run([py,'-B',str(P(__file__).with_name('drama11.py')),'--check'],check=True);return
 cfg=load('voice.json');ls=cfg['lines'];speaker=cfg.get('speaker','Nam11')
 check(ls and len({x['id'] for x in ls})==len(ls) and speaker=='Nam11','Use distinct IDs and Nam11')
 P('audio').mkdir(exist_ok=True);P('review').mkdir(exist_ok=True)
 from pronounce101 import normalize
 for x in ls:
  check(re.fullmatch(r'[A-Za-z0-9_-]{1,72}',x['id']),'Invalid line id')
  normalize(x)
  check(x.get('emotion') in styles and x.get('stress','').strip(),'Missing emotion or stress: '+x['id'])
  if x.get('emotion')=='snap' and len(x['tts'].split())>7:
   print('Review long opening:',x['id'])
  check(x.get('emotion') in styles and x.get('acting99','').strip(),'Give each sentence a direction and a stress')
  check(not re.search(r'[.!?…]\s+',x['tts']),'Split complete sentences into separate takes, keep clauses connected.')
 check(cfg.get('source11','').strip(),'Preserve original script in source11 before rewriting')
 batch,paths=jobs(ls)
 # Only skip alignment when all inputs and generated audio/timing files match.
 state=P('review/voice-cache5.json')
 src=P(__file__).resolve().parent
 def fingerprint():
  files=[P('voice.json'),P('audio/voice.wav'),P('cues.json'),P('review/voice9.json'),P('review/drama11.json'),*map(P,paths)]
  files.extend(src/k for k in ('voice.py','drama11.py','gap93.py','align92.py','delivery10.py','pronounce101.py','subtitle_words.py'))
  files.extend([src.parent/'assets/nam11.json',src.parent/'assets/Nam11.wav'])
  files.extend(P('review')/(x['id']+suffix) for x in ls for suffix in ('-dry.wav','-directed.wav'))
  return [sha(f) if f.is_file() else None for f in files]+[sha('review/heard101.json') if P('review/heard101.json').is_file() else 'no-corrections']
 if not batch and state.is_file():
  current=fingerprint()
  if None not in current and load(state)==current:
   print('Verified cached Fish audio and alignment. Keep the existing listening review.');return
 synth(batch,py,env)
 reader=Aligner('vi');arr=[];lines=[];reviews=[];pos=0
 for x,path in zip(ls,paths):
  e=x.get('emotion','drive');style=styles[e]
  tempo=x.get('rate9',1.0);gap=max(190,x.get('gap9',style[2])) if re.search(r'[.!?…][”’\x22]*$',x['tts'].strip()) else x.get('gap9',90)
  check(.94<=tempo<=1.18 and 65<=gap<=600,'Check rate9/gap9')
  a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',path,'-af','atempo='+str(tempo),'-ar','24000','-ac','1','-f','f32le','-']),'<f4')
  ix=np.flatnonzero(abs(a)>.005);check(len(ix)>0,'Silent take')
  a=a[max(0,ix[0]-600):ix[-1]+900].copy()
  a,shortened=trim_silence(a,x)
  def protected(l,r):
   pos=(l+r)/2
   for start,end,kept in shortened:
    if pos>start:pos+=end-start-kept
   return any(lo<=pos<=hi for lo,hi in x.get('breath_ms',[]))
  windows=a[:len(a)//240*240].reshape(-1,240)
  quiet=np.max(abs(windows),axis=1)<max(.001,.009*np.max(abs(a)))
  edges=np.flatnonzero(np.diff(np.r_[0,quiet,0])).reshape(-1,2)
  pauses=[[int(l*10),int(r*10)] for l,r in edges if r-l>=21 and l>0 and r<len(quiet)]
  a=a*(.84/max(.001,np.max(abs(a))))
  f=P('review')/(x['id']+'-dry.wav');sf.write(f,a,24000,subtype='PCM_24')
  words=reader.words(f,a) if 'word_ms' not in x else [];mismatch=need_force(x,words) and 'word_ms' not in x
  alt_used=False
  if mismatch and 'word_ms' not in x:
   from difflib import SequenceMatcher
   alt=reader.onset_check(f,a)
   def match(ws):return SequenceMatcher(None,[norm(t) for t in x['tts'].split()],[norm(w['text']) for w in ws],autojunk=False).ratio()
   if match(alt)>match(words):
    words=alt;alt_used=True;mismatch=need_force(x,words)
  forced=reader.forced(f,a,x) if mismatch and 'word_ms' not in x and len(words)!=len(x['tts'].split()) else []
  subs=align_line(x,words,forced,len(a)/24000)
  evidence=P('review')/'heard101.json'
  confirmed=load(evidence).get(x['id'],{}) if evidence.is_file() else {}
  if confirmed.get('dry')==sha(f):
   for z in subs:
    if norm(z['text']) in ('muse','token','email') and z['text'] in confirmed.get('terms',[]) and all(i in ('asr','substitution') for i in z['method']) and z['end']-z['start']>=.07:
     z['method']=['manual']*len(z['source'])
  y,status=direct(a,subs,x,style)
  check(np.isfinite(y).all(),'Invalid audio')
  y=balance(contour(y,x))
  sf.write(P('review')/(x['id']+'-directed.wav'),y,24000,subtype='PCM_24')
  start=pos/24000;end=(pos+len(y))/24000
  lines.append(dict(id=x['id'],speech=x['tts'],start=start,end=end,frame=round(start*30),caption=x.get('caption',''),stress=x.get('stress',''),subtitle_words=absolute(subs,start,len(y)/24000),words=[dict(w,start=w['start']+start,end=w['end']+start) for w in words]))
  reviews.append(dict(id=x['id'],status=status,asr=' '.join(w['text'] for w in words),emotion=e,second_pass=alt_used,pauses_ms=pauses,shortened_ms=shortened,unexpected_pause=any(not protected(l,r) for l,r in pauses),clipped=bool(abs(y).max()>=.995),review=bool(pauses or alt_used or mismatch or status!='directed' or any('review' in z['method'] for z in subs)),tempo=tempo,gap_ms=gap))
  pause=round(gap*24);arr.extend([y,np.zeros(pause)]);pos+=len(y)+pause
 sf.write('audio/voice.wav',np.concatenate(arr),24000,subtype='PCM_24')
 dump('cues.json',dict(fps=30,frames=(pos+799)//800,seconds=pos/24000,lines=lines))
 dump('review/voice9.json',dict(engine='VoiceStudio-audiocpp-drama3-Q2_K-Nam11',speaker=speaker,lines=reviews,voice_hash=sha('audio/voice.wav'),config_hash=sha('voice.json'),cue_hash=sha('cues.json')))
 dump('review/terms101.template.json',{x['id']:dict(dry=sha(P('review')/(x['id']+'-dry.wav')),terms=[]) for x in ls})
 dump('review/retake94.json',[dict(id=r['id'],next_take=int(x.get('take',1))+1,asr=r['asr'],pauses_ms=r['pauses_ms']) for x,r in zip(ls,reviews) if r['review']])
 print('Voice:',len(reviews),'lines. Check review/voice9.json:',[x['id'] for x in reviews if x['review']])
 template=dict(hash=sha('audio/voice.wav'),lines={r['id']:dict(heard='',expression='',retake=None) for r in reviews})
 dump('review/listen10.template.json',template)
 dump(state,fingerprint())
if __name__=='__main__':main()