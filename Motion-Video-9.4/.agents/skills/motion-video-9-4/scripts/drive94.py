"""Prepare a private Drive exchange. Transport is performed by the connected agents."""
import argparse,json,subprocess,sys
from pathlib import Path as P
import muse94 as m
from plan71 import load,require,compile71,itemid
from nano7 import digest
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('action',choices=['export','receive']);ap.add_argument('job');ap.add_argument('revision')
 ap.add_argument('--folder',type=P);a=ap.parse_args()
 job=itemid(a.job);rev=itemid(a.revision)
 plan=load('plan71.json');_,jobs=compile71(plan)
 require(load('review/nano7-jobs.json')==jobs,'Prepare current plan first')
 states=m.queue(jobs);base=P('review/to-muse');path=base/'requests.json'
 ident=dict(job=job,revision=rev,plan=digest(P('plan71.json')),voice=digest(P('cues.json')))
 if a.action=='export':
  entries=[]
  for r in states:
   i=r['id']
   if r['status']=='done':continue
   if r['status']=='ready':
    subprocess.run([sys.executable,str(P(m.__file__)),'start',i],check=True,stdout=subprocess.DEVNULL)
    r=load(m.D/(i+'.json'))
   name=i+'-'+r['ticket'];d=base/name;req=load(d/'request.json')
   require(req['key']==r['key'] and all(digest(d/f['file'])==f['sha256'] for f in req['refs']),'Stale references')
   b=next(b for b in plan['beats'] if i in b['assets'])
   entries.append(dict(folder=name,**req,beat=b['id'],speech=b['speech'],purpose=b['purpose'],action=b['action'],camera=b['camera'],focus=b['focus'],join=b['join'],hits=b.get('hits9',[])))
  m.write(path,dict(**ident,images=entries))
  print('WAITING_MUSE_IMAGES',path,len(entries),'Send only listed folders and requests.json');return
 manifest=load(path)
 require(all(manifest[k]==v for k,v in ident.items()),'Script or job changed. Re-export')
 folder=a.folder
 require(folder and folder.is_dir(),'Choose downloaded Drive results directory')
 reply=load(folder/'delivery.json')
 require(all(reply.get(k)==v for k,v in ident.items()),'Wrong job, revision, plan or cues')
 wanted={e['id']:e for e in manifest['images']}
 found={e['id']:e for e in reply['images']}
 require(len(found)==len(reply['images']) and found.keys()<=wanted.keys(),'Duplicate or unplanned file ID')
 report=dict(**ident,accepted=[],fix=[])
 for i,e in wanted.items():
  try:
   h=found.get(i);require(h and h.get('ticket')==e['ticket'],'Missing or stale ticket')
   name=h['file'];require(P(name).name==name and P(name).stem==e['folder'] and P(name).suffix.lower() in ['.png','.jpg','.jpeg','.webp'],'Bad filename')
   src=folder/name
   require(src.is_file() and src.resolve().is_relative_to(folder.resolve()) and not src.is_symlink(),'Missing image')
   sha=digest(src)
   require(not h.get('sha256') or sha==h['sha256'],'File hash differs')
   require(h.get('drive_id') and h.get('observed','').strip() and h.get('approved') is True,'No Drive ID or visual review')
   r=load(m.D/(i+'.json'))
   require(r.get('ticket')==e['ticket'] and r['key']==e['key'],'Stale request')
   if r['status']!='done':
    matte=P('assets/matte')/(e['folder']+'.png')
    cmd=[sys.executable,str(P(m.__file__)),'accept',i,'--ticket',e['ticket'],'--model','Muse Chat','--raw',str(src),'--file',str(matte if matte.exists() else src)]
    p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8',errors='replace')
    require(p.returncode==0,p.stderr.strip().splitlines()[-1:] or 'Import failed')
   receipt=load('review/nano7-'+i+'.json')
   require(receipt['download_sha256']==sha and receipt['ticket']==e['ticket'],'Changed delivered file, assign new ID')
   report['accepted'].append(dict(id=i,ticket=e['ticket'],drive_id=h['drive_id'],sha256=sha))
  except Exception as error:report['fix'].append(dict(id=i,reason=str(error)))
 m.write(P('review/receipt94.json'),report)
 print(json.dumps(report,ensure_ascii=False))
 if report['fix']:raise SystemExit(2)
 require(all(r['status']=='done' for r in m.queue(jobs)),'Missing images')
 print('FILES_RECEIVED. Run plan71.py inspect and review before editing.')
if __name__=='__main__':main()
