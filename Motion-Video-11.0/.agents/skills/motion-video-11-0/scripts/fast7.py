"""Reuse a verified visual master when only the mix changes. Keep draft, clean and captioned output separate."""
import hashlib,json,os,shutil,subprocess as sp,time,sys,uuid
from pathlib import Path
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as stream:
        for chunk in iter(lambda:stream.read(2**20),b''):h.update(chunk)
    return h.hexdigest()
def key(cfg):
    h=hashlib.sha256(json.dumps(cfg,sort_keys=True).encode())
    for name in ['fast7.py','seek_render.py']:
        h.update(Path(__file__).with_name(name).read_bytes())
    for p in sorted(Path('.').rglob('*')):
        if p.parts[0] in ('node_modules','review','.git','exports','frames','audio') or not p.is_file():continue
        if p.as_posix() in ('mix.wav','sound.json','voice.json','hooks.json','plan71.json','images7.json','plan71.example.json') or p.suffix in ['.log','.md','.srt']:continue
        h.update(p.as_posix().encode());h.update(sha(p).encode())
    for p in [Path('review/subtitles6.json'),Path('node_modules/three/package.json'),Path('node_modules/gsap/package.json')]:
        if p.exists():h.update(sha(p).encode())
    if cfg.get('audio_reactive'):
        for p in sorted(Path('audio').glob('*.wav'))+[Path('mix.wav')]:
            h.update(p.name.encode());h.update(sha(p).encode())
    return h.hexdigest()
def master7(cfg,draft,render):
    if draft:return render(cfg,True)
    path=Path('review/cache7-'+('clean' if cfg.get('capcut_base') else 'sub')+'.json')
    stamp=key(cfg)
    if '--fresh' not in sys.argv and path.exists():
        try:
            meta=json.loads(path.read_text(encoding='utf8'));p=Path(meta['file'])
            if (meta['key']==stamp and p.resolve().parent==path.resolve().parent and p.suffix=='.mp4' and p.is_file() and sha(p)==meta['sha']):
                print('Verified visual master reused:',p)
                old=meta['seek'];old.update(reused=True,seconds=0,master=str(p))
                Path('review/seek.json').write_text(json.dumps(old,indent=2),encoding='utf8')
                return p
        except (ValueError,KeyError,OSError):pass
    p=render(cfg,False)
    seek=json.loads(Path('review/seek.json').read_text(encoding='utf8'))
    if stamp==key(cfg):
        path.write_text(json.dumps(dict(file=str(p),key=stamp,sha=sha(p),seek=seek),indent=2),encoding='utf8')
    return p
def encode7(master,dst,n):
    from mix_engine96 import check_mix96
    check_mix96(n)
    out=Path(dst)
    if out.exists():raise FileExistsError(out)
    temp=out.with_name('encode7-'+uuid.uuid4().hex+'.mp4')
    start=time.monotonic()
    common=['ffmpeg','-nostdin','-n','-v','error','-i',str(master),'-i','mix.wav','-map','0:v:0','-map','1:a:0','-t',str(n/30),'-vf','setsar=1,format=yuv420p,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709']
    end='-profile:v main -level:v 4.0 -bf 1 -b:v 15M -pix_fmt yuv420p -fps_mode cfr -video_track_timescale 30 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -profile:a aac_low -ar 44100 -ac 2 -b:a 256k -movflags +faststart+use_metadata_tags -metadata bitrate=15000000 -metadata maxrate=0'.split()
    cpu='-c:v libx264 -preset medium -x264-params colorprim=bt709:transfer=bt709:colormatrix=bt709 -refs 3 -b_strategy 0'.split()
    gpu='-c:v h264_nvenc -preset p6 -tune hq -rc vbr -maxrate 20M -bufsize 30M -rc-lookahead 20 -spatial-aq 1 -aq-strength 5 -multipass qres'.split()
    tries=[cpu] if '--cpu' in sys.argv else [gpu.copy(),gpu,cpu]
    try:
        for opts in tries:
            direct=opts is not gpu and opts is not cpu
            inputs=common
            tail=end
            if direct:
                # Native 8-bit 4:2:0 master, decoded surfaces remain on the NVIDIA card.
                inputs=common[:5]+['-hwaccel','cuda','-hwaccel_output_format','cuda']+common[5:-2]
                i=end.index('-pix_fmt')
                tail=end[:i]+end[i+2:]
                tail=tail[:tail.index('-color_range')]+['-bsf:v','h264_metadata=video_full_range_flag=0:colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:sample_aspect_ratio=1/1']+tail[tail.index('-c:a'):]
            res=sp.run(inputs+opts+tail+[str(temp)],stderr=sp.PIPE)
            if not res.returncode:
                report=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(temp)]))
                v,a=report['streams'][:2]
                if (v['codec_name'],v['profile'],v['level'],v['width'],v['height'],v.get('nb_frames'),v['avg_frame_rate'],v.get('color_space'),v.get('time_base'),a['codec_name'],a['sample_rate'])==('h264','Main',40,1080,1920,str(n),'30/1','bt709','1/30','aac','44100'):
                    if out.exists():raise FileExistsError(out)
                    temp.rename(out)
                    data=dict(decoder="cuda" if direct else "auto",encoder=opts[1],seconds=round(time.monotonic()-start,3),frames=n,video_bps=v.get('bit_rate'),master=str(master))
                    print(data);Path('review/encode7.json').write_text(json.dumps(data,indent=2),encoding='utf8')
                    return
            temp.unlink(missing_ok=True)
            print('Encoder rejected:',opts[1],res.stderr.decode('utf8','replace')[:280])
        raise RuntimeError('No verified encoder output')
    finally:temp.unlink(missing_ok=True)
