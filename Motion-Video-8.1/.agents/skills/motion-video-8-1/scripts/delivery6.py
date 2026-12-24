"""Local Vietnamese performance controls. Times are seconds on each raw take."""
from pathlib import Path
import hashlib,json,re,sys,unicodedata,math
import numpy as np
from subtitle_words import align_line,need_force,absolute
import soundfile as sf
from scipy.signal import resample_poly
S=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(S/'library/prosody-lens/scripts'))
from prosody_analyze import frame_audio,rms_db,estimate_pitch_hz
# native speed, following pause in ms, phrase gain, stress gain, tail change in dB
ATTACK81={'snap':2.05,'challenge':1.45,'heated':1.55,'slam':1.75,'blast':1.65,'drive':.65,'verdict':.9}
STYLE={
 'snap':(1.115,115,3.,3.45,.1),'challenge':(1.07,145,1.95,3.1,.55),
 'heated':(1.12,95,2.25,3.05,-.25),'slam':(.995,205,2.3,3.2,.3),
 'blast':(1.065,150,2.8,3.1,-.05),'drive':(1.085,105,1.15,2.15,-.15),
 'verdict':(.975,180,1.8,2.55,-.1),
 'curious':(1.02,155,.2,1.7,.3),'surprise':(1.08,155,1.15,2.2,-.45),
 'warm':(.985,155,-.55,1.35,-.45),'delight':(1.055,145,.65,1.8,.15),
 'frustrated':(1.065,185,.45,2.0,-1.1),'hurt':(.94,235,-1.4,1.1,-1.3),
 'urgent':(1.11,100,1.0,1.9,-.45),'confide':(.955,185,-1.65,1.1,-.6),
 'explain':(1.025,120,-.25,1.25,-.25),'reassure':(.98,190,-.6,1.35,-.55),
 'reveal':(.965,170,.65,2.05,-.55),'price':(.96,200,.15,1.35,-.15),
 'invite':(1.015,380,.35,1.5,-.45),'neutral':(1.,135,0.,1.,0.)}
def mode(s):
 if 'emotion' in s:return s['emotion']
 d=s.get('direction','').casefold()
 for pat,name in [('quát chặn|quát gắt|bật gắt|chặn gấp','snap'),('hỏi vặn|vặn lại|chất vấn','challenge'),('cay cú|ức chế|bực tức|gằn giọng','heated'),('chốt đanh|chốt gọn|dằn từng chữ','slam'),('quát|hét|gọi lớn|uy lực','blast'),('dồn câu|dồn dập','drive'),('chốt mạnh|đanh thép','verdict'),('bất ngờ|ngạc nhiên|sửng sốt','surprise'),('giận|bực|khó chịu','frustrated'),('hờn|tủi|buồn','hurt'),('thì thầm|ghé gần|tâm sự','confide'),('gấp|khẩn','urgent'),('trấn an|yên tâm','reassure'),('tò mò|hỏi','curious'),('giá|đơn vị','price'),('chốt đơn|mời|cta','invite'),('vui|phấn khích','delight'),('thân mật|dịu|yêu thương','warm'),('bật mí|tiết lộ','reveal')]:
  if re.search(pat,d):return name
 return 'explain'
def direct_power81(cfg):
 # Local performance names are never inserted into the spoken text.
 lines=cfg.get('lines',[])
 if cfg.get('profile','power')=='power' and cfg.get('delivery81','heated')!='classic':
  for i,s in enumerate(lines):
   if s.get('emotion'):continue
   hint=mode(s)
   if hint in ('price','warm','reassure','confide','hurt','delight','surprise','snap','heated','challenge','slam'):
    s['emotion']=hint
   elif i==0:s['emotion']='snap'
   elif hint=='frustrated':s['emotion']='heated'
   elif hint=='curious' or s['tts'].rstrip().endswith('?'):s['emotion']='challenge'
   elif i==len(lines)-1 or hint in ('verdict','invite'):s['emotion']='slam'
   elif hint=='explain' and not s.get('direction'):s['emotion']='drive' if i%3==1 else 'explain'
   else:s['emotion']=hint
 elif cfg.get('profile','power')=='power' and lines and not lines[0].get('emotion'):
  lines[0]['emotion']='blast'
 return [direct(s) for s in lines]
