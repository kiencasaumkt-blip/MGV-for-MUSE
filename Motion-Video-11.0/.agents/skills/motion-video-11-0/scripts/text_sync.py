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
 function collect(f){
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
    if(!visible||Number(e.closest('.art')?.dataset.window81??1)<.10)continue;
    const rng=document.createRange();rng.selectNodeContents(n);
    const box=rng.getBoundingClientRect();
    if(!box.width||!box.height||box.right<=0||box.bottom<=0||box.left>=innerWidth||box.top>=innerHeight)continue;
    if(e.closest('.mv7 .type') && e.closest('.mv7 .type').dataset.sfx==='ignore')continue;
    if(e.closest('.mgv-caption,[data-mgv-caption],.mgv-subtitles6,[data-subtitle],.subtitle,.subtitles,#subtitle,#subtitles') && box.bottom>1491)
      throw Error('Subtitle at frame '+f+' extends to y='+Math.ceil(box.bottom)+'; move only the caption up to y<=1490');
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
    const item=found.get(key)||{id:key,text:'',mode:owner.dataset.sfx||'auto',subtitle:!!e.closest('.mgv-caption,[data-mgv-caption],.mgv-subtitles6,[data-subtitle],.subtitle,.subtitles,#subtitle,#subtitles')};
    item.text=norm(item.text+' '+n.data);found.set(key,item);
  }
  return found;
 }
 for(let f=first;f<stop;f++){
    window.__camera5=null;
    await window.__seekToFrame(f,f);
    if(window.__camera5){
      const plates={};
      for(const el of document.querySelectorAll('.mv7 .plane>.art:not(.echo)')){
        if(el.classList.contains('type')||el.classList.contains('rule')||el.classList.contains('ghost'))continue;
        if(Number(el.dataset.window81??1)<.08||el.parentElement.style.display==='none'||+el.style.opacity<.25||el.classList.contains('folio'))continue;
        const box=el.getBoundingClientRect();
        if(box.right<0||box.left>1080||box.bottom<0||box.top>1920)continue;
        const rect=el.getBoundingClientRect(),id=el.parentElement.dataset.layer;
        if(Math.min(1080,rect.right)-Math.max(0,rect.left)<12||Math.min(1920,rect.bottom)-Math.max(0,rect.top)<12)continue;
        const tracked=el.dataset.track71?JSON.parse(el.dataset.track71):null;
        if(tracked&&(!Array.isArray(tracked)||tracked.length!==2||!tracked.every(Number.isFinite)))throw Error('Invalid projected anchor: '+id);
        plates[id]=tracked?[tracked[0],tracked[1],rect.width*.5,rect.height*.5]:[(rect.left+rect.right)/2,(rect.top+rect.bottom)/2,rect.width*.5,rect.height*.5];
      }
      events.push({cam:window.__camera5,plates});
    }
    for(const h of window.__verify9?.[f]||[]){
      const n=[...document.querySelectorAll('.mv7 .plane>.art:not(.echo)')].find(n=>n.parentElement.dataset.layer===h.layer);
      if(!n||n.dataset.hit9!==String(f)||+getComputedStyle(n).opacity<.35||+(n.dataset.window81??1)<.45)throw Error('Missing word accent '+h.layer+' f'+f);
      const box=n.getBoundingClientRect(), w=Math.max(0,Math.min(1080,box.right)-Math.max(0,box.left)), ht=Math.max(0,Math.min(1920,box.bottom)-Math.max(0,box.top));
      if(w*ht<Math.max(450,.18*box.width*box.height))throw Error('Word hit off screen '+h.layer+' f'+f);
      if(n.classList.contains('type')){
        const flags=window.__legible97??=[];
        if(box.left<36||box.right>1044||box.top<145||box.bottom>1320)flags.push({frame:f,id:h.layer,why:'Inspect edge or caption overlap'});
        for(const label of document.querySelectorAll('.mv7 .type:not(.echo)')){
          if(label===n||label.parentElement.style.display==='none'||+getComputedStyle(label).opacity<.5||label.classList.contains('ghost'))continue;
          const q=label.getBoundingClientRect();
          if(Math.min(q.right,box.right)-Math.max(q.left,box.left)>12&&Math.min(q.bottom,box.bottom)-Math.max(q.top,box.top)>10)
            flags.push({frame:f,id:h.layer,other:label.parentElement.dataset.layer,why:'Inspect text collision'});
        }
      }
      window.__observed9.push(h);
    }
    if(window.__routes81){
      for(const el of document.querySelectorAll('.mv7 .plane>.art:not(.echo)')){
        const layer=el.parentElement;
        if(layer.style.display==='none')continue;
        const item=window.__routes81[layer.dataset.layer];
        const phase=layer.dataset.phase;
        if(!item||!['in','out','read'].includes(phase))throw Error('Missing 9.0 trajectory '+layer.dataset.layer);
        if(Math.abs(+getComputedStyle(el).opacity*getComputedStyle(layer).opacity-item.opacity*Number(el.dataset.reveal97??1))>.002)throw Error('Fade detected '+item.id+' at '+f);
        if(phase!=='read'&&layer.style.transform==='none')throw Error('No travel on '+item.id);
        if(item.kind==='image'&&Number(el.dataset.window81??1)>.1){
          const r=el.getBoundingClientRect();
          if(r.right>0&&r.left<1080&&r.top<1920&&r.bottom>0&&Math.min(r.width,r.height)>12){
            const current=[r.left+r.width/2,r.top+r.height/2,r.width/2,r.height/2];
            if(item.prevFrame===f-1&&Math.hypot(...current.map((x,j)=>x-item.prev[j]))<.005)
              throw Error('Frozen image '+item.id+' at frame '+f);
            item.prevFrame=f;item.prev=current;item.visibleFrames=(item.visibleFrames||0)+1;
          }
        }
        if(item.spatial95){
          const matrix=layer.style.transform;
          if(!matrix.includes('matrix3d')||item.lastMatrix95===matrix)throw Error('Static camera '+item.id+' at '+f);
          item.lastMatrix95=matrix;
        }
        item.samples[phase]++;
      }
    }
    const current=collect(f);
    if(window.__art71){
      const b=window.__art71.find(x=>f>=x.start&&f<x.end);
      if(b){
       let visible=false;
       document.querySelectorAll('.mv7 .subject img,.mv7 [data-host] canvas').forEach(n=>{
        let seen=[];
        if(n.tagName==='IMG'){
         if(!n.complete||!n.naturalWidth)return;
         seen=Object.keys(b.seen).filter(path=>new URL(path,document.baseURI).href===(n.__relight8?.url===n.currentSrc?n.__relight8.source:n.currentSrc));
        }else seen=b.hosts[n.closest('[data-host]').dataset.host]||[];
        if(!seen.length)return;
        let op=1;
        for(let el=n;el;el=el.parentElement){
          const st=getComputedStyle(el);if(st.visibility!=='visible'||st.display==='none')return false;
          op*=+st.opacity;
        }
        const r=n.getBoundingClientRect(),size=Math.max(0,Math.min(1080,r.right)-Math.max(0,r.left))*Math.max(0,Math.min(1920,r.bottom)-Math.max(0,r.top));
        if(Number(n.closest('.art')?.dataset.window81??1)>.32&&op>.24&&size>1080*1920*.003){
          for(const src of seen)b.seen[src]=true;
          if(size>1080*1920*.03&&seen.some(src=>b.good.includes(src)))visible=true;
        }
       });
       if(visible)b.hits++;
      }
    }
    if(window.__mmvSpeech){
      const model=window.__mmvSpeech;
      const roots=document.querySelectorAll('.mgv-subtitles6');
      if(roots.length!==1)throw Error('Use exactly one subtitles6 layer at '+f);
      const r=roots[0],el=r.querySelector('.spoken'),cs=getComputedStyle(r);
      const txt=el&&cs.visibility==='visible'&&cs.display!=='none'?norm(el.textContent):'';
      const expected=model.prefix[f]||'';
      if(txt!==expected)throw Error('Incorrect typing at frame '+f+' expected '+expected+' got '+txt);
      if(txt){
        const box=el.getBoundingClientRect(),outer=r.getBoundingClientRect();
        const sc=getComputedStyle(el),mx=new DOMMatrix(sc.transform);
        const clear=n=>{const c=getComputedStyle(n);return c.backgroundImage==='none'&&c.backgroundColor==='rgba(0, 0, 0, 0)'&&c.boxShadow==='none'&&['::before','::after'].every(ps=>getComputedStyle(n,ps).content==='none')};
        if(!clear(r)||!clear(el)||sc.color!=='rgb(255, 255, 255)'||sc.textShadow==='none'||Math.abs(mx.c+.176327)>.002||Math.abs((box.left+box.right)/2-540)>1||box.left<116||box.right>964)
          throw Error('Caption paint, plate, tilt or center changed at '+f);
        if(txt.split(' ').length>5||el.offsetHeight>Math.ceil(parseFloat(getComputedStyle(el).lineHeight))+2||el.scrollWidth>el.clientWidth+2||box.left<0||box.right>1080||Math.abs(outer.bottom-1432)>2)
          throw Error('Subtitle width/line/position error at '+f);
        if(!Array.from(current.values()).some(x=>x.subtitle&&x.text===txt))
          throw Error('Missing visible subtitle at '+f);
      }
      if(!txt&&model.required[f])throw Error('Early subtitle disappearance at '+f);
    }
    for(const [id,it] of current){
       const old=last.get(id);
       if(old&&old.text===it.text)continue;
       let text=it.text;
       if(old&&text.startsWith(old.text))text=norm(text.slice(old.text.length));
       if(old&&old.text.startsWith(it.text))continue;
       if(!/[\p{L}\p{N}\p{S}]/u.test(text))continue;
       events.push({frame:f,id,text,mode:it.mode,subtitle:it.subtitle});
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
        items=[x for x in items if not x.get('subtitle')] or items
        phrase=len(items)>1 or any(x.get('mode')=='ting' or (x.get('mode','auto')=='auto' and len(x['text'].split())>1) for x in items)
        events.append(dict(frame=f,subtitle_only=all(x.get('subtitle',False) for x in items),kind='phrase' if phrase else 'word',text=' | '.join(x['text'] for x in items),ids=[x['id'] for x in items]))
    return events
def scan():
    n=int(read('timeline.json')['frames'])
    if Path('paper7.json').exists():
        from plan71 import gate
        gate(True)
    raw=[];errors=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as pw:
            opts=dict(headless=True,args=['--enable-webgl','--enable-gpu','--enable-gpu-rasterization','--enable-zero-copy',*(['--use-angle=d3d11'] if __import__('sys').platform=='win32' else []),'--force-color-profile=srgb'])
            if os.getenv('NEON_CHROME'):opts['executable_path']=os.getenv('NEON_CHROME')
            elif Path('C:/Program Files/Google/Chrome/Application/chrome.exe').is_file():opts['channel']='chrome'
            b=pw.chromium.launch(**opts)
            page=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('response',lambda r:errors.append(str(r.status)+' '+r.url) if r.status>=400 and 'favicon' not in r.url else None)
            page.add_init_script('window.__mvTemporal71=true')
            page.goto('http://127.0.0.1:'+str(server.server_port)+'/index.html')
            page.wait_for_function('window.__v2Ready && !!window.__seekToFrame',timeout=90000)
            page.evaluate('async()=>{await document.fonts.ready}')
            report8=page.evaluate('''()=>({
             photos:[...document.querySelectorAll('.mv7 .subject img')].map(n=>({id:n.closest('[data-layer]').dataset.layer,pass:n.dataset.pass8,lens81:JSON.parse(n.dataset.lens81||'null'),w:n.naturalWidth,h:n.naturalHeight})),
             type:[...document.querySelectorAll('.type[data-hero8]:not(.echo)')].map(n=>({id:n.closest('[data-layer]').dataset.layer,font:getComputedStyle(n).fontFamily,px:parseFloat(getComputedStyle(n).fontSize),value:n.textContent})),
             poppins:Array.from(document.fonts).some(f=>f.family==='MV8Poppins'&&f.status==='loaded')
            })''')
            if report8['type'] and not report8['poppins']:raise ValueError('Poppins missing')
            if any(not x['pass'] for x in report8['photos']):raise ValueError('Check photo pass in motion7.mjs')
            report8['fallback']=[x['id'] for x in report8['photos'] if x['pass']=='css-fallback']
            if report8['fallback']:print('WebGL2 unavailable. CSS fallback:',report8['fallback'])
            Path('review').mkdir(exist_ok=True)
            Path('review/lighting8.json').write_text(json.dumps(report8,indent=2,ensure_ascii=False),encoding='utf8')
            speech=None;subreport={};coverage=[]
            if Path('paper7.json').exists():
                page.evaluate("""()=>{
                 const routes=document.querySelector('.mv7')?.__travel81;
                 if(!routes?.length)throw Error('Use the 9.0 motion7.mjs module');
                 window.__routes81=Object.fromEntries(routes.map(r=>[r.id,{...r,last:Number.isFinite(r.last)?r.last:null,samples:{in:0,read:0,out:0}}]));
                }""")
                expected9=read('review/sync9.json')['hits']
                page.evaluate('hits=>{window.__observed9=[];window.__verify9={};for(const h of hits)(window.__verify9[h.frame]??=[]).push(h)}',expected9)
                beats=read('plan71.json')['beats']
                layers=read('paper7.json')['layers']
                ids={j['id']:j['file'] for j in read('review/ready71.json')['images']}
                heroes={j['id'] for j in read('plan71.json')['images'] if j['role'] in ('hero','detail','bridge')}
                pack=[]
                for item in beats:
                    good=[ids[x] for x in item['assets'] if x in heroes]
                    seen={ids[x]:False for x in item['assets']}
                    hosts={l['id']:[src for src in l.get('textures',[]) if src in seen] for l in layers if l.get('kind')=='host'}
                    pack.append(dict(id=item['id'],start=item['start'],end=item['end'],good=good,hosts=hosts,seen=seen,hits=0))
                page.evaluate('p=>{window.__art71=p}',pack)
            if Path('cues.json').exists() and read('cues.json').get('lines'):
                import re,unicodedata
                def norm(x):return re.sub(r'\s+','',unicodedata.normalize('NFC',x))
                speech={'starts':{},'required':{},'last':''}
                cs=read('cues.json')['lines']
                if Path('voice.json').exists():
                    vs=read('voice.json')['lines']
                    if [(c['id'],norm(c['speech'])) for c in cs]!=[(v['id'],norm(re.sub(r'\[[^]]*\]','',v['tts']))) for v in vs]:raise ValueError('Stale spoken script. Re-run voice.py')
                for c in cs:
                    row=c.get('subtitle_words',[])
                    if not row or norm(''.join(''.join(w['source']) for w in row))!=norm(c['speech']):raise ValueError('Missing full timed transcript '+c['id'])
                    for i,w in enumerate(row):
                        at=w['at']
                        if at in speech['starts'] or not 0<=at<n:raise ValueError('Invalid subtitle frame '+str(at))
                        speech['starts'][at]=w['text']
                        stop=row[i+1]['at'] if i+1<len(row) else round(c['end']*30)
                        for f in range(at,min(stop,max(at+1,round(w['end']*30)))):speech['required'][f]=True
                from capcut6 import audit
                pages,font=page.evaluate("()=>[window.__mmvPages,document.querySelector('.mgv-subtitles6')?.dataset.subtitleFont]")
                subreport,speech['prefix']=audit(pages,font,cs,n)
                page.evaluate('x=>{window.__mmvSpeech=JSON.parse(x)}',json.dumps(speech))
            for first in range(0,n,60):
                raw+=page.evaluate(SCAN,[first,min(first+60,n)])
                if errors:raise RuntimeError(errors[:4])
            if Path('paper7.json').exists():
                moves=page.evaluate('()=>Object.values(window.__routes81)')
                Path('review/travel81.json').write_text(json.dumps(moves,indent=2),encoding='utf8')
                for r in moves:
                    if r.get('spatial95'):
                        if not r['samples']['read'] or (r['kind']=='image' and not r.get('visibleFrames')):raise ValueError('Unseen spatial layer '+r['id'])
                        continue
                    if not r['samples']['read'] or not r['samples']['in'] or (r['last'] is not None and not r['samples']['out']):raise ValueError('Missing motion phase '+r['id']+' in review/travel81.json')
                flags97=page.evaluate('()=>window.__legible97||[]')
                Path('review/read97.json').write_text(json.dumps(flags97,ensure_ascii=False,indent=2),encoding='utf8')
                if flags97:print('REVIEW title bounds',len(flags97),'see review/read97.json')
                observed9=page.evaluate('()=>window.__observed9')
                if observed9!=sorted(expected9,key=lambda h:h['frame']):raise ValueError('Unseen word accents')
                Path('review/observed9.json').write_text(json.dumps(observed9,ensure_ascii=False,indent=2),encoding='utf8')
                coverage=page.evaluate('()=>window.__art71')
                from plan71 import dump
                dump('review/on-screen71.json',coverage)
                for c in coverage:
                    if c['hits']<.6*(c['end']-c['start']):raise ValueError('Missing intended picture over most of beat '+c['id'])
                    missing=[k for k,v in c['seen'].items() if not v]
                    if missing:raise ValueError('Planned artwork never visible in '+c['id']+': '+str(missing))
            b.close()
    finally:server.shutdown();server.server_close()
    manual=read('canvas-text.json') if Path('canvas-text.json').exists() else []
    cameras=[i['cam'] for i in raw if 'cam' in i]
    if Path("camera.json").exists():
        from camera_check import trace
        trace(read("camera.json"),cameras,n)
        from smooth71 import analyze
        analyze([i['plates'] for i in raw if 'plates' in i],read("camera.json"))
    events=group([i for i in raw if 'cam' not in i]+manual,n)
    if not events and not read('sound.json').get('no_text',False):raise ValueError('No visible text found. For canvas/mesh supply canvas-text.json. If intentionally text-free use no_text:true.')
    Path('review').mkdir(exist_ok=True)
    report={'version':91,'layout71':'mv92-center-white-10','screen71':coverage,'subtitles':subreport,'spoken_words_checked':len(speech['starts']) if speech else 0,'camera_frames':len(cameras),'frames':n,'source':fingerprint(),'events':events,
            'dense_frames':[b['frame'] for a,b in zip(events,events[1:]) if b['frame']-a['frame']<3]}
    Path('review/text-cues.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print(len(events),'visible text events (spotting candidates)')
    return report
def current():
    p=Path('review/text-cues.json')
    if p.exists():
        q=read(p)
        if q.get('version')==91 and q.get('layout71')=='mv92-center-white-10' and 'subtitles' in q and q.get('source')==fingerprint():return q
    return scan()
def verify():
    if Path('paper7.json').is_file():
        expected=read('review/sync9.json')
        if read('review/observed9.json')!=sorted(expected['hits'],key=lambda x:x['frame']):raise ValueError('Rescan changed hit list')
        if expected['sound']!=[{k:h[k] for k in ('frame','sample','id')} for h in read('review/sfx-plan.json')['hits'] if h.get('origin96')=='word']:raise ValueError('SFX moved off spoken word')
    if Path('paper7.json').exists() and not Path('review/travel81.json').is_file():raise ValueError('Run 9.0 text_sync.py')
    if read('review/text-cues.json').get('layout71')!='mv92-center-white-10' or not Path('review/motion71.json').is_file():raise ValueError('Run current text_sync.py before exporting')
    if Path('cues.json').exists() and read('cues.json').get('lines') and not read('review/text-cues.json').get('spoken_words_checked'):raise ValueError('Run text_sync.py to verify all spoken words')
    if Path('paper7.json').exists() and not read('review/text-cues.json').get('screen71'):raise ValueError('Run 9.0 text_sync.py before final export')
    report=read('review/mix-v5.json')
    if report.get('profile96')!='layered' or report.get('quiet96')!=[] or not report.get('hits'):raise ValueError('Run the 9.6 SFX mix')
    if report['source']!=fingerprint():raise ValueError('Project changed after text sync. Re-run mix.py.')
    for f,h in report['files'].items():
        if digest(f)!=h:raise ValueError('Changed after mix: '+f)
    if report['music'] is not False or report['visible']!=len(read('review/text-cues.json')['events']) or report['count']!=len(report['hits']):raise ValueError('Invalid sync report')
    if Path('camera.json').exists():
        scanlog=read('review/text-cues.json')
        if scanlog.get('camera_frames')!=scanlog['frames']:raise ValueError('Run text_sync.py and mix.py for camera review')
    from score96 import score as design
    expected,notes=design(read('review/text-cues.json'),read('sound.json'))
    if expected!=[{k:v for k,v in h.items() if k!='actual_peak_db'} for h in report['hits']] or notes!=read('review/sfx-plan.json')['decisions']:raise ValueError('Stale sound plan')
    return report
if __name__=='__main__':scan()
