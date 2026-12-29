"""Resumable Fish Q2_K fetch for hosted Linux. No credentials or redirected URLs in logs."""
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import hashlib,json,os,shutil,time,urllib.request
from drama11 import ROOT,MODEL
SIZE=17053647360
DIGEST='5cb86588eff6404f4482830cfd3d69713f27115c02530a29f772535262fb7826'
URL='https://huggingface.co/Jmica/Drama-3-GGUF/resolve/060acc8e5d9e5d16baf647c775dfe1a1438f5f35/'+MODEL.name
BLOCK=16*1024**2
def fetch(start):
 end=min(SIZE,start+BLOCK)-1
 request=urllib.request.Request(URL,headers={'Range':f'bytes={start}-{end}','Accept-Encoding':'identity'})
 for retry in range(6):
  try:
   with urllib.request.urlopen(request,timeout=90) as r:
    if r.status!=206 or r.getheader('Content-Range')!=f'bytes {start}-{end}/{SIZE}':raise ValueError('Unexpected range')
    data=r.read(end-start+2)
    if len(data)!=end-start+1:raise ValueError('Incomplete range')
    return start,data
  except Exception as e:
   if retry==5:raise RuntimeError(f'Range {start}: {type(e).__name__}. Rerun to resume.') from None
   time.sleep(min(20,2**retry))
def main():
 import fcntl
 ROOT.mkdir(parents=True,exist_ok=True)
 with (ROOT/'download.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  if MODEL.exists():return
  partial=MODEL.with_suffix('.mgv-part')
  state=MODEL.with_suffix('.mgv-state')
  done=json.loads(state.read_text()) if partial.exists() and state.exists() else {}
  partial.touch()
  with partial.open('r+b') as out:
   for a,h in list(done.items()):
    out.seek(int(a))
    if hashlib.sha256(out.read(min(BLOCK,SIZE-int(a)))).hexdigest()!=h:del done[a]
   missing=[i for i in range(0,SIZE,BLOCK) if str(i) not in done]
   if shutil.disk_usage(ROOT).free<len(missing)*BLOCK+2*1024**3:raise OSError('Insufficient disk for Q2_K')
   limit=int(os.getenv('MV11_FETCH_WINDOW','0'));began=time.monotonic()
   with ThreadPoolExecutor(4) as pool:
    for j in range(0,len(missing),12):
     if j and limit and time.monotonic()-began>=limit:
      print('RESUME_DOWNLOAD',len(done),flush=True)
      raise SystemExit(75)
     for result in as_completed([pool.submit(fetch,i) for i in missing[j:j+12]]):
      i,data=result.result()
      out.seek(i);out.write(data);out.flush()
      done[str(i)]=hashlib.sha256(data).hexdigest()
      tmp=state.with_suffix('.mgv-tmp')
      tmp.write_text(json.dumps(done));tmp.replace(state)
     print('Q2_K verified ranges:',len(done),'/',(SIZE+BLOCK-1)//BLOCK,flush=True)
   out.truncate(SIZE);out.seek(0)
   if hashlib.file_digest(out,'sha256').hexdigest()!=DIGEST:raise ValueError('Fish Q2_K SHA256 mismatch')
  partial.rename(MODEL);state.unlink(missing_ok=True)
if __name__=='__main__':main()
