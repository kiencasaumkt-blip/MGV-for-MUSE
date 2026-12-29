from pathlib import Path
import hashlib,json,re
from scipy.signal import resample_poly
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
  words=[dict(text=w.word.strip(),start=round(float(w.start),3),end=round(float(w.end),3),probability=round(float(w.probability),3)) for seg in segs for w in seg.words or []]
  path.write_text(json.dumps(words,ensure_ascii=False),encoding='utf8')
  return words

 def onset_check(self,file,raw):
  # Short, intense hooks can lose the initial word in ASR. Only pad the recognition copy.
  import numpy as np
  key=hashlib.sha256(file.read_bytes()+b'vi-fish3-padded-360').hexdigest()[:22]
  path=Path('audio')/('align-'+key+'.json')
  if path.exists():return json.loads(path.read_text(encoding='utf8'))
  x=np.pad(resample_poly(raw,2,3).astype('float32'),(5760,8000))
  segs,_=self.model().transcribe(x,language=self.language,word_timestamps=True,condition_on_previous_text=False,beam_size=5)
  words=[]
  for seg in segs:
   for w in seg.words or []:
    a=max(0,round(float(w.start)-.36,3));b=min(len(raw)/24000,round(float(w.end)-.36,3))
    if b>a:words.append(dict(text=w.word.strip(),start=a,end=b,probability=round(float(w.probability),3)))
  path.write_text(json.dumps(words,ensure_ascii=False),encoding='utf8')
  return words
