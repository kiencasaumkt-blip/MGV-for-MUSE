"""Create isolated job tools, never edit global packages or Antigravity settings."""
from pathlib import Path
import sys,os,shutil,subprocess as sp,argparse,venv
base=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument('project',type=Path);p.add_argument('--voice',action='store_true');a=p.parse_args()
 job=a.project.resolve()
 if job==base or base in job.parents:sys.exit('Select a separate working folder')
 if not shutil.which('ffmpeg'):sys.exit('Install FFmpeg on PATH first')
 job.mkdir(exist_ok=True,parents=True)
 if a.voice:
  mode=job/'.vox'
  if not mode.exists():venv.create(mode,with_pip=True)
  py=mode/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
  env=dict(os.environ,PIP_NO_CACHE_DIR='1')
  for packages in [['torch==2.11.0','torchaudio==2.11.0','--index-url','https://download.pytorch.org/whl/cpu'],[str(base/'vendor/voxcpm-2.0.3-py3-none-any.whl'),'soundfile','numpy','scipy','transformers==4.57.6']]:
   sp.run([str(py),'-m','pip','install',*packages],env=env,cwd=job,check=True)
  sp.run([str(py),'-c','from voxcpm import VoxCPM; import soundfile,torch; print(torch.__version__)'],check=True,cwd=job)
if __name__=='__main__':main()
