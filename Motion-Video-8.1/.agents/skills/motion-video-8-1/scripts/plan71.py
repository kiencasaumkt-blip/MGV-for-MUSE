"""Preproduction: spoken beats -> local reference inventory -> Nano Banana 3 -> approved artwork -> edit."""
from pathlib import Path as P
import json,hashlib,re,sys,subprocess as sp,argparse,html,os
from PIL import Image
import nano7
S=P(__file__).resolve().parent
MODEL='gemini-nano-banana-3'
def load(p):return json.loads(P(p).read_text(encoding='utf-8-sig'))
def dump(p,x):
 p=P(p);p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
def require(x,msg):
 if not x:raise ValueError(msg)
def itemid(v):
 require(isinstance(v,str) and re.fullmatch('[A-Za-z0-9_-]{1,72}',v),'Bad ID '+str(v))
 return v
def unique(items):
 out={}
 for i in items:
  name=itemid(i['id']);require(name not in out,'Repeated ID '+name);out[name]=i
 return out
def clean(x):
 return isinstance(x,str) and x.strip().lower() not in ('','tbd','todo','...','…','n/a','-') and 'REPLACE' not in x
def need(o,*keys):
 for k in keys:require(clean(o.get(k)),str(o.get('id','reference'))+' missing '+k)
def local(p):
 path=P(p).resolve()
 require(path.is_relative_to(P.cwd().resolve()) and path.is_file(),'Missing project file '+str(p))
 return path
def current():
 cues=load('cues.json');require(cues['fps']==30 and cues['lines'],'Run voice.py first')
 return [dict(id=l['id'],speech=l['speech'],start=round(l['start']*30),end=round(l['end']*30)) for l in cues['lines']]
def init():
 require(not P('plan71.json').exists(),'Keep the current plan. Create a new project or revise changed sections.')
 beats=[];images=[]
 for n,l in enumerate(current(),1):
  id='b%02d'%n
  beats.append(dict(id=id,cue=l['id'],speech=l['speech'],start=l['start'],end=l['end'],purpose='',action='',camera='',focus='',join='',assets=[id]))
  images.append(dict(id=id,role='hero',subject='',composition='',continuity='',queries=[],references=[]))
 dump('plan71.json',dict(model=MODEL,beats=beats,images=images))
 print('Edit plan71.json. Fill the performance and image needs before searching.')
def structure(p):
 require(p['model']==MODEL,'Only Nano Banana 3 is selected')
 cues=unique(current());beats=unique(p['beats']);images=unique(p['images'])
 require(beats and images,'No production plan')
 used=set();last=-1
 for b in beats.values():
  need(b,'purpose','action','camera','focus','join','speech')
  require(b['cue'] in cues and b['start']>=last and b['start']<b['end'],'Wrong beat span '+b['id'])
  last=b['end']
  require(b['assets'] and set(b['assets'])<=images.keys(),'No planned image for '+b['id'])
  require(any(images[i]['role'] in ('hero','detail','bridge') for i in b['assets']),'Missing narrative subject '+b['id'])
  used.update(b['assets'])
 for c in cues.values():
  span=[b for b in beats.values() if b['cue']==c['id']]
  require(span and span[0]['start']==c['start'] and span[-1]['end']==c['end'] and all(a['end']==b['start'] for a,b in zip(span,span[1:])),'Missing narration frames '+c['id'])
  require(' '.join(' '.join(b['speech'] for b in span).split())==' '.join(c['speech'].split()),'Speech changed '+c['id'])
 require(used==images.keys(),'Remove unplanned image jobs')
 for j in images.values():
  need(j,'subject','composition','continuity')
  require(j['role'] in ('hero','detail','foreground','backplate','bridge'),'Wrong role')
  require(j.get('queries') or j.get('references'),'Add search queries or supplied material '+j['id'])
 return beats,images
