"""Adaptive, seek-safe SFX plan. No remote media or music."""
from pathlib import Path
import json,math
from spot import BANK,design

def read(p,alt):
    f=Path(p)
    return json.loads(f.read_text(encoding='utf-8-sig')) if f.exists() else alt

def score(plan,cfg):
    # Preserve author locked spoken accents. Automatic cues never displace them.
    hits,notes=design(plan,dict(cfg,auto_text=False))
    for h in hits:h.update(origin96='word',covers96=[])
    art=read('paper7.json',{})
    cuts=read('timeline.json',{}).get('cuts',[])
    speech=read('cues.json',{}).get('lines',[])
    n=plan['frames']
    requests=[]; pans={}
    # Sample the same Three.js camera used in the render, including aim, zoom and spline easing.
    traces=[]
    if art.get('world95'):
        import subprocess
        js="""import {makeWorld95} from './world95.mjs';import fs from 'node:fs';
        const plan=JSON.parse(fs.readFileSync(0,'utf8')),out=[];
        const rig=makeWorld95(plan.world95,plan.frames);
        for(let i=0;i<plan.frames;i++){const c=rig.seek(i);const v=c.getWorldDirection(c.position.clone());const p=c.position;out.push([p.x-v.x*p.z/v.z,p.y-v.y*p.z/v.z,Math.log(c.zoom/Math.max(1,p.z))]);}
        console.log(JSON.stringify(out))"""
        traces=json.loads(subprocess.check_output(['node','--input-type=module','-e',js],input=json.dumps(dict(world95=art['world95'],frames=n)).encode()))

    def add(f,kind,label):
        if 0<=f<n:requests.append((f,kind,label))
    for f in cuts:
        if f:add(f,'cut','Edit')
    for g in art.get('portals98',[]):
        add((g['start']+g['end'])//2,'zoom','Portal '+g['mode'])
    for r in art.get('rooms96',[])[1:]:add(r['at']+r.get('blend',12)//2,'room','Light change')
    for s in art.get('world95',[]):
        if s['in']:add(s['in'],'cut','New camera path')
        for a,b in zip(s['keys'],s['keys'][1:]):
            delta=b['f']-a['f']
            if delta<=0:raise ValueError('Bad camera timing')
            travel=math.dist(a['eye'][:2],b['eye'][:2])
            ratio=b.get('zoom95',1)/a.get('zoom95',1)*math.dist(a['eye'],a['aim'])/max(1,math.dist(b['eye'],b['aim']))
            span=range(a['f']+1,min(n,b['f']+1,s['out']))
            if not span:continue
            speed=lambda i:math.dist(traces[i][:2],traces[i-1][:2])
            focus=lambda i:abs(traces[i][2]-traces[i-1][2])
            peak=max(span,key=speed);zmax=max(span,key=focus)
            if travel>=260 or speed(peak)>=14:
                add(peak,'move','Camera sweep')
                pans[peak]=round(max(-.44,min(.44,(traces[peak-1][0]-traces[peak][0])/110)),3)
            if abs(math.log(ratio))>.026 or abs(b.get('move98',{}).get('push',0))>.04:
                add(zmax,'zoom','Push' if ratio>1 else 'Pull')
    for c in art.get('layers',[]):
        if c.get('silent') or c.get('shadowOnly81'):continue
        for h in c.get('hits9',[]):
            add(h['f'],'title' if c['kind']=='type' else 'object',c['id'])
        if c['kind']=='type' and not c.get('space95') and c.get('size',0)>=48:
            add(c['at'],'title',c['id'])
        if c['kind'] in ('type','image'):
            keys=c.get('keys',[])
            for a,b in zip(keys,keys[1:]):
                if abs(b.get('scale',a.get('scale',1))-a.get('scale',1))>=.14:
                    add((a['f']+b['f'])//2,'zoom',c['id'])
                elif abs(b.get('x',a.get('x',0))-a.get('x',0))+abs(b.get('y',a.get('y',0))-a.get('y',0))>=110:
                    add((a['f']+b['f'])//2,'title' if c['kind']=='type' else 'object',c['id'])
    muted={c['id'] for c in art.get('layers',[]) if c.get('silent') or c.get('shadowOnly81')}
    for e in plan['events']:
        if e.get('subtitle_only'):continue
        ids=e.get('ids') or []
        if ids and all(i in muted for i in ids):continue
        add(e['frame'],'title',e['text'])
    for l in speech:
        for w in l['subtitle_words']:add(w['at'],'tick',w['text'])
    for x in cfg.get('accents96',[]):
        if x['kind'] not in ('cut','move','zoom','title','object','room','tick') or not 0<=x['frame']<n:raise ValueError('Invalid accents96')
        add(x['frame'],x['kind'],x['why'])
    # Order, ID pool, reference peak dBFS, duration in ms, shared onset radius in frames.
    styles={
      'cut':([47,68,193,238],-6.8,225,4),
      'move':([25,28,117,123,102,157],-7.5,315,4),
      'zoom':([123,28,102,117,25,157],-10.5,255,5),
      'room':([157,123,117,28],-12,225,9),
      'title':([101,169,215,186,173,151],-12.4,108,4),
      'object':([68,47,101,169],-11,128,4),
      'tick':([111,215,186,151,173,101,169,31,69,97],-16.5,78,3)}
    order=list(styles);base=float(cfg.get('gain_db',5.3))-5.3
    for f,kind,label in sorted(requests,key=lambda q:(order.index(q[1]),q[0])):
        ids,level,ms,radius=styles[kind]
        close=min(hits,key=lambda h:abs(f-h['frame']))
        info=dict(frame=f,event=kind,reason=label)
        if kind in ('move','zoom') and close['origin96']=='word' and close['role']!='move':
            radius=2
        if abs(f-close['frame'])<=radius:
            close['covers96'].append(info)
            continue
        # Use a different attack for nearby events. Short dry ticks can repeat after a phrase.
        choices=['Q%03d'%i for i in ids]
        def rank(x):
            near=min((abs(f-h['frame']) for h in hits if x==h['id']),default=100000)
            return (-near,choices.index(x))
        override=cfg.get('overrides96',{}).get(str(f),{})
        idx=override.get('id') or min(choices,key=rank)
        if idx not in BANK:raise ValueError('Unknown SFX '+str(idx))
        item=BANK[idx]
        level+=max(-6,min(3,float(override.get('delta_db',0))))
        if not item['auto'] or item['role']=='music':raise ValueError('Check approved bank '+idx)
        if kind=='tick' and any(abs(h['frame']-f)<9 for h in hits):level-=2
        if kind=='zoom' and any(abs(h['frame']-f)<14 for h in hits):level-=2
        hits.append(dict(id=idx,frame=f,sample=f*1600,role=kind,family=item['role'],source=item['original'],
            bus='text' if kind in ('title','tick') else 'action',origin96=kind,covers96=[info],
            peak_db=round(max(-26,min(-4,level+base)),1),length_ms=ms,trim_ms=max(0,float(override.get('trim_ms',item['onset_ms']))),
            text=label,why=kind+' / '+label))
    for h in hits:
        if h['frame'] in pans:h['pan97']=pans[h['frame']]
    hits.sort(key=lambda h:h['frame'])
    for e,record in zip(plan['events'],notes):
        h=min(hits,key=lambda h:abs(e['frame']-h['frame']))
        if abs(e['frame']-h['frame'])<=4:record.update(id=h['id'],reason=h['why'])
    return hits,notes