def direct(s):
 s['emotion']=mode(s)
 if s['emotion'] not in STYLE:raise ValueError('Unknown emotion '+str(s['emotion']))
 speed,pause,gain,boost,tail=STYLE[s['emotion']]
 for key,val in [('speed',speed),('after_ms',pause),('level_db',gain),('emphasis_db',boost),('tail_db',tail),('stress','')]:s.setdefault(key,val)
 for key,lo,hi in [('level_db',-3,3),('emphasis_db',0,3.5),('tail_db',-2,1),('before_ms',0,550)]:
  if not lo<=s.get(key,0)<=hi:raise ValueError(s['id']+' '+key)
 return s
def tokens(t):
 numbers=dict(zip('0123456789','không một hai ba bốn năm sáu bảy tám chín'.split()))
 return [numbers.get(w,w) for w in re.findall(r'[^\W_]+',unicodedata.normalize('NFC',t).casefold(),re.UNICODE)]
def locate(s,words,duration):
 if 'stress_ms' in s:
  a,b=[float(i)/1000 for i in s['stress_ms']]
  if not 0<=a<b<=duration:raise ValueError(s['id']+' stress_ms outside take')
  return (a,b),'manual'
 needle=tokens(s['stress'])
 if not needle:return None,'unstressed'
 speech=tokens(re.sub(r'\[[^\]]*\]','',s['tts']))
 pairs=[(t,w) for w in words for t in tokens(w['text'])]
 def match(seq):return [j for j in range(len(seq)-len(needle)+1) if seq[j:j+len(needle)]==needle]
 hits=match([t for t,_ in pairs]);target=match(speech)
 nth=s.get('occurrence',1)-1
 if not target or len(hits)!=len(target) or not 0<=nth<len(hits):return None,'check_words'
 if len(hits)>1 and 'occurrence' not in s:return None,'ambiguous'
 j=hits[nth];region=[w for _,w in pairs[j:j+len(needle)]]
 a=max(0,region[0]['start']);b=min(duration,region[-1]['end'])
 if b-a<.045 or b-a>len(needle)*.68+.16 or min(w.get('probability',1) for w in region)<.36:return None,'uncertain'
 return (a,b),'asr'
