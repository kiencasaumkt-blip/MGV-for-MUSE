"""Read-only local checks of the final file against the current MGV project's mix and stems."""
import argparse, hashlib, json, math, re, subprocess as sp, sys
from pathlib import Path
import numpy as np
from scipy.signal import correlate

def run(*args):
    p=sp.run(args,stdout=sp.PIPE,stderr=sp.PIPE,timeout=300)
    if p.returncode:
        raise ValueError(p.stderr.decode('utf8','replace')[-500:] or 'Command failed: '+str(args[0]))
    return p

def read_audio(path):
    pcm=run('ffmpeg','-nostdin','-v','error','-xerror','-i',str(path),'-map','0:a:0','-vn',
            '-ac','1','-ar','24000','-f','f32le','-').stdout
    x=np.frombuffer(pcm,dtype='<f4').astype(np.float64)
    if not len(x) or not np.isfinite(x).all():raise ValueError('Invalid audio: '+str(path))
    return x

def level(x):
    return round(10*math.log10(1e-14+float(np.mean(x*x))),2)

def similarity(x,y):
    return float(np.sum(x*y)/math.sqrt(1e-20+np.sum(x*x)*np.sum(y*y)))

def without(x,y):
    return x-y*(np.sum(x*y)/(np.sum(y*y)+1e-16))

