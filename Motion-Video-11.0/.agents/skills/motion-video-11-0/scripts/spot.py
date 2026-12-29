"""Deterministic spotting, no downloads, no music. Frame numbers start at zero."""
from pathlib import Path
import hashlib,json,re,unicodedata
ROOT=Path(__file__).resolve().parents[1]/'assets/sfx5'
BANK={r['id']:r for r in json.loads((ROOT/'index.json').read_text(encoding='utf8'))}
POOLS={
 'shock':[187,231,167,17], 'tech':[231,187,219], 'reveal':[95,233,161,53,148],
 'warning':[17,187,231], 'touch':[169,186,215,31,32,173,69,97],
 'type':[151,111,186,215], 'move':[25,28,117,102,123,157],
 'proof':[194,213,217,59,149], 'offer':[47,68,193,238],
 'call':[149,32,53,169], 'beat':[68,47,76,158,122,41],
 'bright':[167,95,59,2], 'material':[17,101,68,47]}
def clean(s):
 return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if unicodedata.category(c)!='Mn')
def infer(s):
 s=clean(s)
 if re.search(r'\b(khong|het|chang|chua|khoi)\b',s):return None
 for role,rx in [('call',r'\b(nhan tin|dat ngay|bam ngay|mua ngay|thu ngay|lien he|dang ky)\b'),
  ('warning',r'\b(sai|loi|hong|mat tien|nguoi khac|dung lai|canh bao)\b'),
  ('proof',r'\b(giu nguyen|y nguyen|ban goc|thanh cong|chinh xac|dung roi|vinh vien|hoan tat)\b'),
  ('type',r'\b(go|nhap lenh|ban phim)\b'),('touch',r'\b(chon|cham|bam|nhan nut|click)\b'),
  ('move',r'\b(doi nen|doi trang phuc|chuyen sang|keo|truot|lat qua)\b'),
  ('reveal',r'\b(anh sang|ket qua|bat mi|truoc va sau|lo dien|mo khoa)\b'),
  ('offer',r'\b(gia|goi \d|trieu|ty|nghin|uu dai|giam \d|token|\d+ ca)\b')]:
  if re.search(rx,s):return role
 return None
def design(plan,cfg):
 if cfg.get('music',False) is not False:raise ValueError('Only voice and effects are supported')
 N=plan['frames'];ev=plan['events'];book=[];decisions=[];used={};byframe={e['frame']:e for e in ev if not e.get('subtitle_only')}
 hook=cfg.get('hook',{'frame':min(2,N-1),'role':'bright'})
 if not isinstance(hook,dict) or hook.get('role') not in POOLS or not 0<=hook['frame']<min(N,15):raise ValueError('Set hook.frame in the first 0.5 s and hook.role')
 explicit=[dict(hook,hook=True)]+cfg.get('events',[])
 if any('file' in e for e in explicit):raise ValueError('Migrate old sound.json: use role, frame and optional Q id, not legacy file paths.')
 candidates=[]
 for i,e in enumerate(explicit):
  f=e['frame'];role=e.get('role')
  if type(f)!=int or not 0<=f<N or role not in POOLS or (i and not str(e.get('why','')).strip()):raise ValueError('Invalid action or missing why: '+str(e))
  if any(abs(f-t)<6 for t in [k['frame'] for k in explicit[:i]]):raise ValueError('Two primary accents within 6 frames. Merge them.')
  candidates.append((0,f,role,e))
 if cfg.get('auto_text',True):
  for e in ev:
   if e.get('subtitle_only'):continue
   role=infer(e['text'])
   if role:candidates.append((1,e['frame'],role,{}))
   elif e['text'].isupper() and len(e['text'])>3:candidates.append((2,e['frame'],'beat',{}))
 for priority,f,role,e in sorted(candidates):
  gap=(6,17,36)[priority]
  if any(abs(f-h['frame'])<gap for h in book):continue
  if priority and sum(abs(f-h['frame'])<45 for h in book)>=2:continue
  book.append(dict(frame=f,role=role,priority=priority,spec=e))
 book.sort(key=lambda e:e['frame'])
 out=[]
 for cue in book:
  f=cue['frame'];role=cue['role'];e=cue['spec'];first=bool(e.get('hook'));custom=e.get('id')
  choices=[custom] if custom else ['Q%03d'%i for i in POOLS[role]]
  if first and not custom:
   choices=[x for x in choices if BANK[x]['centroid_hz']>=1400] or ['Q167','Q187']
  def score(i):
   a=BANK[i]
   return (int(bool(out) and out[-1]['family']==a['role']),used.get(i,-9999),choices.index(i))
  if custom and (custom not in BANK or BANK[custom]['role']=='music' or (not BANK[custom]['auto'] and not e.get('auditioned'))):raise ValueError('Unknown, music or unreviewed id: '+str(custom))
  ok=[i for i in choices if f-used.get(i,-9999)>=180 and (not out or i!=out[-1]['id'])]
  if not ok:
   if cue['priority']:continue
   raise ValueError('Repeated effect too soon. Change ID or timing: '+str(e))
  idx=min(ok,key=score);item=BANK[idx]
  if out and item['role']==out[-1]['family'] and f-out[-1]['frame']<32:
   if cue['priority']:continue
   raise ValueError('Leave more space between effects of the same family: '+str(e))
  used[idx]=f
  ms={'move':290,'proof':235,'type':170,'reveal':300,'offer':220,'touch':130,'call':190}.get(role,180)
  db=-5.8 if first else (-14 if cue['priority']==2 else -10.5)
  if not first and item['centroid_hz']>4800:db-=1.8
  if not first and item['centroid_hz']<150:db+=1
  level=max(-22,min(-2.5 if first else -4,float(e.get('db',db))+float(cfg.get('gain_db',5.3))))
  length=int(e.get('length_ms',ms))
  if not 55<=length<=750:raise ValueError('length_ms 55..750')
  out.append(dict(id=idx,frame=f,role=role,family=item['role'],source=item['original'],sample=f*1600,peak_db=round(level,1),
   length_ms=length,trim_ms=float(e.get('trim_ms',item['onset_ms'])),text=byframe.get(f,{}).get('text',''),
   why=e.get('why') or ('Opening contrast' if first else 'Keyword: '+byframe[f]['text']),bus='text' if f in byframe else 'action'))
 for e in ev:
  h=next((h for h in out if h['frame']==e['frame']),None)
  decisions.append(dict(frame=e['frame'],text=e['text'],id=h['id'] if h else None,reason=h['why'] if h else ('near visible action' if any(abs(e['frame']-x['frame'])<17 for x in out) else 'leave speech clear')))
 return out,decisions
if __name__=='__main__':
 import argparse,subprocess
 p=argparse.ArgumentParser();p.add_argument('query',nargs='?',default='');p.add_argument('--preview');p.add_argument('--check',action='store_true');a=p.parse_args()
 if a.check:
  for r in BANK.values():
   if hashlib.sha256((ROOT/r['file']).read_bytes()).hexdigest()!=r['sha256']:raise SystemExit('Changed '+r['id'])
  print('Verified',len(BANK))
 elif a.preview:
  r=BANK[a.preview];Path('review').mkdir(exist_ok=True)
  subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,r['onset_ms']/1000-.03)),'-i',str(ROOT/r['file']),'-vn','-t','2','-af','volume=-6dB','review/'+r['id']+'.wav'],check=True)
 else:
  for r in BANK.values():
   if clean(a.query) in clean(r['original']+' '+r['id']+' '+r['role']):print(r['id'],r['role'],r['seconds'],'auto' if r['auto'] else 'review',r['original'])
