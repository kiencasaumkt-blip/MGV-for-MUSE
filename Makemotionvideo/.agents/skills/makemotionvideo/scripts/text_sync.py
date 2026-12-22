"""Read actual 30fps DOM text entrances in a local, seekable project. No audio playback required."""
from pathlib import Path
import http.server,threading,os,sys,json,hashlib
from playwright.sync_api import sync_playwright
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def fingerprint():
    h=hashlib.sha256()
    for p in sorted(Path('.').rglob('*')):
        if not p.is_file() or p.parts[0] in ('node_modules','review','frames','exports','audio','.git'):continue
        if p.suffix.lower() in ('.css','.mjs','.js','.html','.htm','.json','.ttf','.woff','.woff2','.svg'):
            h.update(p.as_posix().encode());h.update(p.read_bytes())
    return h.hexdigest()
def digest(p):
    h=hashlib.sha256()
    with open(p,'rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.mjs':'text/javascript'}
    def log_message(self,*args):pass
SCAN=r"""async ([first,stop])=>{
 const events=[], warnings=[];
 let last=window.__mmvLast||new Map();
 const norm=t=>String(t||'').normalize('NFC').replace(/\s+/g,' ').trim();
 function collect(){
  const found=new Map();
  const walk=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  for(let n=walk.nextNode();n;n=walk.nextNode()){
    const e=n.parentElement;
    if(!e||!norm(n.data)||e.closest('script,style,noscript,template,[data-sfx="ignore"]'))continue;
    let op=1,visible=true;
    for(let p=e;p;p=p.parentElement){
      const s=getComputedStyle(p);
      if(s.display==='none'||s.visibility!=='visible'||s.contentVisibility==='hidden'){visible=false;break}
      op*=+s.opacity;
      if(op<.12){visible=false;break}
    }
    if(!visible)continue;
    const rng=document.createRange();rng.selectNodeContents(n);
    const box=rng.getBoundingClientRect();
    if(!box.width||!box.height||box.right<=0||box.bottom<=0||box.left>=innerWidth||box.top>=innerHeight)continue;
    const owner=e.closest('[data-sfx-id],[data-sfx]')||e;
    let key=owner.dataset.sfxId;
    if(!key){
      const segs=[];
      for(let p=owner;p&&p!==document.body;p=p.parentElement){
        if(p.id){segs.unshift('#'+p.id);break}
        segs.unshift(p.tagName+':'+Array.prototype.indexOf.call(p.parentNode.children,p));
      }
      key=segs.join('/');
    }
    const item=found.get(key)||{id:key,text:'',mode:owner.dataset.sfx||'auto'};
    item.text=norm(item.text+' '+n.data);found.set(key,item);
  }
  return found;
 }
 for(let f=first;f<stop;f++){
    window.__camera5=null;
    await window.__seekToFrame(f,f);
    if(window.__camera5)events.push({cam:window.__camera5});
    const current=collect();
    for(const [id,it] of current){
       const old=last.get(id);
       if(old&&old.text===it.text)continue;
       let text=it.text;
       if(old&&text.startsWith(old.text))text=norm(text.slice(old.text.length));
       if(old&&old.text.startsWith(it.text))continue;
       if(!/[\p{L}\p{N}\p{S}]/u.test(text))continue;
       events.push({frame:f,id,text,mode:it.mode});
    }
    last=current;
 }
 window.__mmvLast=last;return events
}"""
def group(raw,n):
    by={}
    for item in raw:
        f=item['frame']
        if not isinstance(f,int) or not 0<=f<n or not item.get('text','').strip():raise ValueError(item)
        mode=item.get('mode','auto')
        if mode not in ('pop','ting','auto'):raise ValueError('Unknown data-sfx mode: '+mode)
        by.setdefault(f,[]).append(item)
    events=[]
    for f,items in sorted(by.items()):
        phrase=len(items)>1 or any(x.get('mode')=='ting' or (x.get('mode','auto')=='auto' and len(x['text'].split())>1) for x in items)
        events.append(dict(frame=f,kind='phrase' if phrase else 'word',text=' | '.join(x['text'] for x in items),ids=[x['id'] for x in items]))
    return events
def scan():
    n=int(read('timeline.json')['frames'])
    raw=[];errors=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as pw:
            opts=dict(headless=True,args=['--enable-webgl','--enable-unsafe-swiftshader','--force-color-profile=srgb'])
            if os.getenv('NEON_CHROME'):opts['executable_path']=os.getenv('NEON_CHROME')
            elif Path('C:/Program Files/Google/Chrome/Application/chrome.exe').is_file():opts['channel']='chrome'
            b=pw.chromium.launch(**opts)
            page=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('response',lambda r:errors.append(str(r.status)+' '+r.url) if r.status>=400 and 'favicon' not in r.url else None)
            page.goto('http://127.0.0.1:'+str(server.server_port)+'/index.html')
            page.wait_for_function('window.__v2Ready && !!window.__seekToFrame',timeout=90000)
            page.evaluate('async()=>{await document.fonts.ready}')
            for first in range(0,n,60):
                raw+=page.evaluate(SCAN,[first,min(first+60,n)])
                if errors:raise RuntimeError(errors[:4])
            b.close()
    finally:server.shutdown();server.server_close()
    manual=read('canvas-text.json') if Path('canvas-text.json').exists() else []
    cameras=[i['cam'] for i in raw if 'cam' in i]
    if Path("camera.json").exists():
        from camera_check import trace
        trace(read("camera.json"),cameras,n)
    events=group([i for i in raw if 'cam' not in i]+manual,n)
    if not events and not read('sound.json').get('no_text',False):raise ValueError('No visible text found. For canvas/mesh supply canvas-text.json. If intentionally text-free use no_text:true.')
    Path('review').mkdir(exist_ok=True)
    report={'version':5,'camera_frames':len(cameras),'frames':n,'source':fingerprint(),'events':events,
            'dense_frames':[b['frame'] for a,b in zip(events,events[1:]) if b['frame']-a['frame']<3]}
    Path('review/text-cues.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print(len(events),'visible text events (spotting candidates)')
    return report
def current():
    p=Path('review/text-cues.json')
    if p.exists():
        q=read(p)
        if q.get('version')==5 and q.get('source')==fingerprint():return q
    return scan()
def verify():
    report=read('review/mix-v5.json')
    if report['source']!=fingerprint():raise ValueError('Project changed after text sync. Re-run mix.py.')
    for f,h in report['files'].items():
        if digest(f)!=h:raise ValueError('Changed after mix: '+f)
    if report['music'] is not False or report['visible']!=len(read('review/text-cues.json')['events']) or report['count']!=len(report['hits']):raise ValueError('Invalid sync report')
    if Path('camera.json').exists():
        scanlog=read('review/text-cues.json')
        if scanlog.get('camera_frames')!=scanlog['frames']:raise ValueError('Run text_sync.py and mix.py for camera review')
    from spot import design
    expected,notes=design(read('review/text-cues.json'),read('sound.json'))
    if expected!=[{k:v for k,v in h.items() if k!='actual_peak_db'} for h in report['hits']] or notes!=read('review/sfx-plan.json')['decisions']:raise ValueError('Stale sound plan')
    return report
if __name__=='__main__':scan()
