"""Read an art plan and report recurring title positions, depth and asset coverage."""
from pathlib import Path
import math,json,hashlib,sys
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def audit(n,shots):
 from plan71 import gate
 gate(True)
 from detail8 import inspect8
 inspect8()
 plan=read('paper7.json');layers=plan['layers'];titles=[];seen=set();warnings=[];sources=set();art=[]
 for l in layers:
  name=l['id'];start=l['at'];end=l['out']
  if name in seen or not 0<=start<end<=n:raise ValueError('Duplicate or out of bounds: '+name)
  seen.add(name)
  ks=l.get('keys',[])
  if any(b['f']<=a['f'] for a,b in zip(ks,ks[1:])):raise ValueError('Unordered keys '+name)
  if any(not math.isfinite(k.get('z',0)) or k.get('z',0)>1110 or k.get('scale',1)<=0 for k in ks):raise ValueError('Bad perspective '+name)
  if l['kind']=='image':
   p=Path(l['src']).resolve()
   if not p.is_relative_to(Path.cwd().resolve()) or not p.is_file():raise ValueError('Missing local image '+name)
   sources.add(hashlib.sha256(p.read_bytes()).hexdigest())
  if l['kind'] in ['image','host']:art.append([start,end])
  if l['kind']!='type' or l.get('silent') or 'folio' in l.get('style',''):continue
  if not ks or not l.get('text') or not l.get('size'):raise ValueError('Missing title path or size '+name)
  poses=[];state={'x':540,'y':926,'z':0,'opacity':1,'scale':1,'blur':0}
  for key in ks:
   state.update(key);poses.append(dict(state))
  mid=min(poses,key=lambda p: abs(p['f']-(start+end)/2)+100*(1-p['opacity'])+p['blur']*5)
  width=lambda p:l['size']*p['scale']*1650/(1650-p['z'])
  if width(mid)>240 and len(l['text'])>5:warnings.append('Check oversized title before release: '+name)
  if 1270<mid['y']+52<1480:warnings.append('Title intersects subtitle lane: '+name)
  titles.append(dict(id=name,x=mid['x'],y=mid['y']+52,px=round(width(mid)),depth=max(p['z'] for p in poses)-min(p['z'] for p in poses),motion=round(max(math.hypot(p['x']-mid['x'],p['y']-mid['y']) for p in poses))))
 if len(titles)>=3:
  if len({(round(t['x']/210),round(t['y']/220)) for t in titles})==1:warnings.append('All titles occupy one zone. Redesign around sightlines.')
  if max(t['px'] for t in titles)<1.25*min(t['px'] for t in titles):warnings.append('No clear type hierarchy')
  if max(t['depth'] for t in titles)<100:warnings.append('No clear depth movement in headline pass')
  if max(t['motion'] for t in titles)<48:warnings.append('Headline motion is nearly static')
 if n>=150 and len(sources)<3:warnings.append('Review variety. Are there usable separate detail images or a real 3D scene?')
 if not titles:warnings.append('No main spatial title. Check that the plan fits the brief.')
 result=dict(frames=n,unique_images=len(sources),titles=titles,review=warnings)
 Path('review').mkdir(exist_ok=True);Path('review/direction7.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf8')
 print('Motion Video 9.3:',len(titles),'titles,',len(sources),'images.',warnings)
 return result
if __name__=='__main__':audit(read('timeline.json')['frames'],read('shots.json'))
