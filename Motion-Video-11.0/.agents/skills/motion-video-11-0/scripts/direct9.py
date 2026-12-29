"""Voice-first image and motion decisions. Run inside a project, in UTF-8."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ.setdefault('OMP_NUM_THREADS','1')
from pathlib import Path as P
import json,re,sys,hashlib,unicodedata,math
from PIL import Image,ImageOps
import numpy as np
def read(p):return P(p).read_text(encoding='utf-8-sig')
def load(p):return json.loads(read(p))
def dump(p,data):
 p=P(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf8')
def sha(p):
 h=hashlib.sha256()
 with P(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def check(x,msg):
 if not x:raise ValueError('MV9 '+msg)
def norm(t):return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFC',t).casefold()))
def inputs():
 d=P('assets/supplied');d.mkdir(exist_ok=True,parents=True)
 return {p.as_posix():sha(p) for p in sorted(d.rglob('*')) if p.is_file() and p.name.lower() not in ('thumbs.db','.ds_store')}
ideas=[
 ('lỗi|sai|hỏng|mất|đổi luôn|đừng','Khoảnh khắc phát hiện lỗi, cận phản ứng và chi tiết sai','frustrated creator monitor close up side light','warning','lift'),
 ('nền|ảnh|chụp|mặt|chân dung','Cận mắt hoặc vòng nét, đối chiếu đúng vùng nhận diện','portrait studio camera lens macro side light','reveal','focus'),
 ('tay|bấm|chạm|gõ|mở|vuốt','Ngón tay vừa chạm điểm điều khiển, góc qua vai','finger pressing button macro shallow focus','touch','punch'),
 ('âm|loa|nghe|giọng|nói','Cận màng loa hoặc lưới micro, nghiêng 30 độ','studio microphone metal grille macro','tech','turn'),
 ('nhanh|giây|tốc độ|chờ','Đồng hồ cơ, kim chạm vạch rồi cắt sang kết quả','stopwatch dial macro black and white','move','slide'),
 ('giá|tiền|nghìn|đồng|triệu|gói','Tay nâng sản phẩm, giữ khoảng trống cho giá đã xác minh','hand holding product studio side view','offer','lift'),
 ('đúng|xong|xem|kết quả|trước|sau','Kết quả thật cùng góc và tỷ lệ, lộ đúng chi tiết','magnifying glass close up high contrast','proof','focus'),
 ('nhắn|mua|đặt|thử|đăng ký','Cận thao tác thật, ngón tay hướng đến CTA','smartphone in hand over shoulder','call','slide')]
def guide(p):
 found=inputs()
 old={r['path']:r for r in load('products9.json')} if P('products9.json').exists() else {}
 rows=[old[k] if k in old and old[k]['sha256']==v else dict(path=k,sha256=v,beat='',job='',quote='',instruction='') for k,v in found.items()]
 dump('products9.json',rows)
 cues={l['id']:l for l in load('cues.json')['lines']};out=[]
 for i,b in enumerate(p['beats']):
  words=[dict(i=k,text=w['text'],at=w['at'],method=w['method']) for k,w in enumerate(cues[b['cue']]['subtitle_words']) if b['start']<=w['at']<b['end']]
  matches=[r for r in ideas if re.search(r'\b('+r[0]+r')\b',norm(b['speech']))]
  if not matches:matches=[('', 'Lấy danh từ cụ thể trong câu, chụp '+['cận vật liệu','góc ba phần tư','thao tác trong bối cảnh thật'][i%3],'[subject] '+['macro texture','studio three quarter','in use close up'][i%3],'material','turn')]
  out.append(dict(beat=b['id'],cue=b['cue'],speech=b['speech'],words=words,alternatives=[dict(image=x,query=q,sfx=role,fx=fx) for _,x,q,role,fx in matches[:3]]))
 dump('review/guide9.json',out)
 print(len(rows),'product references,',len(out),'beats. Read review/guide9.json, fill products9.json and hits9 in plan71.json.')
def sources(p):
 found=inputs();rows=load('products9.json')
 check(len(rows)==len(found) and {r['path']:r['sha256'] for r in rows}==found,'Missing/changed supplied image. Run guide, then assign every image.')
 jobs={j['id']:j for j in p['images']};beats={b['id']:b for b in p['beats']}
 uses={};web=set()
 for b in beats.values():
  for j in b['assets']:
   check(j not in uses,'Reused image '+j+' in '+b['id']+'. Plan a distinct view or combine a continuous action into one beat.')
   uses[j]=b['id']
 for j in jobs.values():
  for r in j['references']:
   if r.get('download'):
    check(str(r['download']).startswith('https://'),'Use a public HTTPS source')
    h=sha(r['path'])
    check(h not in web,'Repeated web source '+r['path']+'. Choose another angle.')
    web.add(h)
 check(web,'Add independent web research and a licensed reference with download via plan71 fetch.')
 for r in rows:
  b=beats.get(r['beat']);jid=r['job'];q=norm(r['quote'])
  check(b and jid in b['assets'] and q and ' '+q+' ' in ' '+norm(b['speech'])+' ','Bad supplied placement '+r['path'])
  check(P(jobs[jid]['references'][0]['path']).as_posix()==r['path'],'First reference must be '+r['path'])
  check(r['instruction'].strip(),'Record placement instruction or why this beat fits')
  check(any(x.get('job')==jid for x in b.get('hits9',[])),'Missing product trigger '+jid)
def similar(rows):
 thumbs=[];pairs=[]
 for row in rows:
  with Image.open(row['file']) as im:
   im=ImageOps.exif_transpose(im).convert('RGBA');im=im.crop(im.getbbox())
   base=Image.new('RGBA',im.size,'#eeeeee');base.alpha_composite(im)
   a=np.asarray(base.convert('L').resize((32,32),Image.Resampling.LANCZOS),dtype=np.float32)
  for rid,other in thumbs:
   delta=min(float(np.mean(np.abs(other-x))) for x in (a,a[:,::-1]))
   if delta<7.0:pairs.append([rid,row['id'],round(delta,2)])
  thumbs.append((row['id'],a))
 dump('review/similar9.json',pairs)
 check(not pairs,'Near duplicate renders '+str(pairs[:4])+'. Change viewpoint, action or context.')
def sync(p,write=False):
 from spot import design
 cues=load('cues.json');lines={l['id']:l for l in cues['lines']};art=load('paper7.json')
 check(cues['fps']==30 and load('timeline.json')['frames']==cues['frames'],'Timeline length differs from voice')
 from delivery10 import require_voice
 meta=require_voice()
 check(meta.get('engine')=='VoiceStudio-audiocpp-drama3-Q2_K-Nam11' and meta.get('speaker')=='Nam11' and meta['voice_hash']==sha('audio/voice.wav') and meta['config_hash']==sha('voice.json') and meta['cue_hash']==sha('cues.json'),'Run voice.py again. Changed script, timings or audio.')
 import soundfile as sf
 info=sf.info('audio/voice.wav');check(math.ceil(info.frames*30/info.samplerate)==cues['frames'],'Stale voice duration')
 layers={l['id']:l for l in art['layers']};check(len(layers)==len(art['layers']),'Duplicate layer id')
 catalog={j['id']:P(j['out']).as_posix() for j in load('review/web99-jobs.json')}
 seen=set();hits={};events=[];audit=[];products=load('products9.json')
 for l in layers.values():
  if l['kind']=='image':
   src=P(l['src']).resolve()
   check(src not in seen,'Reused rendered layer '+l['src']);seen.add(src)
 for b in p['beats']:
  words=lines[b['cue']]['subtitle_words']
  check(b.get('hits9'),'No word trigger '+b['id'])
  for h in b['hits9']:
   i=h['i'];check(type(i)==int and 0<=i<len(words),'Word index in '+b['id'])
   w=words[i];f=w['at'];k=h['layer'];fx=h['fx'];job=h.get('job')
   check(w['text']==h['word'] and b['start']<=f<b['end'],'Word changed or moved '+b['id'])
   check(not set(w['method'])&{'review','substitution','forced'} or 'manual' in w['method'],'Uncertain anchor '+w['text']+'. Listen and enter word_ms or retake.')
   l=layers[k];check(l['at']<=f<l['out'] and fx in ('lift','slide','punch','turn','focus'),'Layer timing/effect '+k)
   if job:
    check(job in b['assets'] and (P(l.get('src','')).as_posix()==catalog[job] or catalog[job] in l.get('textures',[])),'Wrong product layer '+k)
    for r in products:
     if r['job']==job:
      q=norm(r['quote']);n=len(q.split())
      check(any(norm(' '.join(z['text'] for z in words[j:j+n]))==q for j in range(max(0,i-n+1),i+1)),'Product hit outside assigned phrase '+job)
   check(all(abs(f-x['f'])>=6 for x in hits.get(k,[])),'Overlapping accents on '+k)
   hits.setdefault(k,[]).append(dict(f=f,fx=fx))
   if h.get('sfx'):events.append(dict(frame=f,role=h['sfx'],why=b['id']+' / '+w['text']+' / '+k))
   audit.append(dict(beat=b['id'],cue=b['cue'],frame=f,word=w['text'],i=i,layer=k,fx=fx,sfx=h.get('sfx'),job=job))
 check(events and min(x['frame'] for x in events)<15,'Mark the opening spoken word with an SFX within the first half second')
 events.sort(key=lambda x:x['frame'])
 sound=load('sound.json');new=dict(sound,gain_db=sound.get('gain_db',5.3),auto_text=False,hook=events[0],events=events[1:],music=False)
 book,_=design(dict(frames=cues['frames'],events=[]),new)
 check([x['frame'] for x in book]==[x['frame'] for x in events],'SFX omitted')
 for k,l in layers.items():
  if write:l['hits9']=hits.get(k,[])
  else:check(l.get('hits9',[])==hits.get(k,[]),'Stale layer '+k)
 report=dict(voice=sha('audio/voice.wav'),cues=sha('cues.json'),frames=cues['frames'],hits=audit,sound=[dict(frame=x['frame'],sample=x['sample'],id=x['id']) for x in book])
 if write:
  dump('paper7.json',art);dump('sound.json',new);dump('review/sync9.json',report)
  print(len(audit),'motion hits,',len(events),'sound hits,',cues['frames'],'frames')
 else:check(new==sound and load('review/sync9.json')==report,'Run direct9.py sync again before scanning')
if __name__=='__main__':
 p=load('plan71.json')
 if sys.argv[1]=='guide':guide(p)
 elif sys.argv[1]=='sync':sync(p,True)
 elif sys.argv[1]=='verify':sync(p)
 else:raise SystemExit('guide | sync | verify')