def download(p):
 beats,images=structure(p);errors=[];parents={}
 for job in images.values():
  if not job['references']:errors.append(job['id']+' needs references');continue
  for r in job['references']:
   try:
    need(r,'source','rights','path','author')
    if r.get('download'):
     path=P(r['path'])
     require(path.parent==P('assets') and re.fullmatch(r'[a-zA-Z0-9_-]+\.(png|webp|jpeg|jpg)',path.name),'Downloaded images must be assets/name.jpg, .png or .webp')
     require(parents.setdefault(str(path),r['download'])==r['download'],'Ambiguous URL for '+str(path))
     log=P('review/downloads71.json');history=load(log) if log.exists() else {}
     if path.exists():
      require(history.get(str(path.as_posix()))==dict(url=r['download'],hash=nano7.digest(local(path))),'Source collision. Use a fresh local name '+str(path))
     else:
      sp.run([sys.executable,'-X','utf8',str(S/'fetch_asset.py'),r['download'],path.name,'--page',r['source'],'--author',r['author'],'--rights',r['rights'],'--use',job['id']],check=True)
      history[path.as_posix()]=dict(url=r['download'],hash=nano7.digest(path));dump(log,history)
    local(r['path'])
   except Exception as e:errors.append(job['id']+': '+str(e))
 require(not errors,'Resolve missing references before generation:\n'+'\n'.join(errors))
def compile71(p):
 beats,images=structure(p)
 jobs=[]
 for i,j in images.items():
  require(j.get('references'),'Missing selected source '+i)
  for r in j['references']:
   need(r,'source','rights','author','path')
   with Image.open(local(r['path'])) as im:
    require(im.format in ('JPEG','PNG','WEBP'),'Unsupported format '+r['path']);im.verify()
   if r.get('download'):
    rec=load('review/downloads71.json').get(P(r['path']).as_posix())
    require(rec==dict(url=r['download'],hash=nano7.digest(P(r['path']))),'Recheck downloaded references '+i)
  uses=[b for b in beats.values() if i in b['assets']]
  j=dict(j);j['composition']+=' | Stage the key instant, not a sequence. '+uses[0]['action']+' | '+uses[0]['camera']+' | focal detail: '+uses[0]['focus']
  # For a 7.1 migration only, preserve the exact already-approved job and input hashes.
  if not (P('review/ready71.json').is_file() and P('review/nano7-'+i+'.json').is_file() and 'Soft upper left key, restrained right rim.' in load('review/nano7-'+i+'.json')['job']['prompt']):
   j['lightBrief8']=True
  jobs.append(j)
 config=dict(shots=jobs)
 return config,nano7.prepare(config)
def contact(name,entries):
 def card(e):
  i,p,title=e;src=html.escape(local(p).relative_to(P.cwd()).as_posix(),quote=True)
  return '<article><img src="../'+src+'"><b>'+html.escape(i)+'</b><p>'+html.escape(title)+'</p></article>'
 page='<!doctype html><meta charset="utf-8"><style>body{background:#eeeae5;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;font:17px system-ui;margin:4vw}article{padding:15px;background:white}img{width:100%;height:370px;object-fit:contain;background:linear-gradient(90deg,#eee 50%,#333 50%)}b{color:#ae1010;display:block;margin-top:13px}</style>'+''.join(map(card,entries))
 P('review/'+name+'.html').write_text(page,encoding='utf8')
def prepare(p):
 config,jobs=compile71(p)
 dump('images7.json',config);dump('review/nano7-jobs.json',jobs)
 contact('references71',[(j['id'],s['path'],s['source']) for j in jobs for s in j['sources']])
 rows=['# Kế hoạch hình và diễn xuất','']
 for b in p['beats']:
  rows+=['## '+b['id']+' · '+str(b['start'])+'–'+str(b['end'])+' f',b['speech'],b['purpose'],b['action'],b['camera']+' · '+b['focus'],b['join'],', '.join(b['assets']),'']
 P('review/shotlist71.md').write_text('\n\n'.join(rows),encoding='utf8')
 print(len(jobs),'reference-guided Nano Banana 3 jobs ready')
