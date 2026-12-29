"""Muse Chat job handoff and local asset checks."""
from pathlib import Path as P
import argparse,json,hashlib,os

from PIL import Image,ImageOps
from plan71 import compile71,load,require,local,itemid
import nano7
D=P('review/muse94')
def write(p,v):
 p.parent.mkdir(exist_ok=True,parents=True)
 temp=p.with_suffix('.part')
 temp.write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8')
 temp.replace(p)
def queue(jobs):
 D.mkdir(parents=True,exist_ok=True)
 rows=[]
 for j in jobs:
  key=hashlib.sha256(json.dumps(j,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
  name=itemid(j['id']);p=D/(name+'.json');output=P(j['out'])
  state=load(p) if p.exists() else {}
  if state.get('key')!=key:
   require(state.get('status')!='pending' and not output.exists(),'Changed pending or existing job. Resolve first or use fresh ID: '+name)
   state=dict(key=key,status='ready',attempt=0,history=[])
  receipt=P('review/nano7-'+name+'.json')
  if state['status']=='pending' and receipt.is_file() and output.is_file():
   rec=load(receipt)
   require(rec.get('job')==j and rec.get('provider')=='muse-chat' and rec.get('result',{}).get('sha256')==nano7.digest(output),'Incomplete import. Check receipt and PNG: '+name)
   state.update(status='done',sha256=rec['result']['sha256'],source=rec['request_id'])
  if state['status']=='done':
   require(output.is_file() and nano7.digest(output)==state['sha256'],'Changed result '+name)
  elif output.exists():raise ValueError('Unexpected file, inspect before continuing: '+str(output))
  state.update(id=name,model='Muse Chat',ratio=j['ratio'],resolution='2K' if j['role'] in ('hero','detail') else '1K',count=1,refs=[str(local(f)) for f in j['refs']],prompt=j['prompt'],output=j['out'])
  write(p,state);rows.append(state)
 return rows
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('action',choices=['queue','start','retry','accept'])
 ap.add_argument('id',nargs='?')
 for k in ('reason','model','request-id','ticket','file','raw'):ap.add_argument('--'+k)
 a=ap.parse_args()
 _,jobs=compile71(load('plan71.json'))
 require(load('review/nano7-jobs.json')==jobs,'Re-run plan71.py prepare')
 rows=queue(jobs)
 if a.action=='queue':
  for r in rows:print(r['status'],r['id'],r['resolution'],D/(r['id']+'.json'))
  return
 i=itemid(a.id);p=D/(i+'.json')
 require(i in [r['id'] for r in rows],'Unknown job')
 r=load(p);j=next(x for x in jobs if x['id']==i)
 if a.action=='start':
  require(r['status']=='ready','Job already submitted or complete: '+i)

  import secrets,shutil
  ticket=secrets.token_hex(12)
  folder=P('review/to-muse')/(i+'-'+ticket)
  folder.mkdir(parents=True)
  refs=[]
  for num,f in enumerate(r['refs'],1):
   target=folder/('ref-%02d'%num+P(f).suffix.lower())
   shutil.copyfile(f,target)
   refs.append(dict(file=target.name,sha256=nano7.digest(target)))
  write(folder/'request.json',dict(id=i,ticket=ticket,key=r['key'],role=j['role'],prompt=r['prompt'],ratio=r['ratio'],resolution=r['resolution'],background=j['background'],refs=refs,output=i+'-'+ticket+'.png'))
  r.update(status='pending',attempt=r['attempt']+1,ticket=ticket)
  print('SEND',folder)
 elif a.action=='retry':
  require(r['status']=='pending' and a.reason and len(a.reason.strip())>=8,'Confirm visible failure with --reason')
  r['history'].append(dict(attempt=r['attempt'],failure=a.reason));r.update(status='ready')
 else:
  require(r['status']=='pending' and a.model==r['model'] and a.file,'Check pending job, Muse Chat and returned file')
  require(a.ticket and a.ticket==r.get('ticket'),'Wrong or expired Muse ticket')
  require(P(a.raw or a.file).stem==i+'-'+a.ticket,'Use original Muse file with the assigned name')
  if a.request_id:
   require(a.request_id.strip() and '://' not in a.request_id and len(a.request_id)<256,'Use the Muse result ID, not a URL')
  src=P(a.file);raw=P(a.raw or a.file)
  require(raw.is_file() and src.is_file(),'Missing original image or matte')
  require(nano7.digest(raw) not in {s['sha256'] for s in j['sources']},'Returned reference instead of new image')
  with Image.open(raw) as im:im.verify()
  out=P(j['out']);out.parent.mkdir(exist_ok=True,parents=True)
  require(out.resolve().is_relative_to(P.cwd().resolve()) and not out.exists(),'Output collision')
  tmp=out.with_suffix('.part.png')
  try:
   with Image.open(src) as im:
    img=ImageOps.exif_transpose(im).convert('RGBA' if j['background']=='transparent' else 'RGB')
    x,y=map(int,j['ratio'].split(':'))
    require(abs(img.width*y/(img.height*x)-1)<.06,'Keep planned aspect ratio, preserve canvas on extraction')
    img.save(tmp)
   res=nano7.inspect(dict(j,out=str(tmp)))
   for f in j['refs']+[v['out'] for v in jobs if P(v['out']).is_file()]:
    with Image.open(f) as im:
     require(im.size!=img.size or im.convert('RGBA').tobytes()!=img.convert('RGBA').tobytes(),'Duplicate pixels '+str(f))
   record=a.request_id.strip() if a.request_id else 'local-sha256:'+nano7.digest(raw)
   receipt=dict(ticket=a.ticket,job=j,result=res,provider='muse-chat',model=j['model'],ui_model=a.model,request_id=record,identity_kind="muse" if a.request_id else "local",download_sha256=nano7.digest(raw),attempt=r['attempt'])
   write(P('review/nano7-'+i+'.json'),receipt)
   tmp.replace(out);r.update(status='done',sha256=res['sha256'],source=record)
  finally:tmp.unlink(missing_ok=True)
 write(p,r)
 ack=dict(id=i,ticket=r.get('ticket'),status=r['status'],sha256=r.get('sha256'))
 if r['status']=='done':write(P('review/from-muse')/(i+'-ack.json'),ack)
 print(json.dumps(ack,ensure_ascii=False))
if __name__=='__main__':main()
