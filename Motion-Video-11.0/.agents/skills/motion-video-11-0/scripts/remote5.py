"""Run on the actual Remote host. No account, server or credential configuration."""
import argparse,hashlib,json,os,shutil,subprocess as sp,sys,time
from pathlib import Path as P
import drama11 as fish
S=P(__file__).resolve().parents[1]
def run(*args,cwd=None):
 sp.run([sys.executable,'-B','-X','utf8',*map(str,args)],check=True,cwd=cwd)
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--test-voice',action='store_true')
 ap.add_argument('--hash',action='store_true')
 a=ap.parse_args()
 for cmd in ['ffmpeg','ffprobe']:
  if not shutil.which(cmd):raise SystemExit('Missing '+cmd)
 fish.prepare()
 if a.hash:
  with fish.MODEL.open('rb') as file:
   if hashlib.file_digest(file,'sha256').hexdigest()!='5cb86588eff6404f4482830cfd3d69713f27115c02530a29f772535262fb7826':raise SystemExit('Check Q2_K model hash')
 run(S/'scripts/drama11.py','--check')
 run(S/'scripts/spot.py','--check')
 run('-c','import faster_whisper, PIL, soundfile, scipy, playwright.sync_api')
 if a.test_voice:
  from tempfile import mkdtemp
  dest=P(mkdtemp(prefix='MGV5-test-',dir=fish.ROOT))
  example=json.loads((S/'examples/test11/voiceFish.json').read_text('utf8'))
  example['lines']=example['lines'][:1]
  (dest/'voice.json').write_text(json.dumps(example,ensure_ascii=False),'utf8')
  print('Test folder',dest,flush=True)
  start=time.monotonic()
  run(S/'scripts/voice.py',cwd=dest)
  meta=json.loads((dest/'review/voice9.json').read_text('utf8'))
  if meta['engine']!=fish.ENGINE or not (dest/'audio/voice.wav').is_file():raise RuntimeError('Wrong voice')
  print('Review flags:',[x['id'] for x in meta['lines'] if x.get('review')])
  print('Listen before approval:',dest/'audio/voice.wav',round(time.monotonic()-start,1),'seconds')
if __name__=='__main__':main()
