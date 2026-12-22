"""Run from the project. Synthesize one take per line, cache by content, time from samples."""
import json,re,hashlib,sys,os
from pathlib import Path
if os.environ.get('NEON_DEVICE','cpu')=='cpu':os.environ['CUDA_VISIBLE_DEVICES']='-1'
import numpy as np,soundfile as sf,torch
from omnivoice import OmniVoice
root=Path(__file__).resolve().parents[1]
cfg=json.loads(Path('voice.json').read_text(encoding='utf-8-sig'))
lines=cfg['lines']
allowed=set('laughter sigh confirmation-en dissatisfaction-hnn question-en question-ah question-oh question-ei question-yi surprise-ah surprise-oh surprise-wa surprise-yo'.split())
if not lines or len({s['id'] for s in lines})!=len(lines):raise ValueError('Empty or duplicate line IDs')
for s in lines:
    tags=re.findall(r'\[([^\]]*)\]',s['tts'])
    if any(t not in allowed for t in tags) or any(c in s['caption'] for c in '[]') or not re.fullmatch('[a-zA-Z0-9_-]+',s['id']):raise ValueError(s['id'])
    if not 0.8<=s['speed']<=1.25 or not 0<=s['after_ms']<=5000:raise ValueError(s['id'])
sr=24000
out=Path('audio')
out.mkdir(exist_ok=True)
preset=cfg.get("profile","male")
if preset not in ("male","bright","lively","classic"):raise ValueError("profile: male / bright / lively / classic")
anchor=Path(cfg.get('anchor',root/'assets'/('anchor.wav' if preset=='classic' else preset+'.wav')))
ref=cfg.get('anchor_text','Muốn dựng phim hay hơn? Hãy xem cách một cảnh phim dẫn mắt bạn.' if preset=='classic' else 'Khoan đã, nhìn kỹ chỗ này nhé! Các tình yêu thấy khác chưa? Để mình chỉ cho, dễ lắm!')
if preset=="male" and 'anchor_text' not in cfg:ref='Nhìn kỹ nhé! Cùng một chiếc máy, chỉ cần đổi góc quay, bạn sẽ thấy ngay điều khác biệt.'
if 'anchor' in cfg and 'anchor_text' not in cfg:raise ValueError('Supply the transcript for this voice sample.')
device=os.environ.get('NEON_DEVICE','cpu')
torch.set_num_threads(min(6,os.cpu_count() or 4))
model=None
parts=[]; cues=[]; cursor=0
for s in lines:
    key=hashlib.sha256(anchor.read_bytes()+json.dumps([ref,cfg.get('language','vi'),s['tts'],s['speed'],s.get('take',1),s.get('seed'),cfg.get('steps',24)],ensure_ascii=False).encode()).hexdigest()[:14]
    file=out/(s['id']+'-'+key+'.wav')
    if not file.exists():
        if model is None:
            model=OmniVoice.from_pretrained('k2-fsa/OmniVoice',device_map=device,dtype=torch.float32,use_kernels=False)
            clone=model.create_voice_clone_prompt(ref_audio=str(anchor),ref_text=ref)
        torch.manual_seed(int(s.get("seed",int(key[:7],16))))
        audio=model.generate(text=s['tts'],language=cfg.get('language','vi'),voice_clone_prompt=clone,speed=s['speed'],num_step=int(cfg.get("steps",24)))[0]
        a=np.asarray(audio.detach().cpu().numpy() if hasattr(audio,'detach') else audio,dtype=np.float32).squeeze()
        if a.ndim!=1 or not np.isfinite(a).all() or np.max(np.abs(a))<.005:raise ValueError('Invalid audio '+s['id'])
        active=np.where(np.abs(a)>.006)[0]
        if len(active):a=a[max(0,active[0]-1200):active[-1]+2400]
        a=a/max(1,np.abs(a).max()/.93)
        sf.write(file,a,sr,subtype='PCM_24')
    a,rate=sf.read(file,dtype='float32')
    if rate!=sr:raise ValueError('Unexpected sample rate')
    stop=cursor+len(a)
    cues.append(dict(id=s['id'],start=cursor/sr,end=stop/sr,frame=round(cursor*30/sr),speech=re.sub(r'\[[^]]*\]','',s['tts']).strip(),caption=s['caption'],stress=s['stress'],take=file.as_posix()))
    gap=round(s['after_ms']*sr/1000)
    parts.extend([a,np.zeros(gap,dtype='float32')]);cursor=stop+gap
track=np.concatenate(parts)
sf.write(out/'voice.wav',track,sr,subtype='PCM_24')
del model
if '--no-align' not in sys.argv:
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    wh=WhisperModel('small',device='cpu',compute_type='int8')
    segs,_=wh.transcribe(resample_poly(track,2,3).astype('float32'),language=cfg.get('language','vi'),word_timestamps=True,condition_on_previous_text=False)
    words=[dict(text=w.word.strip(),start=round(w.start,3),end=round(w.end,3)) for seg in segs for w in seg.words]
    for c in cues:c['words']=[w for w in words if c['start']<=(w['start']+w['end'])/2<c['end']]
frames=(cursor+799)//800
Path('cues.json').write_text(json.dumps(dict(fps=30,frames=frames,seconds=cursor/sr,lines=cues),ensure_ascii=False,indent=2),encoding='utf8')
print(frames,'frames from recorded voice including final pause')