def status(p,approved=False):
 _,jobs=compile71(p)
 require(load('review/nano7-jobs.json')==jobs,'Stale plan. Run prepare before rendering images.')
 receipts=[];seen=set()
 for j in jobs:
  local(j['out']);res=json.loads(json.dumps(nano7.inspect(j)))
  require(res['sha256'] not in {r['sha256'] for r in j['sources']} and res['sha256'] not in seen,'Unchanged input or duplicate render '+j['id'])
  seen.add(res['sha256'])
  rec=load('review/nano7-'+j['id']+'.json')
  require(rec['job']==j and rec['result']==res and rec.get('provider') in ('gemini-api','antigravity') and rec.get('model')==MODEL and clean(rec.get('request_id')),'Missing or stale model record '+j['id'])
  receipts.append(dict(id=j['id'],file=j['out'],sha256=res['sha256'],model=MODEL,request_id=rec['request_id']))
 if approved:
  checks=unique(load('review/inspect71.json'))
  for r in receipts:
   c=checks.get(r['id'],{})
   require(c.get('sha256')==r['sha256'] and c.get('approved') is True,'Review generated image '+r['id'])
   need(c,'observed','edge_check')
 return receipts
def gate(edit=False):
 p=load('plan71.json');rows=status(p,True)
 expected=dict(plan=nano7.digest(P('plan71.json')),images=rows)
 require(load('review/ready71.json')==expected,'Run ready after signoff')
 if not edit:return
 catalog={r['id']:r['file'] for r in rows};art=load('paper7.json');layers=art['layers']
 for b in p['beats']:
  group=[l for l in layers if max(b['start'],l['at'])<min(b['end'],l['out'])]
  for name in b['assets']:
   require(any((l['kind']=='image' and P(l['src']).as_posix()==catalog[name]) or (l['kind']=='host' and art.get('module') and catalog[name] in l.get('textures',[])) for l in group),'Asset missing from timed scene '+b['id']+' / '+name)
 return rows
def main():
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['init','map','fetch','prepare','register','inspect','ready','verify']);ap.add_argument('--job');ap.add_argument('--model');ap.add_argument('--request-id')
 a=ap.parse_args()
 if a.stage=='init':init();return
 p=load('plan71.json')
 if a.stage=='map':structure(p);print('All spoken beats mapped')
 if a.stage=='fetch':download(p);prepare(p)
 if a.stage=='prepare':prepare(p)
 if a.stage=='register':
  _,jobs=compile71(p);j=next((x for x in jobs if x['id']==a.job),None)
  require(j and a.model==MODEL and clean(a.request_id),'Use actual Antigravity Nano Banana 3 model and job reference')
  local(j['out']);dump('review/nano7-'+j['id']+'.json',dict(job=j,result=nano7.inspect(j),provider='antigravity',model=a.model,request_id=a.request_id))
 if a.stage=='inspect':
  rows=status(p)
  contact('renders71',[(r['id'],r['file'],next(j['subject'] for j in p['images'] if j['id']==r['id'])) for r in rows])
  path=P('review/inspect71.json');prev={r['sha256']:r for r in load(path)} if path.exists() else {}
  dump(path,[dict(prev.get(r['sha256'],dict(approved=False,observed='',edge_check='')),id=r['id'],sha256=r['sha256']) for r in rows])
  print('Open review/renders71.html, examine each image and record findings in review/inspect71.json')
 if a.stage=='ready':
  rows=status(p,True);dump('review/ready71.json',dict(plan=nano7.digest(P('plan71.json')),images=rows))
  print(len(rows),'images approved. Begin editing.')
 if a.stage=='verify':gate(True);print('Verified against current layers and narration')
if __name__=='__main__':main()