def check(args,r):
    errors,warnings=r['errors'],r['warnings']
    f=args.mp4.resolve(strict=True)
    if f.suffix.lower()!='.mp4':raise ValueError('Expected an MP4 file')
    old=f.stat()
    r.update(file=f.name,bytes=old.st_size)
    digest=hashlib.sha256()
    with f.open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):digest.update(block)
    r['sha256']=digest.hexdigest()
    meta=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(f)).stdout)
    vs=[s for s in meta['streams'] if s['codec_type']=='video']
    aud=[s for s in meta['streams'] if s['codec_type']=='audio']
    if len(vs)!=1 or len(aud)!=1:raise ValueError('Require exactly one picture and one mixed audio track')
    v,a=vs[0],aud[0]
    for s,expected in [(v,dict(codec_name='h264',width=1080,height=1920,profile='Main',level=40,
              sample_aspect_ratio='1:1',field_order='progressive',pix_fmt='yuv420p',color_range='tv',
              color_space='bt709',color_transfer='bt709',color_primaries='bt709',r_frame_rate='30/1',
              avg_frame_rate='30/1',time_base='1/30')),
              (a,dict(codec_name='aac',profile='LC',sample_rate='44100',channels=2))]:
        for k,val in expected.items():
            if s.get(k)!=val:errors.append(f"{s['codec_type']}.{k}={s.get(k)} expected {val}")
    seconds=float(v['duration'])
    r.update(seconds=seconds,frames=int(v['nb_frames']),video_bps=int(v.get('bit_rate',0)),
             audio_bps=int(a.get('bit_rate',0)),target_bps=meta['format'].get('tags',{}).get('bitrate'))
    if r['target_bps']!='15000000':errors.append('Check preset 1221 target in render.py')
    if not args.min_seconds<=seconds<=args.max_seconds:errors.append('Duration outside brief')
    if abs(float(a['duration'])-seconds)>.06:errors.append('Audio and picture length mismatch')
    if errors:return
    ts=run('ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts','-of','csv=p=0',str(f)).stdout
    frames=int(json.loads(Path('timeline.json').read_text(encoding='utf-8-sig'))['frames'])
    if r['frames']!=frames or sorted(int(t.split(b',')[0]) for t in ts.splitlines() if t.strip())!=list(range(frames)):
        errors.append('Timeline mismatch or non-uniform timestamps')
    report=run('ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-i',str(f),'-an','-vf',
               'blackdetect=d=0.8:pix_th=0.04:pic_th=0.995','-f','null','-').stderr.decode('utf8','replace')
    for start,end,duration in re.findall(r'black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)',report):
        if float(duration)>=seconds*.9:errors.append('Nearly all frames are black')
        else:warnings.append('Inspect black interval '+start+'-'+end+'s')
    from text_sync import verify
    sync=verify()
    r['music_enabled']=False
    r['text_hits']=sum(h['bus']=='text' for h in sync['hits']);r['hits']=sync['count'];r['unique']=sync['unique']
    y,mix,voice,fx,tx=[read_audio(p) for p in (f,'mix.wav','audio/narration.wav','audio/effects.wav','audio/text-sfx.wav')]
    measured=run('ffmpeg','-nostdin','-hide_banner','-nostats','-i',str(f),'-vn','-af','ebur128=peak=true','-f','null','-').stderr.decode('utf8','replace')
    r['LUFS_I']=float(re.findall(r'I:\s+(-?[0-9.]+) LUFS',measured)[-1])
    r['dBTP']=float(re.findall(r'Peak:\s+(-?[0-9.]+) dBFS',measured)[-1])
    if r['dBTP']>-1:errors.append('Lower mix peak, then recheck encoded AAC')
    if abs(r['LUFS_I']+10.3)>1:errors.append('Inspect final loudness and vocal balance')
    r['rms_dbfs']={k:level(x) for k,x in [('mp4',y),('mix',mix),('voice',voice),('effects',fx),('text',tx)]}
    for k,db in r['rms_dbfs'].items():
        if db < -65 and (k in ['mp4','mix','voice'] or (sync['count'] if k=='effects' else r['text_hits'])):errors.append('Silent or inaudible '+k)
    if any(abs(len(x)/24000-seconds)>.06 for x in (mix,voice,fx,tx)):
        errors.append('Timeline/stem duration mismatch')
    if errors:return
    n=min(map(len,[y,mix,voice,fx,tx]))
    cross=correlate(y[:n],mix[:n],mode='full',method='fft')
    radius=min(n-1,1200)
    lag=int(np.argmax(cross[n-1-radius:n+radius])-radius)
    lo=max(0,-lag);hi=n-max(0,lag)
    y=y[lo+lag:hi+lag]
    mix,voice,fx,tx=[x[lo:hi] for x in (mix,voice,fx,tx)]
    scores={'mix':similarity(y,mix),'voice':similarity(without(y,fx),without(voice,fx)),
            'effects':similarity(without(y,voice),without(fx,voice))}
    r['correlation']={k:round(v,4) for k,v in scores.items()}
    r['lag_ms']=lag/24
    if abs(lag)>400:errors.append('Audio offset exceeds half a frame')
    if scores['mix']<.94:errors.append('MP4 audio differs from mix.wav')
    if scores['voice']<.50:errors.append('Narration missing')
    if sync['count'] and scores['effects']<.40:errors.append('Effects missing')
    if similarity(mix,voice+fx)<.94:errors.append('Unaccounted audio in mix; re-run voice + SFX mix')
    missing=[];weak=[]
    for hit in sync['hits']:
        start=round(hit['sample']/2)-lo
        win=slice(max(0,start-48),min(len(y),start+1200))
        tone=fx[win]
        if not len(tone) or level(tone)<-43:missing.append(hit['frame']);continue
        rest=voice[win]+fx[win]-tone
        score=similarity(without(y[win],rest),without(tone,rest))
        if score<.22:weak.append(hit['frame'])
    r['uncertain_hits']=weak
    if missing:errors.append('No SFX transient at frames '+str(missing))
    if weak:warnings.append('Review SFX hits in AAC at '+str(weak))
    if old.st_size!=f.stat().st_size or old.st_mtime_ns!=f.stat().st_mtime_ns:
        errors.append('MP4 changed during check')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mp4',type=Path)
    ap.add_argument('--job',required=True)
    ap.add_argument('--min-seconds',type=float,default=0)
    ap.add_argument('--max-seconds',type=float,default=float('inf'))
    args=ap.parse_args()
    r=dict(job=args.job,errors=[],warnings=[])
    try:check(args,r)
    except Exception as exc:r['errors'].append(str(exc))
    r['status']='FAIL' if r['errors'] else ('REVIEW' if r['warnings'] else 'PASS')
    print(json.dumps(r,ensure_ascii=True,allow_nan=False))
    return 1 if r['errors'] else 0

if __name__=='__main__':sys.exit(main())
