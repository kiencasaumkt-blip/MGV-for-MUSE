"""Estimate useful pixels at reading distance. Report only. Do not resample or fabricate detail."""
from pathlib import Path
from PIL import Image
import json,math
def inspect8():
    plan=json.loads(Path('paper7.json').read_text(encoding='utf-8-sig'))
    rows=[]
    for layer in plan['layers']:
        if layer['kind']!='image':continue
        p=Path(layer['src']).resolve()
        if not p.is_relative_to(Path.cwd().resolve()):raise ValueError('Image must be local')
        with Image.open(p) as im:
            w,h=im.size
            box=im.getchannel('A').point(lambda a:255 if a>30 else 0).getbbox() if 'A' in im.getbands() else (0,0,w,h)
            if not box:raise ValueError('Transparent photo '+layer['id'])
        ink=[box[2]-box[0],box[3]-box[1]]
        sizing=(max if layer.get('crop') else min)(layer['w']/w,layer.get('h',layer['w'])/h)
        pose={'scale':1,'z':0,'opacity':1,'blur':0,**layer.get('pose',{})}
        factors=[]
        for frame in layer.get('keys') or [{}]:
            pose.update(frame)
            if pose['opacity']>.78 and pose['blur']<1.5:
                factors.append(sizing*pose['scale']*1650/max(540,1650-pose['z']))
        ratio=max(factors or [sizing])
        rows.append(dict(id=layer['id'],source=[w,h],opaque_px=ink,display_px=[round(s*ratio) for s in ink],magnification=round(ratio,3),target_opaque_px=[math.ceil(s*ratio*1.4) for s in ink],advice='replace_or_reduce' if ratio>1.17 else 'inspect_at_100pct' if ratio>.84 else 'ample'))
    Path('review').mkdir(exist_ok=True)
    Path('review/detail8.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False),encoding='utf8')
    print('Check for upscaling:',[x['id'] for x in rows if x['advice']=='replace_or_reduce'])
    return rows
if __name__=='__main__':inspect8()
