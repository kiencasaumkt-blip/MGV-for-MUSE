"""Write a non-destructive per-script director worksheet after word alignment."""
import json,hashlib
from pathlib import Path
from spot import infer
def prepare96():
    cuefile=Path('cues.json')
    cues=json.loads(cuefile.read_text(encoding='utf-8-sig'))
    scenes=[]
    for row in cues['lines']:
        words=row['subtitle_words']
        if not words:raise ValueError('Time all words first: '+row['id'])
        stress=row.get('stress','').casefold().strip()
        index=next((i for i,w in enumerate(words) if stress and ' '.join(x['text'] for x in words[i:]).casefold().startswith(stress)),0)
        role=infer(row['speech']) or 'beat'
        options={
            'warning':['reveal','push'], 'proof':['detail','side-by-side'],
            'offer':['price','scale'], 'move':['follow','vertical'],
            'touch':['detail','follow'],'call':['pull','focus']
        }.get(role,['reveal','arc'])
        scenes.append(dict(cue=row['id'],speech=row['speech'],suggestedWordIndex=index,
           suggestedFrame=words[index]['at'],suggestedRole=role,compare=options,
           choose=dict(room='',why='',focus='',firstRead='',proof='',imageRefs=[],negativeSpace='',depths=[],lightAndShadow='',entryAndExit='',sfxReason='')))
    obj=dict(cueSha=hashlib.sha256(cuefile.read_bytes()).hexdigest(),frames=cues['frames'],suggestions=scenes)
    dest=Path('review/brief96.json')
    dest.parent.mkdir(exist_ok=True)
    if dest.exists():
        if json.loads(dest.read_text(encoding='utf-8-sig')).get('cueSha')==obj['cueSha']:return
        dest=dest.with_name('brief96-'+obj['cueSha'][:12]+'.json')
    if not dest.exists():dest.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
    print('Director worksheet:',dest)
if __name__=='__main__':prepare96()
