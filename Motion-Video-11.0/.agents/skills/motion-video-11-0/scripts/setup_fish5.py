"""Provision the current host explicitly. Reuse weights supplied by the operator."""
import hashlib,os,shutil,subprocess as sp,sys,tempfile,urllib.request,zipfile
from pathlib import Path as P
from drama11 import ROOT,BIN,MODEL
REV='2d3d5067b164a4e6859b1790c56a10bb6ffa2338'
GGUF_REV='060acc8e5d9e5d16baf647c775dfe1a1438f5f35'
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
 if '--install' not in sys.argv:raise SystemExit('Read Fish Audio Community License first. --install provisions this host (~17 GB).')
 ROOT.mkdir(parents=True,exist_ok=True)
 vs=ROOT/'VoiceStudio'
 if not (vs/'backend/engines/audiocpp/drama3.py').is_file():
  if vs.exists():raise FileExistsError('Preserve existing VoiceStudio. Choose another MV11_FISH_HOME.')
  with tempfile.TemporaryDirectory(dir=ROOT) as d:
   repo=P(d)/'source'
   def git(*args):sp.run(['git','-C',str(repo),*args],check=True)
   repo.mkdir();git('init','-q');git('remote','add','origin','https://github.com/debpalash/VoiceStudio.git')
   git('fetch','--depth=1','--filter=blob:none','origin',REV)
   git('checkout','FETCH_HEAD','--','backend','LICENSE')
   vs.mkdir()
   for f in ('backend','LICENSE'):shutil.move(str(repo/f),str(vs/f))
 if not BIN.exists():
  if os.name!='nt':raise RuntimeError('Install audio.cpp v0.9.7 for this OS in MV11_FISH_HOME')
  with tempfile.TemporaryDirectory(dir=ROOT) as d:
   z=P(d)/'cpu.zip'
   urllib.request.urlretrieve('https://github.com/0xShug0/audio.cpp/releases/download/v0.9.7/audio-v0.9.7-bin-windows-x64-cpu-portable.zip',z)
   if digest(z)!='d6eb194ad9e009d962ac0274825bb042e12d9db82976ca992d6c27cbc6bd078f':raise ValueError('Runtime checksum')
   with zipfile.ZipFile(z) as w:
    for e in w.infolist():
     if (ROOT/e.filename).exists():raise FileExistsError(e.filename)
    w.extractall(ROOT)
 if not MODEL.exists():
  if shutil.disk_usage(ROOT).free<19*1024**3:raise RuntimeError('Need 19 GiB free')
  from huggingface_hub import hf_hub_download
  hf_hub_download('Jmica/Drama-3-GGUF',filename=MODEL.name,revision=GGUF_REV,local_dir=str(ROOT))
 sp.run([sys.executable,'-B',str(P(__file__).with_name('remote5.py')),'--hash'],check=True)
if __name__=='__main__':main()
