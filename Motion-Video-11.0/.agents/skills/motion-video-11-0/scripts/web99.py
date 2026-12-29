"""Local processing. Charge one ticket BEFORE each single-image external attempt."""
from pathlib import Path as P
from PIL import Image, ImageOps,ImageEnhance,ImageFilter
import json,hashlib,re,sys,math,os
def sha(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
def load(p):return json.loads(P(p).read_text('utf-8-sig'))
def output(p,o):P(p).write_text(json.dumps(o,ensure_ascii=False,indent=2),'utf8')
def reserve(task):
 folder=P('review/nano99');folder.mkdir(exist_ok=True,parents=True)
 if not task.get('id') or not task.get('reason') or len({u for u in task.get('reject',[]) if isinstance(u,str) and u.startswith('https://')})<2 or not task.get('edit_tried'):raise ValueError('Record missing physical detail, rejected URLs and failed edit')
 if (folder/'quota429').exists():raise ValueError('Quota unavailable. Continue web search.')
 for n in range(1,4):
  try:
   with (folder/f'{n}.json').open('x',encoding='utf8') as g:json.dump(task,g)
   return n
  except FileExistsError:continue
 raise ValueError('3 attempts reached for this project')
def verify(row):
 p=P(row['path'])
 if not p.is_file() or sha(p)!=row['sha256']:raise ValueError('Source changed '+str(p))
 if row['kind']=='web':
  if not row.get('url','').startswith('https://') or not row.get('credit'):raise ValueError('Record rights and author')
 elif row['kind']=='nano':
  n=row['ticket']
  if n not in (1,2,3) or load(f'review/nano99/{n}.json')['id']!=row['id'] or not row.get('request_id'):raise ValueError('Bad Nano ticket')
 elif row['kind']=='muse':
  rec=load('review/nano7-'+row['id']+'.json')
  if rec['provider']!='muse-chat' or rec['result']['sha256']!=row['sha256']:raise ValueError('Unverified Muse asset')
 elif row['kind']!='supplied':raise ValueError('Unknown source')
def process(row):
 verify(row)
 im=ImageOps.exif_transpose(Image.open(row['path'])).convert('RGBA')
 if row.get('crop'):im=im.crop(tuple(row['crop']))
 if row.get('perspective'):
  coords=row['perspective']
  if len(coords)!=8:raise ValueError('Expect 4 source corners UL LL LR UR')
  im=im.transform(im.size,Image.Transform.QUAD,coords,Image.Resampling.BICUBIC)
 im.thumbnail((2600,2600),Image.Resampling.LANCZOS)
 a=im.getchannel('A'); rgb=im.convert('RGB')
 if row.get('mask')=='isnet':
  from make_matte import mask
  a=mask(rgb,'isnet-general-use').filter(ImageFilter.GaussianBlur(.6))
 elif row.get('mask')=='disc':
  import numpy as np
  y,x=np.ogrid[:im.height,:im.width];cx,cy,r=row['circle']
  a=Image.fromarray(np.uint8(255*np.clip((r*im.width-np.hypot(x-cx*im.width,y-cy*im.height))/1.7,0,1)))
 elif row.get('mask'):a=Image.open(row['mask']).convert('L').resize(im.size)
 if not row.get('proof'):
  rgb=ImageEnhance.Color(rgb).enhance(row.get('color',0))
  rgb=ImageEnhance.Contrast(rgb).enhance(row.get('contrast',1.07))
  rgb=ImageEnhance.Brightness(rgb).enhance(row.get('gain',1))
  rgb=rgb.filter(ImageFilter.UnsharpMask(1.2,60,4))
 rgb.putalpha(a)
 if row.get('mask'):
  box=a.point(lambda x:255 if x>row.get("trim",40) else 0).getbbox()
  if not box:raise ValueError('Blank alpha')
  pad=4;rgb=rgb.crop((max(0,box[0]-pad),max(0,box[1]-pad),min(rgb.width,box[2]+pad),min(rgb.height,box[3]+pad)))
 out=P('art')/(row['id']+'.png');out.parent.mkdir(exist_ok=True)
 rgb.save(out,compress_level=2)
 return dict(file=str(out),w=rgb.width,h=rgb.height,hash=sha(out),source=row)
def audit(rows):
 used=set();h=set()
 for i in rows:
  verify(i)
  if not re.fullmatch('[A-Za-z0-9_-]+',i['id']) or i['sha256'] in h:raise ValueError('Duplicate or invalid asset')
  h.add(i['sha256'])
  if i['kind']=='nano':
   if i['ticket'] in used:raise ValueError('Reused ticket')
   used.add(i['ticket'])
def binding(plan,store):
 from plan71 import gate
 gate()
 ready=load('review/ready71.json')['images']
 for r in ready:
  src=store[r['id']]['source']
  if src['kind']!='muse' or src['sha256']!=r['sha256']:raise ValueError('Changed Muse asset')
 for b in load('plan71.json')['beats']:
  shown=set()
  for i,beat in enumerate(plan['beats']):
   end=plan['beats'][i+1]['f'] if i+1<len(plan['beats']) else plan['frames']
   if max(b['start'],beat['f'])<min(b['end'],end):
    shown.update([beat['subject'],(beat.get('secondary') or {}).get('id')])
  if not set(b['assets'])<=shown:raise ValueError('Missing timed Muse image '+b['id'])
 for key,v in store.items():
  if v['source']['id']!=key or v['hash']!=sha(v['file']):raise ValueError('Stale edit '+key)
 supplied={sha(p) for p in P('assets/supplied').rglob('*') if p.is_file() and p.suffix.lower() in ['.jpg','.jpeg','.webp','.png']}
 seen=set()
 for i,b in enumerate(plan['beats']):
  src=store[b['subject']]['source']
  if src['kind']=='supplied':
   if not b['f']<=src['at']<(plan['beats'][i+1]['f'] if i+1<len(plan['beats']) else plan['frames']):raise ValueError('Product outside specified beat')
   seen.add(src['sha256'])
 if not supplied<=seen:raise ValueError('Unused supplied product')
def prepare(rows):
 audit(rows);out={}
 for row in rows:
  out[row['id']]=process(row);print(row['id'],out[row['id']]['w'],flush=True)
 output('assets99.json',out)
if __name__=='__main__':
 if sys.argv[1]=='catalog':
  rows=[]
  for line in P('sources.jsonl').read_text('utf-8-sig').splitlines():
   if not line.strip():continue
   r=json.loads(line)
   if 'size' not in r:continue
   rows.append(dict(id=P(r['asset']).stem,path=r['asset'],kind='web',url=r['source'],credit=r['author']+' / '+r['rights'],sha256=r['sha256']))
  output('sources99.candidates.json',rows)
 elif sys.argv[1]=='reserve':print(reserve(load(sys.argv[2])))
 elif sys.argv[1]=='429':
  P('review/nano99').mkdir(exist_ok=True,parents=True);P('review/nano99/quota429').touch()
 else:prepare(load('sources99.json'))
