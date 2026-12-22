"""Use a working local Python stack or create a dedicated one, never modify global pip."""
from pathlib import Path
import sys,os,shutil,subprocess as sp,venv
run=Path.home()/'.cache'/'makemotionvideo'/'v1'
run.mkdir(parents=True,exist_ok=True)
def call(*args):
    sp.run([str(x) for x in args],check=True)
def works(py,code):
    return Path(py).is_file() and sp.run([str(py),'-c',code],stdout=sp.DEVNULL,stderr=sp.DEVNULL).returncode==0
for cmd in ['node','npm','ffmpeg','ffprobe']:
    if not shutil.which(cmd):raise SystemExit('Missing '+cmd+' — see references/01-install.md')
if tuple(map(int,sp.check_output(['node','-p','process.versions.node'],text=True).strip().split('.')[:2]))<(22,12):raise SystemExit('Node >=22.12 required')
npm=shutil.which('npm.cmd' if os.name=='nt' else 'npm')
hf=run/'node_modules/hyperframes/package.json'
if not hf.exists():
    call(npm,'install','--prefix',run,'--no-audit','--no-fund','hyperframes@0.10.58')
env=run/'venv'
local=env/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
probe="import torch,torchaudio,numpy,PIL,soundfile,scipy,faster_whisper,playwright.sync_api;from omnivoice import OmniVoice;assert hasattr(OmniVoice,'create_voice_clone_prompt')"
py=next((p for p in [sys.executable,local] if works(p,probe)),None)
if not py:
    if not local.exists():venv.create(env,with_pip=True)
    py=local
    call(py,'-m','pip','install','--upgrade','pip')
    call(py,'-m','pip','install','torch==2.11.0','torchaudio==2.11.0',*(['--index-url','https://download.pytorch.org/whl/cpu'] if sys.platform!='darwin' else []))
    call(py,'-m','pip','install','omnivoice==0.2.1','soundfile','numpy','scipy','pillow','faster-whisper==1.2.1','playwright')
    call(py,'-c',probe)
if not works(py,"from playwright.sync_api import sync_playwright;from pathlib import Path;p=sync_playwright().start();assert Path(p.chromium.executable_path).is_file() or Path('C:/Program Files/Google/Chrome/Application/chrome.exe').is_file();p.stop()"):
    call(py,'-m','playwright','install','chromium')
if '--models' in sys.argv:
    call(py,'-c',"from huggingface_hub import snapshot_download;snapshot_download('k2-fsa/OmniVoice');from faster_whisper import WhisperModel;WhisperModel('small',device='cpu',compute_type='int8')")
(run/'python.txt').write_text(str(py),encoding='utf8')
print('NEON_PYTHON',py,'\nHYPERFRAMES',run/'node_modules/.bin'/('hyperframes.cmd' if os.name=='nt' else 'hyperframes'))

call(py,Path(__file__).with_name('seek_render.py'),'--setup')
