"""Look up candidate stills. Source rights must be checked against the original page."""
import json,sys,os,time,html,re,urllib.request as web,urllib.parse as url,hashlib,argparse
from pathlib import Path
def request(base,params,extra=None):
 headers={'Accept':'application/json','User-Agent':'MotionVideo71/1.0 (desktop video preproduction)'}
 headers.update(extra or {})
 req=web.Request(base+'?'+url.urlencode(params),headers=headers)
 with web.urlopen(req,timeout=18) as res:return json.loads(res.read(4_000_000))
def search(q,engine):
 if engine=='brave':
  k=os.environ.get('BRAVE_SEARCH_API_KEY')
  if not k:raise ValueError('Set up an authorized Brave Search key or use Openverse.')
  j=request('https://api.search.brave.com/res/v1/images/search',dict(q=q,count=12,safesearch='strict'),{'X-Subscription-Token':k})
  for x in j.get('results',[]):
   p=x.get('properties',{})
   yield x.get('title'),p.get('url'),x.get('url'),None,None,p.get('width'),p.get('height')
 elif engine=='commons':
  j=request('https://commons.wikimedia.org/w/api.php',dict(action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=12,prop='imageinfo',iiprop='url|size|mime|extmetadata',format='json'))
  if j.get('error'):raise ValueError(j['error'].get('code'))
  for item in j.get('query',{}).get('pages',{}).values():
   for x in item.get('imageinfo',[]):
    if x.get('mime') not in ('image/jpeg','image/png','image/webp'):continue
    info=lambda k:html.unescape(re.sub('<[^>]*>','',x.get('extmetadata',{}).get(k,{}).get('value','')))[:280]
    yield item.get('title'),x.get('url'),x.get('descriptionurl'),info('Artist'),info('LicenseShortName'),x.get('width'),x.get('height')
 else:
  j=request('https://api.openverse.org/v1/images/',dict(q=q,page_size=12,license_type='commercial,modification'))
  for x in j.get('results',[]):
   if x.get('mature') or x.get('license') not in ('by','by-sa','cc0','pdm'):continue
   yield x.get('title'),x.get('url'),x.get('foreign_landing_url'),x.get('creator'),x.get('license_url') or x.get('license'),x.get('width'),x.get('height')
def run():
 ap=argparse.ArgumentParser();ap.add_argument('--query');ap.add_argument('--engine',choices=['auto','openverse','commons','brave'],default='auto');ap.add_argument('--refresh',action='store_true')
 a=ap.parse_args()
 queries=[a.query] if a.query else [q for i in json.loads(Path('plan71.json').read_text(encoding='utf-8-sig'))['images'] for q in i.get('queries',[]) if q.strip()]
 if not queries:raise SystemExit('Fill queries in plan71.json or supply --query')
 folder=Path('review/scout71');folder.mkdir(parents=True,exist_ok=True);out=[]
 for q in dict.fromkeys(queries):
  if len(q)>180 or not q.strip():raise ValueError('Use a short, public visual description')
  dst=folder/(hashlib.sha256((a.engine+q).encode()).hexdigest()[:16]+'.json')
  rows=[]
  if dst.exists() and not a.refresh:rows=json.loads(dst.read_text(encoding='utf8'))
  if not rows:
   engines=['openverse','commons'] if a.engine=='auto' else [a.engine]
   for name in engines:
    try:
     for title,direct,source,who,license,w,h in search(q,name):
      if not all(str(x).startswith('https://') for x in (direct,source)):continue
      rows.append(dict(query=q,provider=name,title=title,download=direct,source=source,author=who,license_hint=license,width=w,height=h))
    except Exception as e:print(q,name,type(e).__name__,str(e)[:110])
    time.sleep(.4)
    if len(rows)>=4:break
   if rows:dst.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
  out+=rows
  print(len(rows),q)
 (folder/'candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
 print('Review originals and rights. If irrelevant, rewrite the query or search original sources in browser.')
if __name__=='__main__':run()
