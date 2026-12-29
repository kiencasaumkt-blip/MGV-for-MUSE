"""Version 9.6: male voice + action effects + text onsets. No music bus."""
from pathlib import Path
from functools import lru_cache
import subprocess as sp,json
import numpy as np,soundfile as sf
from text_sync import current,digest,read
S=Path(__file__).resolve().parents[1]
def combine(plan,cfg):
    n=plan['frames']*1600
    def db(x):return 10**(x/20.)
    def rms(x):return np.sqrt(np.mean(x*x)+1e-12)
    def peak(x):return max(1e-9,np.max(np.abs(x)))
    @lru_cache(maxsize=10)
    def decode(p,offset=0):
        a=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(p),'-t',str(max(3,float(offset)+1.5)),'-ar','48000','-ac','2','-f','f32le','-'])
        return np.frombuffer(a,'<f4').reshape(-1,2).copy()
    power=True
    voice=decode('audio/voice.wav',n/48000)
    if len(voice)>n+8:raise ValueError('Extend timeline to avoid cutting the narration')
    v=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-',
        '-af','highpass=f=75,equalizer=f=290:t=q:w=1:g=-1.2,equalizer=f=2900:t=q:w=1.1:g=2.6,acompressor=threshold=0.1:ratio=3:attack=7:release=72:makeup=1.6',
        '-f','f32le','-'],input=voice[:n].astype('<f4').tobytes()),dtype='<f4').reshape(-1,2)
    voice=np.zeros((n,2),'float32');voice[:len(v)]=v
    vol=np.sqrt(np.mean(np.pad(voice[:,0],(0,(-n)%480)).reshape(-1,480)**2,axis=1))
    active=vol>max(.0001,np.percentile(vol,94)*.08)
    if not active.any():raise ValueError('Silent voice')
    voice*=(.164)/rms(vol[active])
    letters=np.zeros_like(voice);actions=np.zeros_like(voice)
    hits=[]
    def place(bus,a,start,fade_ms):
        if start<0:a=a[-start:];start=0
        a=a[:n-start].copy()
        if start>=n or not len(a) or peak(a)<.00001:raise ValueError('Empty or out-of-range effect')
        k=min(len(a)//2,max(1,round(fade_ms*48)))
        if k:a[-k:]*=np.linspace(1,0,k)[:,None]
        bus[start:start+len(a)]+=a
    from spot import ROOT,BANK
    from score96 import score
    hits,decisions=score(plan,cfg)
    for j,h in enumerate(hits):
        t=h['sample'];row=BANK[h['id']];path=ROOT/row['file']
        if digest(path)!=row['sha256']:raise ValueError('Modified source: '+h['id'])
        trim=round(48*h['trim_ms'])
        if trim<0:raise ValueError('Negative trim')
        orig=decode(path,round(trim/48000) if trim>=96000 else 0)
        if trim>=len(orig):raise ValueError('Trim exceeds duration: '+h['id'])
        lead=min(144,t,trim)
        gap=hits[j+1]['sample']-t if j+1<len(hits) else n-t
        length=min(48*h['length_ms'],gap-144 if h['origin96']=='tick' else gap+2400)
        a=orig[trim-lead:trim+length].copy()
        if h['origin96']=='tick':
            # Soften per-word transients and remove the tail of mechanical clicks.
            a*=np.exp(-np.arange(len(a))[:,None]/1550)
        if lead:a[:lead]*=np.linspace(0,1,lead)[:,None]
        if not len(a) or peak(a)<.0001:raise ValueError('Silent cue: '+h['id'])
        # Short perceptual cap: a sustained ring must not overpower a dry tap at equal peak.
        a*=min(db(h['peak_db'])/peak(a),db(h['peak_db']-7)/rms(a))
        # Ensure the first 50 ms survives mono playback and AAC, within a restrained peak ceiling.
        if h['origin96']=='tick':
            window=a[lead:lead+2400].mean(axis=1)
            target=db(-29.8)
            if len(window) and rms(window)<target:
                a*=min(target/rms(window),db(-13)/peak(a))
        if h['origin96'] in ('title','object','move','zoom'):
            window=a[lead:lead+2400].mean(axis=1)
            target=db(-24 if h['origin96'] in ('title','object') else -23)
            if len(window) and rms(window)<target:a*=min(target/rms(window),db(-9)/peak(a))
        if h.get('pan97'):
            pan=np.linspace(-h['pan97'],h['pan97'],len(a))
            a*=np.sqrt(np.stack([1-pan,1+pan],axis=1))
        h['actual_peak_db']=round(float(20*np.log10(peak(a))),1)
        place(letters if h['bus']=='text' else actions,a,t-lead,min(len(a)/128,85))
    Path('review/sfx-plan.json').write_text(json.dumps({'hits':hits,'decisions':decisions},ensure_ascii=False,indent=2),encoding='utf8')
    # Keep the transients clear. Only co-located peaks need soft saturation.
    from layers97 import layers,duck97
    extras=layers(hits,actions,voice,decode,digest,cfg)
    # When a project routes all primary accents to the action bus, the text bed
    # can be much too quiet. Compensate within a tight ceiling, before limiting.
    text_gap=float(20*np.log10(rms(voice)/rms(letters)))
    trim97=min(5.5,max(0.,text_gap-13.5)) if peak(letters)>.0001 else 0.
    if trim97>0:
        for h in hits:
            if h['bus']!='text':continue
            i=h['sample'];stop=min(n,i+3840)
            if rms(voice[i:stop])<db(-34):continue
            begin=max(0,i-144)
            end=min(n,i+int(h['length_ms']*48))
            part=letters[begin:end]
            boost=min(db(trim97),db(-10 if h['origin96']=='tick' else -8)/peak(part))
            if boost>1:
                part*=boost
                h['actual_peak_db']=round(float(20*np.log10(peak(part))),1)
        Path('review/sfx-plan.json').write_text(json.dumps({'hits':hits,'decisions':decisions},ensure_ascii=False,indent=2),encoding='utf8')
    duck97(actions,voice)
    sfx=letters+actions
    sel=np.abs(sfx)>.8
    sfx[sel]=np.sign(sfx[sel])*(.8+.18*np.tanh((np.abs(sfx[sel])-.8)/.18))
    if not hits or peak(sfx)<.01:raise ValueError('Missing SFX: check review/sfx-plan.json')
    del v,vol,sel
    decode.cache_clear()
    mix=voice+sfx
    for name,stem in [('narration',voice),('text-sfx',letters),('actions',actions),('effects',sfx)]:
        sf.write('audio/'+name+'.wav',stem,48000,subtype='FLOAT')
    from master93 import finish
    del actions
    finish(mix,n)
    del mix
    files=['review/layers97.json','review/sfx-plan.json','sound.json','audio/voice.wav','audio/narration.wav','audio/effects.wav','audio/text-sfx.wav','audio/actions.wav','review/text-cues.json','mix.wav']
    report=dict(textCompensationLimit97=round(trim97,2),extraLayers97=extras,profile96='layered',source=plan['source'],music=False,visible=len(decisions),unique=len(set(h['id'] for h in hits)),count=len(hits),hits=hits,files={p:digest(p) for p in files},rms_dbfs={k:round(float(20*np.log10(rms(x))),2) for k,x in [('narration',voice),('effects',sfx),('text',letters)]})
    quiet=[]
    for h in hits:
        i=h['sample']
        near=sfx[max(0,i-96):i+2400].mean(axis=1)
        if len(near)==0 or rms(near)<db(-42):quiet.append((h['frame'],h['id']))
    report['quiet96']=quiet
    Path('review/mix-v5.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    if quiet:raise ValueError('Change weak samples or onset_ms and re-mix: '+str(quiet))
    print('Voice + SFX only',report['count'],'onsets',report['rms_dbfs'])

def check_mix96(n):
    r=read('review/mix-v5.json')
    if r.get('profile96')!='layered' or r.get('quiet96')!=[] or not r.get('hits') or r.get('music') is not False:
        raise ValueError('No verified voice+effects mix. Run mix.py')
    for name in ['mix.wav','audio/effects.wav','audio/narration.wav','sound.json','review/sfx-plan.json']:
        if r['files'].get(name)!=digest(name):raise ValueError('Run mix.py again: '+name)
    if sf.info('mix.wav').frames!=n*1600:raise ValueError('Wrong mix duration')
