"""Check shooting intent and motion bounds, not artistic quality."""
from pathlib import Path
import json,math
def check(shots):
 plan=json.loads(Path('camera.json').read_text(encoding='utf-8-sig'))
 if not isinstance(plan,list) or len(plan)!=len(shots):raise ValueError('One camera setup per shots.json entry')
 spatial=Path('paper7.json').is_file() and bool(json.loads(Path('paper7.json').read_text(encoding='utf-8-sig')).get('world95'))
 errors=[];changes=[];moving=0;dollies=0;groups={};notes=[]
 for j,(s,v) in enumerate(zip(plan,shots)):
  def fail(msg):errors.append('shot '+str(j+1)+': '+msg)
  if (s['in'],s['out'])!=(v['in'],v['out']):fail('camera cut mismatch')
  if any(not str(s.get(k,'')).strip() for k in ['world','backdrop','reason','target','size']):fail('name the set, backdrop, target, framing and reason')
  a,b=s['hold'];l=s['out']-s['in'];k=l-a-b-1;m=s['move'];x=s['amount']
  if m not in ['lock','dolly','slide','arc']:fail('unsupported move')
  if not 22<=s['fov']<=60:fail('vertical FOV outside studio range')
  if any(len(s[u])!=3 or not all(math.isfinite(z) for z in s[u]) for u in ['eye','look']) or math.hypot(*[s['eye'][p]-s['look'][p] for p in (0,2)])<.01:fail('invalid camera or vertical axis')
  if any(type(n)!=int or n<0 for n in (a,b)) or not math.isfinite(x):fail('invalid holds or amount')
  if m=='lock':
   if x:fail('locked camera must have amount 0')
  else:
   moving+=l;dollies+=int(m=='dolly')
   limit,rate={'dolly':(.105,.24),'arc':(14,28),'slide':(.055,.12)}.get(m,(0,0))
   if not 0<abs(x)<=limit or k<18 or min(a,b)<3 or abs(x)*1.875*30/max(k,1)>rate:fail('movement too fast or no settle. Reduce amount, extend duration or lock.')
   if m=='arc' and v['kind']!='mesh':fail('arc requires actual mesh')
   if not spatial and j and plan[j-1]['move']==m:fail('repeated movement. Sustain one shot or rest before next.')
  if v.get('compare'):
   key=v['compare'];sig=[s['eye'],s['look'],s['fov'],s.get('anchor'),s['world']]
   if m!='lock' or groups.setdefault(key,sig)!=sig:fail('comparison must lock pose, lens and anchor')
  if j:
   old=plan[j-1]
   if old['world']!=s['world'] or old['backdrop']!=s['backdrop']:
    changes.append(s['in'])
    if not s.get('change_reason'):fail('explain why the set must change')
    if not spatial and len(changes)>1 and changes[-1]-changes[-2]<90:fail('backdrop churn under 3 s. Keep the set and change the subject layer.')
   if not spatial and len({p['move'] for p in plan[max(0,j-2):j+1] if p['move']=='lock'})==0 and j>=2:fail('three moves in succession')
   if old['world']==s['world'] and abs(s['fov']-old['fov'])>10 and not s.get('lens_reason'):fail('unexplained lens jump')
 total=shots[-1]['out']
 if not spatial and total>=150 and moving/total>.68:errors.append('More than 68% moving camera time. Give the action room.')
 if not spatial and total>=150 and dollies>max(1,math.ceil(total/300)):errors.append('Too many pushes/pulls')
 if not spatial and len(changes)>max(1,math.ceil(total/300)):errors.append('Too many backdrop changes in one short')
 if errors:raise ValueError(' / '.join(errors))
 report=dict(shots=len(plan),backdrop_changes=changes,moving_frames=moving,locked_frames=total-moving,dollies=dollies)
 Path('review').mkdir(exist_ok=True)
 Path('review/camera-check.json').write_text(json.dumps(report,indent=2))
 print('Shooting plan:',report)
 return report
def trace(plan,points,n):
 if len(points)!=n:raise ValueError('Use camera5.mjs inside every seek including locked shots')
 for s in plan:
  seq=points[s['in']:s['out']]
  for f,p in enumerate(seq,s['in']):
   if p['frame']!=f or p['start']!=s['in'] or p['world']!=s['world'] or p['move']!=s['move'] or abs(p['fov']-s['fov'])>.001:raise ValueError('Camera mismatch at '+str(f))
   a,b=s['hold'];t=max(0,min(1,(f-s['in']-a)/max(1,s['out']-s['in']-1-a-b)))
   x=s['amount']*t*t*(.8*(3-2*t)+.2*t*(10+t*(-15+6*t)))
   look=s['look'][:];eye=s['eye'][:];d=[u-v for u,v in zip(eye,look)]
   if s['move']=='arc':
    r=math.radians(x)
    eye[0]=look[0]+d[0]*math.cos(r)+d[2]*math.sin(r)
    eye[2]=look[2]-d[0]*math.sin(r)+d[2]*math.cos(r)
   elif s['move']=='slide':
    scale=math.dist(eye,look)*x/math.hypot(d[0],d[2])
    for i,offset in enumerate((d[2]*scale,0,-d[0]*scale)):eye[i]+=offset;look[i]+=offset
   elif s['move']=='dolly':eye=[u+v/(1+x) for u,v in zip(look,d)]
   if math.dist(eye,p['eye'])>1e-5 or math.dist(look,p['look'])>1e-5:raise ValueError('Unexpected path at '+str(f))
 Path('review').mkdir(exist_ok=True)
 Path('review/camera-trace.json').write_text(json.dumps(points,separators=(',',':')))
if __name__=='__main__':check(json.loads(Path('shots.json').read_text(encoding='utf-8-sig')))
