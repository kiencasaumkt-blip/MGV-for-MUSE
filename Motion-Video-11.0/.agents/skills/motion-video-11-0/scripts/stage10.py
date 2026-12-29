"""Convert cue-level decisions into actual animation, reject unplanned holds."""
from pathlib import Path
import sys, json
def compile_marks(plan,at):
 beats=plan['beats']; seq=[b['join'] for b in beats[1:]]
 for k in (1,2,3,4):
  for i in range(len(seq)-3*k+1):
   if seq[i:i+3*k]==seq[i:i+k]*3 and not beats[i+3*k].get('motif10'):
    raise ValueError(f'Repeating join sequence {seq[i:i+k]} at beat {i+2}. Change the bridge or justify motif10.')
 for i,b in enumerate(beats):
  end=beats[i+1]['f'] if i+1<len(beats) else plan['frames']
  if not b['f']<=b['hit']<end:raise ValueError('Hit outside beat '+str(i))
  marks=[]
  for event in b.get('accents10',[]):
   m=dict(event,frame=at(event['cue']))
   if not b['f']<=m['frame']<end or m['kind'] not in ['detail','punch','recoil','reveal']:raise ValueError('Invalid accent '+str(m))
   if m['kind']=='detail' and (len(m.get('point',[]))!=2 or not all(0<=x<=1 for x in m['point'])):raise ValueError('detail point normalized in subject')
   if m['kind']=='recoil' and (not b.get('signal') or not b.get('arrival') or at(b['arrival'])!=m['frame']):raise ValueError('Anchor recoil to signal arrival')
   if m['kind']=='reveal' and not b.get('tail'):raise ValueError('Missing tail')
   if m['kind']=='reveal':b['tailAt']=m['frame']
   if 'sfx' in m and not -32<=m.get('db',-19)<=-10:raise ValueError('Review accent gain')
   marks.append(m)
  b['marks10']=sorted(marks,key=lambda m:m['frame'])
  pts=sorted([b['f'],end,b['hit']]+[m['frame'] for m in marks]+([at(b['arrival'])] if b.get('arrival') else []))
  if pts[-1]>end or any(v-u>120 for u,v in zip(pts,pts[1:])) and not b.get('holdReason10'):raise ValueError('Unmotivated long hold or late arrival: '+b['subject'])
  if not any(b.get(k) for k in ['marks10','signal','hand','track','spin','secondary','holdReason10']):
   raise ValueError('Encode the action, not just prose: '+b['subject'])
  if b.get('holdReason10') and len(b['holdReason10'].strip())<18:raise ValueError('Explain stable composition')
  if not b.get('anchor') or b['move'] not in ['push','pull','arc'] or b['join'] not in ['portal','match','sweep']:raise ValueError('Unknown camera or anchor')
 return plan
def review_template(plan,story,renderer):
 rows={str(b['f']):{'visible':'','change':'','rejectSeen':None} for b in plan['beats']}
 Path('review/look10.template.json').write_text(json.dumps(dict(story=story,renderer=renderer,frames=rows),indent=2))
def check_frames(plan,story,renderer):
 path=Path('review/look10.json')
 if not path.is_file():raise ValueError('Inspect actual JPEGs then complete review/look10.json, see director10/08')
 data=json.loads(path.read_text('utf-8-sig'))
 if data.get('story')!=story or data.get('renderer')!=renderer:raise ValueError('Review the new cut')
 seen=set()
 for b in plan['beats']:
  f=str(b['f']);row=data['frames'][f]
  if row['rejectSeen'] is not False or len(row['visible'].strip())<8 or len(row['change'].strip())<8 or row['visible'] in seen:raise ValueError('Review beat '+f)
  seen.add(row['visible'])
def compare(path):
 import subprocess as sp,numpy as np
 from PIL import Image
 p=Path(path);results=[]
 photos={int(j.stem.split('-')[-1]):j for j in Path('review').glob(p.stem+'-????*.jpg') if j.stem.split('-')[-1].isdecimal()}
 if not photos:raise ValueError('No original render frames')
 # One streaming decode per group. Keep only the current pair in RAM.
 indices=sorted(photos)
 for start in range(0,len(indices),500):
  chunk=indices[start:start+500]
  select='+'.join('eq(n\\,%d)'%f for f in chunk)
  with sp.Popen(['ffmpeg','-nostdin','-v','error','-i',str(p),'-an','-vf','select='+select,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE) as proc:
   for f in chunk:
    buf=proc.stdout.read(1920*1080*3)
    if len(buf)!=1920*1080*3:raise ValueError('Check stale preview or short MP4 at frame '+str(f))
    decoded=np.frombuffer(buf,np.uint8).reshape(1920,1080,3)
    diff=np.abs(decoded.astype('int16')-np.asarray(Image.open(photos[f]).convert('RGB')))
    results.append(dict(frame=f,mae=round(float(diff.mean()),3),p99=float(np.percentile(diff,99))))
   if proc.wait():raise ValueError('FFmpeg decode failed')
 Path('review/frame-diff10.json').write_text(json.dumps(results,indent=2))
 print('Visual inspection required, worst frames:',sorted(results,key=lambda x:-x['mae'])[:4])
if __name__=='__main__':
 if sys.argv[1]=='compare':compare(sys.argv[2])
 else:
  d=Path(__file__).resolve().parents[1]/'director10'
  if sys.argv[1] in ('00','03','06','07','08','11'):print((d/'12-11.md').read_text('utf8'))
  if sys.argv[1] in ('00','02','03'):print((d/'11-GPU-101.md').read_text('utf8'))
  print(next(d.glob(sys.argv[1]+'-*.md')).read_text('utf8'))
