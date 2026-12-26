"""Offline Gap8 batch inference with SoundFile decoding on Windows."""
from pathlib import Path
import os, sys, json, re

def main():
    rows = json.loads(Path(sys.argv[1]).read_text('utf-8-sig'))
    dest = Path('audio')
    dest.mkdir(exist_ok=True)
    assert rows and len(set(t['id'] for t in rows)) == len(rows)
    for t in rows:
        if not re.fullmatch('[a-zA-Z0-9_-]+', t['id']) or not t['text'].strip():
            raise ValueError(t)
        if t.get('reference') and not Path(t['reference']).is_file():
            raise FileNotFoundError(t['reference'])
    todo = [t for t in rows if not (dest / (t['id'] + '.wav')).exists()]
    if not todo:
        return
    os.environ.setdefault('HF_HOME', str(Path('.models').resolve()))
    os.environ.setdefault("ONEDNN_PRIMITIVE_CACHE_CAPACITY","24")
    os.environ.setdefault("DNNL_PRIMITIVE_CACHE_CAPACITY","24")
    import soundfile as sf, torch, torchaudio, numpy as np

    def _sf_load(uri, *args, **kwargs):
        data, sr = sf.read(str(uri), dtype='float32', always_2d=True)
        return torch.from_numpy(data.T.copy()), sr

    torchaudio.load = _sf_load

    os.environ["HF_HUB_OFFLINE"]="1"
    os.environ["TRANSFORMERS_OFFLINE"]="1"
    from voxcpm import VoxCPM

    import voxcpm.model.voxcpm2 as impl
    def readonly_weights(path,device='cpu'):
        import mmap,struct
        with open(path,'rb') as f:
            n=struct.unpack('<Q',f.read(8))[0]
            head=json.loads(f.read(n))
            data=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
        dt={'BF16':torch.bfloat16,'F32':torch.float32,'F16':torch.float16,'I64':torch.int64,'I32':torch.int32,'BOOL':torch.bool}
        out={}
        for k,v in head.items():
            if k=='__metadata__':continue
            lo,hi=v['data_offsets']
            out[k]=torch.frombuffer(memoryview(data)[8+n+lo:8+n+hi],dtype=dt[v['dtype']]).reshape(v['shape'])
        return out
    impl.load_file=readonly_weights

    model_dir = os.environ['VOX']
    for fn in ['model.safetensors','audiovae.pth','config.json','tokenizer.json']:
        if not (Path(model_dir)/fn).is_file():raise FileNotFoundError('Missing VoxCPM2 model file: '+fn)
    m = VoxCPM.from_pretrained(model_dir, load_denoiser=False, optimize=False, device='cpu')
    # Encode the exact same dry speaker once per batch. Avoid a cold librosa/Numba JIT on Windows.
    from functools import lru_cache
    import math
    from scipy.signal import resample_poly
    from types import SimpleNamespace
    def load_anchor(wav_path,sr,mono=True):
        a,rate=sf.read(str(wav_path),dtype='float32',always_2d=True)
        a=a.mean(axis=1)
        if rate!=sr:
            g=math.gcd(rate,sr)
            a=resample_poly(a,sr//g,rate//g).astype('float32')
        return np.ascontiguousarray(a),sr
    impl.librosa=SimpleNamespace(load=load_anchor)
    m.tts_model._encode_wav=lru_cache(maxsize=1)(m.tts_model._encode_wav)
    print('Gap8 reference ready',flush=True)
    for t in todo:
        torch.manual_seed(int(t.get('seed', 521)))
        style = t['direction']
        wav = m.generate(
            text='(' + style + ')' + t['text'],
            reference_wav_path=str(Path(__file__).resolve().parents[1]/'assets/Gap8.wav'),
            max_len=max(70,16*len(t['text'].split())+28),
            cfg_value=2.0,
            inference_timesteps=6,
            normalize=False,
            denoise=False,
        )
        if not np.isfinite(wav).all() or np.max(np.abs(wav)) < 0.001:
            raise ValueError('Invalid take ' + t['id'])
        path = dest / (t['id'] + '.wav')
        tmp=path.with_suffix('.partial.wav')
        sf.write(tmp, wav, m.tts_model.sample_rate, subtype='PCM_24')
        tmp.replace(path)
        print(path, round(len(wav) / m.tts_model.sample_rate, 2), flush=True)

if __name__ == '__main__':
    main()