def ease(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def shape(raw,s,sr,words):
 dur=len(raw)/sr;region,status=locate(s,words,dur)
 t=np.arange(len(raw),dtype=float)/sr
 db=s['level_db']+s['tail_db']*ease((t-dur*.72)/(.28*dur))
 boost=0.
 if region:
  a,b=region
  win=(t>=a)&(t<b)
  def active_level(x):
   size=round(sr*.02);x=x[:len(x)//size*size]
   return float(np.percentile(rms_db(x.reshape(-1,size)),78)) if len(x) else -100.
  contrast=active_level(raw[win])-active_level(raw[~win])
  boost=s['emphasis_db'] if (b-a)<.85*dur else 0.
  boost=max(0,boost-(.35 if s['emotion'] in ('blast','snap','slam') else .6)*max(0,contrast-2.5))
  db+=boost*ease((t-a+.045)/.065)*ease((b+.055-t)/.075)
 attack=0.
 if s['emotion'] in ATTACK81:
  # Shape the first voiced burst relative to the actual waveform, never the leading silence.
  k=max(1,int(sr*.012));env=np.sqrt(np.maximum(0,np.convolve(raw**2,np.ones(k)/k,'same')))
  hit=np.flatnonzero(env>=max(.003,float(np.percentile(env,92))*.32))
  if len(hit):
   onset=hit[0]/sr
   attack=ATTACK81[s['emotion']]
   if region and region[0]<onset+.18:attack*=.45
   db+=attack*ease((t-onset+.012)/.022)*(1-ease((t-onset-.095)/.17))
 # Slight pullback before the stressed phrase, never gate individual syllables.
 if region and boost>0 and s['emotion'] in ('heated','challenge','slam','snap') and region[0]>.23:
  a=region[0]
  db-=.85*ease((t-a+.19)/.06)*(1-ease((t-a+.105)/.06))
 y=(raw*10**(db/20)).astype('float32')
 dec=resample_poly(y,1,3).astype('float32')
 _,frames=frame_audio(dec,8000,45,15);energy=rms_db(frames)
 voiced=energy>max(-54,float(np.percentile(energy,95))-28)
 f0=[v for fr in frames[voiced] for v,c in [estimate_pitch_hz(fr,8000,65,385)] if v and c>=.4]
 span=round(float(12*np.log2(np.percentile(f0,90)/np.percentile(f0,10))),2) if len(f0)>=6 else None
 report=dict(id=s['id'],attack_db=round(attack,2),emotion=s['emotion'],stress=s['stress'],method=status,local_seconds=region,applied_db=round(boost,2),
  pitch_span_st=span,active_db=round(float(np.median(energy[voiced])),2) if voiced.any() else None,
  syllables_per_s=round(len(tokens(re.sub(r'\[[^\]]*\]','',s['tts'])))/dur,2),speed=s['speed'],after_ms=s['after_ms'],level_db=s['level_db'],tail_db=s['tail_db'])
 return y,report
class Aligner:
 def __init__(self,language):self.language=language;self.wh=None
 def model(self):
  if self.wh is None:
   from faster_whisper import WhisperModel
   self.wh=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
  return self.wh
 def forced(self,file,raw,s):
  from faster_whisper.tokenizer import Tokenizer
  from faster_whisper.audio import pad_or_trim
  text=re.sub(r'\[[^]]*\]','',s['tts']).strip()
  key=hashlib.sha256(file.read_bytes()+(self.language+text).encode()+b'force6').hexdigest()[:22]
  path=Path('audio')/('align-'+key+'.json')
  if path.exists():return json.loads(path.read_text(encoding='utf8'))
  wh=self.model()
  tok=Tokenizer(wh.hf_tokenizer,wh.model.is_multilingual,language=self.language,task='transcribe')
  x=resample_poly(raw,2,3).astype('float32')
  feat=wh.feature_extractor(x)
  ids=tok.encode(' '+text)
  if not ids or len(ids)>200 or len(x)>28*16000:return []
  enc=wh.encode(pad_or_trim(feat))
  result=wh.find_alignment(tok,[ids],enc,max(1,len(x)//160))
  words=[dict(text=w['word'].strip(),start=round(float(w['start']),3),end=round(float(w['end']),3),probability=round(float(w['probability']),3)) for w in (result[0] if result else [])]
  path.write_text(json.dumps(words,ensure_ascii=False),encoding='utf8')
  return words
 def words(self,file,raw):
  key=hashlib.sha256(file.read_bytes()+self.language.encode()+b'wh-small-v6').hexdigest()[:22]
  path=Path('audio')/('align-'+key+'.json')
  if path.exists():return json.loads(path.read_text(encoding='utf8'))
  segs,_=self.model().transcribe(resample_poly(raw,2,3).astype('float32'),language=self.language,word_timestamps=True,condition_on_previous_text=False,beam_size=3)
  words=[dict(text=w.word.strip(),start=round(w.start,3),end=round(w.end,3),probability=round(w.probability,3)) for seg in segs for w in seg.words or []]
  path.write_text(json.dumps(words,ensure_ascii=False),encoding='utf8')
  return words
def assemble(cfg,takes,sr,align=True):
 parts=[];cues=[];reports=[];cursor=0;flags=[];reader=Aligner(cfg.get('language','vi'))
 review=Path('review');review.mkdir(exist_ok=True)
 for s,file in zip(cfg['lines'],takes,strict=True):
  raw,rate=sf.read(file,dtype='float32')
  if rate!=sr or raw.ndim!=1 or not len(raw) or not np.isfinite(raw).all() or max(abs(raw))<.002:raise ValueError('Invalid take '+str(file))
  words=reader.words(file,raw) if align else []
  forced=reader.forced(file,raw,s) if align and need_force(s,words) and 'word_ms' not in s else []
  subs=align_line(s,words,forced,len(raw)/sr) if align or 'word_ms' in s else []
  y,info=shape(raw,s,sr,words)
  if align and info['method'] in ('uncertain','check_words') and 'stress_ms' not in s:
   forced=forced or reader.forced(file,raw,s)
   if forced:
    alternative,note=shape(raw,s,sr,forced)
    if note['method']=='asr':
     y,info=alternative,note
     info['method']='forced'
     flags.append(s['id']+': aligned to script, review actual pronunciation')
  if subs and info['method'] in ('uncertain','check_words'):
   # Only a bounded matching phrase with real endpoints. Do not boost an estimated interval.
   resolved=[dict(text=' '.join(w['source']),start=w['start'],end=w['end']) for w in subs if 'review' not in w['method']]
   if len(resolved)==len(subs):
    alt,note=shape(raw,s,sr,resolved)
    if note['method']=='asr':
     y,info=alt,note
     info['method']='script_timing'
     flags.append(s['id']+': confirm pronunciation and stress against recorded speech')
  info['asr_text']=' '.join(w['text'] for w in words)
  if info['method'] not in ('manual','asr','unstressed','forced','script_timing'):flags.append(s['id']+': '+info['method']+' — retry or set stress_ms')
  if align and tokens(info['asr_text'])!=tokens(re.sub(r'\[[^]]*\]','',s['tts'])):info['review_transcript']=True
  if not words and align:flags.append(s['id']+': missing transcript')
  gap=round(s.get('before_ms',0)*sr/1000)
  parts.append(np.zeros(gap,dtype='float32'));cursor+=gap
  start=cursor/sr;stop=cursor+len(y)
  timed=[dict(w,start=round(start+w['start'],4),end=round(start+min(len(y)/sr,w['end']),4)) for w in words if w['start']<len(y)/sr]
  region=info['local_seconds']
  keyframe=round((start+region[0])*30) if region else None
  cue=dict(id=s['id'],start=start,end=stop/sr,frame=round(cursor*30/sr),speech=re.sub(r'\[[^]]*\]','',s['tts']).strip(),caption=s['caption'],stress=s['stress'],take=file.as_posix(),words=timed,emotion=s['emotion'],stress_frame=keyframe)
  cue['subtitle_words']=absolute(subs,start,len(y)/sr)
  info['subtitle_count']=len(subs)
  info['review_words']=[w['text'] for w in subs if set(w['method'])&{'review','substitution'}]
  if info['review_words'] or not subs:flags.append(s['id']+': verify word timing '+str(info['review_words']))
  cues.append(cue);reports.append(info);parts.append(y)
  gap=round(s['after_ms']*sr/1000);parts.append(np.zeros(gap,dtype='float32'));cursor=stop+gap
 track=np.concatenate(parts);headroom=max(1,float(np.max(abs(track)))/.93);track/=headroom
 sf.write('audio/voice.wav',track,sr,subtype='PCM_24')
 for c in cues:
  p=review/(c['id']+'-directed.wav')
  sf.write(p,track[round(c['start']*sr):round(c['end']*sr)],sr,subtype='PCM_24')
  c['directed_take']=p.as_posix()
 if len(reports)>=4:
  if np.ptp([i['speed'] for i in reports])<.045:flags.append('Review pace contrast between lines')
  if np.ptp([i['level_db'] for i in reports])<.7:flags.append('Review soft and strong passages')
  if len(set(i['emotion'] for i in reports))==1:flags.append('Review unchanged intention')
 frames=(cursor+799)//800
 for p,data in [(Path('cues.json'),dict(fps=30,frames=frames,seconds=cursor/sr,lines=cues)),(review/'delivery6.json',dict(status='REVIEW' if flags else 'MEASURED',notes=flags,global_trim_db=round(-20*math.log10(headroom),3),lines=reports))]:
  p.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
 print(frames,'frames. See review/delivery6.json',len(flags),'checks to review')
