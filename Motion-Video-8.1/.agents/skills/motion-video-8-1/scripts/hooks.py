"""Audition two or more sales openings, using the same engine and cache as the final voice."""
from pathlib import Path
import subprocess as sp,sys,shutil,json
base=Path(__file__).resolve().parent
p=Path('hooks.json')
if not p.exists():raise SystemExit('Write hooks.json using the structure of examples/hooks.json')
cfg=json.loads(p.read_text(encoding='utf-8-sig'))
if len(cfg['lines'])<2:raise ValueError('At least two different hooks required')
if any('seed' not in x for x in cfg['lines']):raise ValueError('Give each take an integer seed so the chosen reading can be reused.')
if cfg.get('anchor'):cfg['anchor']=str(Path(cfg['anchor']).resolve())
review=Path('review/hooks')
review.mkdir(parents=True,exist_ok=True)
(review/'voice.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2),encoding='utf8')
sp.run([sys.executable,'-X','utf8',base/'voice.py'],cwd=review,check=True)
cues=json.loads((review/'cues.json').read_text(encoding='utf8'))
Path('audio').mkdir(exist_ok=True)
for c in cues['lines']:
    a=review/c['take']
    shutil.copy2(review/c['directed_take'],review/(c['id']+'.wav'))
    shutil.copy2(a,Path(c['take']))
    print(c['id'],round(c['end']-c['start'],2),'s',review/(c['id']+'.wav'))
print('Use the selected JSON entry unchanged including emotion, stress, level, id, seed, speed, steps and profile in voice.json.')
