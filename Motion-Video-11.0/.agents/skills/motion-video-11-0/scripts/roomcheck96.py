"""Run from film project after authoring paper7.json, before final render."""
import json,sys
from pathlib import Path
def read(k):return json.loads(Path(k).read_text(encoding="utf-8-sig"))
a=read("paper7.json")
n=read("timeline.json")["frames"]
rooms=a.get("rooms96",[])
layers=a.get("layers",[])
errors=[]
def check(x,m):
 if not x:errors.append(m)
check(rooms and rooms[0]["at"]==0,"First light cue must start at 0")
check(a.get("world95") and a["world95"][-1]["out"]==n,"Cover the full duration with world95")
# The primary movement comes from the continuous spatial path.
cursor=0
legs=[]
for s in a.get('world95',[]):
    check(s['in']==cursor and s['in']<s['out']<=n,'Gap or overlap on world95')
    cursor=s['out']
    keys=s['keys']
    check(len(keys)>1 and keys[0]['f']==s['in'] and keys[-1]['f']==s['out'],'Camera key span')
    for left,right in zip(keys,keys[1:]):
        check(left['f']<right['f'] and left['eye']!=right['eye'],'Frozen or reversed camera key')
        dx,dy,dz=[b-a for a,b in zip(left['eye'],right['eye'])]
        if abs(dx)>500 or abs(dy)>500:
            legs.append(('X' if abs(dx)>abs(dy) else 'Y',1 if (dx if abs(dx)>abs(dy) else dy)>0 else -1))
if len(legs)>=2 and len(set(legs))==1:print('REVIEW: repeated large sweep on the same axis. Check zoom and shot motivation.')
seen=set()
for i,r in enumerate(rooms):
 start=r["at"];end=rooms[i+1]["at"] if i+1<len(rooms) else n
 check(start<end<=n and (i==0 or 0<r.get("blend",12)<end-start),"Check room interval "+str(i))
 check(r['mode'] in ('pool','slit','rim','night','stage') and all(0<=r[k]<=100 for k in ('x','y')),"Invalid light "+str(i))
 key=(r['mode'],r['x'],r['y'])
 check(key not in seen,"Repeated lighting "+str(i));seen.add(key)
 active=[c for c in layers if c["at"]<end and c["out"]>start and c.get("space95")]
 check(any(c["kind"] in ("host","image") for c in active) or any(c["kind"]=="host" and c["at"]<end and c["out"]>start for c in layers),"Missing subject "+str(i))
 check(len({c["space95"][2] for c in active})>=3,"Show 3 depths in room "+str(i))
 print("Room",i,start,end,key,len(active),"spatial layers")
for c in layers:
 if c["kind"]=="image" and not c.get("proof8") and c.get('material8')!='proof':
  check(c.get("relight8") is not False and c.get("shadow") is not False,"Restore light/shadow on "+c["id"])
import math
valid=lambda v:isinstance(v,(int,float)) and math.isfinite(v)
ids={c['id']:c for c in layers}
masked=set()
for g in a.get('portals98',[]):
 lo,hi=g.get('start'),g.get('end')
 if not (type(lo)==type(hi)==int and 0<=lo<hi<n):errors.append('Bad portal frames');continue
 check(g.get('mode') in ['in','out'] and g.get('layers'),'Portal needs mode and layers')
 for v in [g.get('center'),g.get('finish',g.get('center'))]:
  check(isinstance(v,list) and len(v)==2 and all(valid(z) and 0<=z<=lim for z,lim in zip(v,[1080,1920])),'Portal coordinates outside frame')
 for name in g.get('layers',[]):
  c=ids.get(name)
  check(c and name not in masked and c['at']<=lo and c['out']>hi and c.get('space95'),'Invalid portal coverage '+name)
  masked.add(name)
for c in layers:
 if 'contact98' in c:
  p=c['contact98']
  check(isinstance(p,list) and len(p)==3 and all(valid(z) and 0<=z<=1 for z in p) and p[2]>0,'Invalid foot '+c['id'])
 if 'shadow98' in c:
  for k,low,high in [('height',0,1),('softness',.6,1.6)]:
   v=c['shadow98'].get(k,1)
   check(valid(v) and low<=v<=high,'Bad shadow '+c['id'])
for s in a.get('world95',[]):
 for l,r in zip(s['keys'],s['keys'][1:]):
  m=r.get('move98',{})
  check(all(valid(m.get(k,0)) for k in ['arc','lift','push']) and abs(m.get('push',0))<=.45,'Bad move98')
  d0=math.dist(l['eye'],l['aim']);d1=math.dist(r['eye'],r['aim'])
  ratio=r.get('zoom95',1)*d0/max(.001,l.get('zoom95',1)*d1)
  if m.get('lockSize'):check(abs(ratio-1)<=.01,'lockSize focal mismatch')
  if math.dist(l['eye'][:2],r['eye'][:2])>320 and abs(ratio-1)<.035 and not any(m.get(k) for k in ['arc','lift','push','lockSize']):
   print('REVIEW flat slide at',r['f'],'plan parallax or a change in shot size')
if errors:sys.exit("\n".join(errors))
print("Structure OK. Review real frames for lighting, overlaps and contrast.")
