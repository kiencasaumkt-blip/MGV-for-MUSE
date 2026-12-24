"""Version 6: male voice + action effects + text onsets. No music bus."""
from pathlib import Path
from functools import lru_cache
import subprocess as sp,json
import numpy as np,soundfile as sf
from text_sync import current,digest,read
S=Path(__file__).resolve().parents[1]
cfg=read('sound.json')
if cfg.get('music',False) is not False:raise ValueError('V6 is voice + SFX only. Set music:false and remove old music beds.')
plan=current()
n=plan['frames']*1600
def db(x):return 10**(x/20.)
def rms(x):return np.sqrt(np.mean(x*x)+1e-12)
def peak(x):return max(1e-9,np.max(np.abs(x)))
@lru_cache(maxsize=40)
def decode(p):
    a=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(p),'-ar','48000','-ac','2','-f','f32le','-'])
    return np.frombuffer(a,'<f4').reshape(-1,2).copy()
power=not Path('voice.json').exists() or read('voice.json').get('profile','power')=='power'
voice=decode('audio/voice.wav')
if len(voice)>n+8:raise ValueError('Extend timeline to avoid cutting the narration')
v=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-',
    '-af',('highpass=f=72,equalizer=f=190:t=q:w=1.1:g=0.9,equalizer=f=2250:t=q:w=1.05:g=2.6,' if power else 'highpass=f=75,equalizer=f=2600:t=q:w=1.1:g=1.6,')+'acompressor=threshold=0.13:ratio=1.7:attack=17:release=115:makeup=1.20',
    '-f','f32le','-'],input=voice[:n].astype('<f4').tobytes()),dtype='<f4').reshape(-1,2)
voice=np.zeros((n,2),'float32');voice[:len(v)]=v
vol=np.sqrt(np.mean(np.pad(voice[:,0],(0,(-n)%480)).reshape(-1,480)**2,axis=1))
active=vol>max(.0001,np.percentile(vol,94)*.08)
if not active.any():raise ValueError('Silent voice')
voice*=(.147 if power else .118)/rms(vol[active])
letters=np.zeros_like(voice);actions=np.zeros_like(voice)
hits=[]
def place(bus,a,start,fade_ms):
    if start<0:a=a[-start:];start=0
    a=a[:n-start].copy()
    if start>=n or not len(a) or peak(a)<.00001:raise ValueError('Empty or out-of-range effect')
    k=min(len(a)//2,max(1,round(fade_ms*48)))
    if k:a[-k:]*=np.linspace(1,0,k)[:,None]
    bus[start:start+len(a)]+=a
from spot import design,ROOT,BANK
hits,decisions=design(plan,cfg)
for j,h in enumerate(hits):
    t=h['sample'];row=BANK[h['id']];path=ROOT/row['file']
    if digest(path)!=row['sha256']:raise ValueError('Modified source: '+h['id'])
    trim=round(48*h['trim_ms'])
    if trim<0:raise ValueError('Negative trim')
    orig=decode(path)
    if trim>=len(orig):raise ValueError('Trim exceeds duration: '+h['id'])
    lead=min(144,t,trim)
    gap=hits[j+1]['sample']-t if j+1<len(hits) else n-t
    length=min(48*h['length_ms'],gap-144)
    a=orig[trim-lead:trim+length].copy()
    if lead:a[:lead]*=np.linspace(0,1,lead)[:,None]
    if not len(a) or peak(a)<.0001:raise ValueError('Silent cue: '+h['id'])
    # Short perceptual cap: a sustained ring must not overpower a dry tap at equal peak.
    a*=min(db(h['peak_db'])/peak(a),db(h['peak_db']-7)/rms(a))
    h['actual_peak_db']=round(float(20*np.log10(peak(a))),1)
    place(letters if h['bus']=='text' else actions,a,t-lead,min(len(a)/128,85))
Path('review/sfx-plan.json').write_text(json.dumps({'hits':hits,'decisions':decisions},ensure_ascii=False,indent=2),encoding='utf8')
# Keep the transients clear. Only co-located peaks need soft saturation.
sfx=letters+actions
sel=np.abs(sfx)>.8
sfx[sel]=np.sign(sfx[sel])*(.8+.18*np.tanh((np.abs(sfx[sel])-.8)/.18))
mix=voice+sfx
for name,stem in [('narration',voice),('text-sfx',letters),('actions',actions),('effects',sfx)]:
    sf.write('audio/'+name+'.wav',stem,48000,subtype='FLOAT')
sf.write('audio/premix.wav',mix/max(1,peak(mix)/.94),48000,subtype='PCM_24')
sp.run(['ffmpeg','-v','error','-y','-i','audio/premix.wav','-af','loudnorm=I=-12.5:TP=-1.9:LRA=6,aresample=48000,apad,atrim=end_sample='+str(n),'-c:a','pcm_s24le','mix.wav'],check=True)
files=['review/sfx-plan.json','sound.json','audio/voice.wav','audio/narration.wav','audio/effects.wav','audio/text-sfx.wav','audio/actions.wav','review/text-cues.json','mix.wav']
report=dict(source=plan['source'],music=False,visible=len(decisions),unique=len(set(h['id'] for h in hits)),count=len(hits),hits=hits,files={p:digest(p) for p in files},rms_dbfs={k:round(float(20*np.log10(rms(x))),2) for k,x in [('narration',voice),('effects',sfx),('text',letters)]})
Path('review/mix-v5.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('Voice + SFX only',report['count'],'onsets',report['rms_dbfs'])
