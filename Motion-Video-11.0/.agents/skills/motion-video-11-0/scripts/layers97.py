"""Auxiliary SFX from approved library only. Times in samples at 48 kHz."""
import numpy as np,json
from pathlib import Path
from scipy.signal import butter,sosfilt,resample_poly
from spot import BANK,ROOT
def layers(hits,actions,voice,decode,digest,cfg):
    n=len(actions); log=[]; last={}; controls=cfg.get('layers97',{})
    def db(x):return 10**(x/20)
    def rms(x):return np.sqrt(np.mean(x*x)+1e-12)
    def cue(h,k,pool,offset,ms,level,pan=0):
        f=h['frame'];t=h['sample']+round(offset*48)
        if t<0 or n-t<960:return
        ix=min([i for i in pool if "Q%03d"%i!=h["id"]],key=lambda i:(last.get(i,-10000),pool.index(i)))
        last[ix]=f
        row=BANK['Q%03d'%ix];path=ROOT/row['file']
        if not row['auto'] or row['role']=='music' or row['id']==h['id'] or digest(path)!=row['sha256']:raise ValueError('Invalid auxiliary cue')
        start=round(48*row['onset_ms']);a=decode(path,round(start/48000) if start>=96000 else 0)
        a=a[start:start+int(ms*48)].copy()
        if len(a)<300:return
        if k=='air':
            a=a[::-1].copy()
            a*=np.linspace(.03,1,len(a))[:,None]
        if k=='body':a=sosfilt(butter(2,360,fs=48000,output='sos'),a,axis=0)
        if k=='ring':a=sosfilt(butter(2,1200,fs=48000,btype='highpass',output='sos'),a,axis=0)
        a=a[:n-t];m=len(a)
        if m<300 or rms(a)<.00001:return
        if pan:
            b=np.linspace(-pan,pan,m)
            a*=np.sqrt(np.stack([1-b,1+b],axis=1))
        i=min(m//4,380 if k=='air' else 40)
        j=min(m//2,1100 if k=='air' else 3200)
        a[:i]*=np.linspace(0,1,i)[:,None];a[-j:]*=np.linspace(1,0,j)[:,None]
        a*=min(db(level)/max(.0001,np.max(abs(a))),db(level-9)/rms(a))
        actions[t:t+m]+=a
        log.append(dict(parent=f,kind=k,id=row['id'],sample=t,offset_ms=offset,peak_limit=level))
    for j,h in enumerate(hits):
        f=h['frame'];k=h['origin96'];role=h['role'];ctl=controls.get(str(f),{})
        if ctl.get('dry'):continue
        room= k=='cut' or (k=='word' and role in ('shock','warning','offer','reveal'))
        z=k in ('move','zoom') or any(x['event'] in ('move','zoom') for x in h['covers96'])
        boost=np.clip(float(ctl.get('gain',0)),-6,3).item()
        gap=f-hits[j-1]['frame'] if j else f
        if (room or z) and f>=4:
            length=155 if room else 110
            cue(h,'air',[28,25,117,123,157] if not z else [102,25,123,117,28,157],-length,length+15,(-16 if room else -20)+boost,h.get('pan97',0))
        if room:
            cue(h,'body',[51,154,86],14,154,-13+boost)
        if role in ('offer','proof','call') or (k=='title' and gap>=8):
            cue(h,'ring',[213,217,194,59],54,146,-20+boost)
    Path('review/layers97.json').write_text(json.dumps(log,indent=1))
    return len(log)
def duck97(bus,voice):
    # Continuous block-level envelope, soft reduction only in the presence range.
    sos=butter(2,[1350,4850],btype='bandpass',fs=48000,output='sos')
    state=np.zeros((len(sos),2,2));env=0
    for start in range(0,len(bus),48000*5):
        x=bus[start:start+240000];v=voice[start:start+len(x)]
        mids,state=sosfilt(sos,x,axis=0,zi=state)
        count=len(x)//160
        levels=np.sqrt(np.mean(v.reshape(count,160,2)**2,axis=(1,2)))
        g=[env]
        for vol in levels:
            goal=min(1,float(vol)*7);env+=(goal-env)*(.4 if goal>env else .045);g.append(env)
        x-=.26*mids*np.interp(np.arange(len(x)),np.arange(count+1)*160,g)[:,None]
