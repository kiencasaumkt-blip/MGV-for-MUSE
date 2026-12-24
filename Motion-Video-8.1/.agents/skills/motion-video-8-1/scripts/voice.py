"""Run from the project. Synthesize one take per line, cache by content, time from samples."""
import json,re,hashlib,sys,os
from pathlib import Path
if os.environ.get('NEON_DEVICE','cpu')=='cpu':os.environ['CUDA_VISIBLE_DEVICES']='-1'
import numpy as np,soundfile as sf

root=Path(__file__).resolve().parents[1]
cfg=json.loads(Path('voice.json').read_text(encoding='utf-8-sig'))
from delivery6 import direct_power81,assemble
lines=direct_power81(cfg)
allowed=set('laughter sigh confirmation-en dissatisfaction-hnn question-en question-ah question-oh question-ei question-yi surprise-ah surprise-oh surprise-wa surprise-yo'.split())
if not lines or len({s['id'] for s in lines})!=len(lines):raise ValueError('Empty or duplicate line IDs')
for s in lines:
    s.setdefault('caption','')
    tags=re.findall(r'\[([^\]]*)\]',s['tts'])
    if len(tags)>1 or re.search(r'[\[\]<>]',re.sub(r'\[[^\]]*\]','',s['tts'])) or any(t not in allowed for t in tags) or any(c in s['caption'] for c in '[]') or not re.fullmatch('[a-zA-Z0-9_-]+',s['id']):raise ValueError(s['id'])
    if not 0.8<=s['speed']<=1.25 or not 0<=s['after_ms']<=5000:raise ValueError(s['id'])
sr=24000
out=Path('audio')
out.mkdir(exist_ok=True)
preset=cfg.get("profile","power")
if preset not in ("power","male","bright","lively","classic"):raise ValueError("profile: power / male / bright / lively / classic")
anchor=Path(cfg.get('anchor',root/'assets'/('anchor.wav' if preset=='classic' else preset+'.wav')))
ref=cfg.get('anchor_text','Muốn dựng phim hay hơn? Hãy xem cách một cảnh phim dẫn mắt bạn.' if preset=='classic' else 'Khoan đã, nhìn kỹ chỗ này nhé! Các tình yêu thấy khác chưa? Để mình chỉ cho, dễ lắm!')
if preset=="power" and 'anchor_text' not in cfg:ref=json.loads((root/'assets/power.json').read_text(encoding='utf8'))['text']
if preset=="male" and 'anchor_text' not in cfg:ref='Nhìn kỹ nhé! Cùng một chiếc máy, chỉ cần đổi góc quay, bạn sẽ thấy ngay điều khác biệt.'
if 'anchor' in cfg and 'anchor_text' not in cfg:raise ValueError('Supply the transcript for this voice sample.')
device=os.environ.get('NEON_DEVICE','cpu')

model=None
takes=[]
for s in lines:
    key=hashlib.sha256(anchor.read_bytes()+json.dumps([ref,cfg.get('language','vi'),s['tts'],s['speed'],s.get('take',1),s.get('seed'),cfg.get('steps',24)],ensure_ascii=False).encode()).hexdigest()[:14]
    file=out/(s['id']+'-'+key+'.wav')
    if not file.exists():
        if model is None:
            import torch
            from omnivoice import OmniVoice
            torch.set_num_threads(min(6,os.cpu_count() or 4))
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
    takes.append(file)
if model is not None:
    import gc
    del clone,a,audio,model
    gc.collect()
assemble(cfg,takes,sr,align='--no-align' not in sys.argv)
