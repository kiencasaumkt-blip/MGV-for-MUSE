"""Bind a short film to actual aligned speech and review assets at delivery scale."""
from web99 import *
from collections import Counter
def bind():
 from delivery10 import require_voice
 from stage10 import compile_marks
 require_voice()
 c=load('cues.json');m=load('review/voice9.json')
 if m['voice_hash']!=sha('audio/voice.wav') or m['cue_hash']!=sha('cues.json') or m['config_hash']!=sha('voice.json'):raise ValueError('Re-align speech')
 if m['speaker']!='Nam11' or c['fps']!=30:raise ValueError('Nam11 30fps required')
 a=load('story99.json');lines={x['id']:x for x in c['lines']};captions=[]
 def at(anchor):
  id,i,expected=anchor;word=lines[id]['subtitle_words'][i]
  if word['text']!=expected or (set(word.get('method',[])) & {'review','substitution','forced'} and 'manual' not in word.get('method',[])):raise ValueError('Listen again '+id)
  return word['at']
 for x in c['lines']:
  words=x['subtitle_words'];j=0
  while j<len(words):
   end=min(j+5,len(words))
   for h in range(j+2,end):
    if words[h-1]['text'].endswith((',',';','!','?','.')):end=h;break
   group=words[j:end];stop=words[end]['at'] if end<len(words) else min(c['frames'],max(group[-1]['at']+1,round(30*x['end'])))
   captions.append(dict(at=group[0]['at'],end=stop,words=[[z['at'],z['text']] for z in group]));j=end
 for j,b in enumerate(a['beats']):
  f=at(b['cue']);b['hit']=f;b['f']=max(0,f-b.get('lead',3)) if j else 0
  if b.get('arrival'):b['flight']=at(b['arrival'])-b['f']+3
  if b.get('flight',1)<1:raise ValueError('Arrival before start')
  for k in ['intent','action','join','subject','title','move','reject']:
   if not b.get(k):raise ValueError('Missing '+k)
 a.update(voice=[dict(file='audio/voice.wav',at=0)],frames=c['frames'],captions=captions)
 compile_marks(a,at)
 output('film99.json',a)
 output('review/lock99.json',{k:sha(k) for k in ['film99.json','audio/voice.wav','cues.json','voice.json','story99.json','assets99.json','sources99.json']})
def auditfilm(f):
 import subprocess as sp,numpy as np
 from master93 import meter
 p=P(f);a=load(p.with_suffix('.json'));n=a['frames'];signals=[];last=None;frames=0
 with sp.Popen(['ffmpeg','-v','error','-i',f,'-an','-vf','scale=180:320,format=gray','-f','rawvideo','-'],stdout=sp.PIPE) as proc:
  while True:
   b=proc.stdout.read(57600)
   if not b:break
   im=np.frombuffer(b,np.uint8).reshape(320,180).astype(float)
   if last is not None:
    d=abs(im[40:225]-last[40:225]).mean()
    if d<.025 or d>43:signals.append([frames,round(float(d),2)])
   last=im;frames+=1
 if proc.returncode or frames!=n:raise ValueError('Frame count mismatch')
 I,tp=meter(p);output('review/'+p.stem+'-audit.json',dict(reviewFrames=signals,frames=n,lufs=I,truePeak=tp))
 print(n,'frames, inspect jumps/holds',signals[:15],I,tp)
 if tp>-1 or abs(I+10.3)>1:raise ValueError('Review loudness')
if __name__=='__main__':
 if sys.argv[1]=='bind':bind()
 else:auditfilm(sys.argv[1])
