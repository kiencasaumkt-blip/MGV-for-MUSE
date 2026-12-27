"""Gap5 direction, timing and sample-locked stress."""
import os,sys,subprocess as sp,json,re,hashlib,venv
from pathlib import Path as P
os.environ.update(OPENBLAS_NUM_THREADS='1',HF_HUB_DISABLE_XET='1',HF_HUB_DOWNLOAD_TIMEOUT='120')
import numpy as np,soundfile as sf
from align92 import Aligner
from subtitle_words import absolute,align_line,need_force,norm,parts
from direct9 import sha,load,dump,check
from gap93 import prepare,jobs,synth,styles,tighten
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
  print('VoxCPM2 Gap5',py,env['VOX']);return
 cfg=load('voice.json');ls=cfg['lines'];speaker=cfg.get('speaker','Gap5')
 check(ls and len({x['id'] for x in ls})==len(ls) and speaker=='Gap5','Use distinct IDs and Gap5')
 P('audio').mkdir(exist_ok=True);P('review').mkdir(exist_ok=True)
 for x in ls:
  check(x.get('emotion','drive') in styles and x.get('stress','').strip(),'Missing emotion or stress: '+x['id'])
  if x.get('emotion')=='snap' and len(x['tts'].split())>7:
   print('Long opening, using drive. Prefer splitting:',x['id']);x['emotion']='drive'
 batch,paths=jobs(ls)
 synth(batch,py,env)
 reader=Aligner('vi');arr=[];lines=[];reviews=[];pos=0
 for x,path in zip(ls,paths):
  e=x.get('emotion','drive');style=styles[e]
  tempo=x.get('rate9',style[0]);gap=max(190,x.get('gap9',style[2])) if re.search(r'[.!?…][”’\x22]*$',x['tts'].strip()) else x.get('gap9',80)
  check(1<=tempo<=1.30 and 65<=gap<=3000,'Check rate9/gap9')
  a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',path,'-af','atempo='+str(tempo),'-ar','24000','-ac','1','-f','f32le','-']),'<f4')
  ix=np.flatnonzero(abs(a)>.005);check(len(ix)>0,'Silent take')
  a=a[max(0,ix[0]-600):ix[-1]+900].copy()
  if e!='price' and x.get('tighten',False):a=tighten(a)
  windows=a[:len(a)//240*240].reshape(-1,240)
  quiet=np.max(abs(windows),axis=1)<max(.001,.009*np.max(abs(a)))
  edges=np.flatnonzero(np.diff(np.r_[0,quiet,0])).reshape(-1,2)
  pauses=[[int(l*10),int(r*10)] for l,r in edges if r-l>=21 and l>0 and r<len(quiet)]
  a=a*(.84/max(.001,np.max(abs(a))))
  f=P('review')/(x['id']+'-dry.wav');sf.write(f,a,24000,subtype='PCM_24')
  words=reader.words(f,a);mismatch=need_force(x,words)
  alt_used=False
  if mismatch and 'word_ms' not in x:
   from difflib import SequenceMatcher
   alt=reader.onset_check(f,a)
   def match(ws):return SequenceMatcher(None,[norm(t) for t in x['tts'].split()],[norm(w['text']) for w in ws],autojunk=False).ratio()
   if match(alt)>match(words):
    words=alt;alt_used=True;mismatch=need_force(x,words)
  forced=reader.forced(f,a,x) if mismatch and 'word_ms' not in x else []
  subs=align_line(x,words,forced,len(a)/24000)
  y,status=direct(a,subs,x,style)
  check(np.isfinite(y).all(),'Invalid audio')
  y=y*(.9/max(.01,np.max(abs(y))))
  sf.write(P('review')/(x['id']+'-directed.wav'),y,24000,subtype='PCM_24')
  start=pos/24000;end=(pos+len(y))/24000
  lines.append(dict(id=x['id'],speech=x['tts'],start=start,end=end,frame=round(start*30),caption=x.get('caption',''),stress=x.get('stress',''),subtitle_words=absolute(subs,start,len(y)/24000),words=[dict(w,start=w['start']+start,end=w['end']+start) for w in words]))
  reviews.append(dict(id=x['id'],status=status,asr=' '.join(w['text'] for w in words),emotion=e,second_pass=alt_used,pauses_ms=pauses,review=bool(pauses or alt_used or mismatch or status!='directed'),tempo=tempo,gap_ms=gap))
  pause=round(gap*24);arr.extend([y,np.zeros(pause)]);pos+=len(y)+pause
 sf.write('audio/voice.wav',np.concatenate(arr),24000,subtype='PCM_24')
 dump('cues.json',dict(fps=30,frames=(pos+799)//800,seconds=pos/24000,lines=lines))
 dump('review/voice9.json',dict(engine='VoxCPM2-Gap5',speaker=speaker,lines=reviews,voice_hash=sha('audio/voice.wav'),config_hash=sha('voice.json'),cue_hash=sha('cues.json')))
 dump('review/retake94.json',[dict(id=r['id'],next_take=int(x.get('take',1))+1,asr=r['asr'],pauses_ms=r['pauses_ms']) for x,r in zip(ls,reviews) if r['review']])
 print(reviews)
if __name__=='__main__':main()