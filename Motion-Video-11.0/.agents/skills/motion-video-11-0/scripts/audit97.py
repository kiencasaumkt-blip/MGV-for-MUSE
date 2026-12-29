"""Stream low resolution luma. Flag suspect frames for human review, never grade based on averages alone."""
import json,sys,subprocess as sp
from pathlib import Path
import numpy as np
def read(f):
    return json.loads(Path(f).read_text(encoding='utf-8-sig'))
def run(f):
    meta=read('paper7.json'); rooms=meta.get('rooms96',[])
    n=read('timeline.json')['frames'];notes=[]
    photos=[x for x in meta['layers'] if x['kind']=='image' and not x.get('proof8') and x.get('material8')!='proof']
    if len(photos)>=4:
        for key in ['w','lens81','material8']:
            if len(set(str(a.get(key)) for a in photos))==1:notes.append('Review uniform '+key+' across all photos')
        if sum(bool(a.get('longShadow81')) for a in photos)>len(photos)*.4:notes.append('Too many projected shadows')
    for k in range(1,len(rooms)):
        if rooms[k]['at']<=rooms[k-1]['at']:raise ValueError('Invalid rooms')
    cmd=['ffmpeg','-nostdin','-v','error','-i',str(f),'-an','-vf','scale=144:256,format=gray','-f','rawvideo','-']
    frames=0;last=None;frozen=[];low=[];diff=[];bright=[]
    with sp.Popen(cmd,stdout=sp.PIPE) as proc:
        while True:
            buf=proc.stdout.read(144*256)
            if not buf:break
            a=np.frombuffer(buf,np.uint8).reshape(256,144)
            if frames%10==0:
                mode=next((x['mode'] for x in reversed(rooms) if x['at']<=frames),'pool')
                edge=np.r_[a[:28].ravel(),a[-28:].ravel(),a[:, :7].ravel(),a[:, -7:].ravel()]
                if mode!='night':
                    br=int(np.percentile(edge,85));bottom=int(np.median(a[-22:]))
                    bright.append((frames,br,bottom))
                    if br>247 and np.percentile(edge,25)>235:notes.append('Check uniform white margins at frame '+str(frames))
                    if br<180 or bottom<145:low.append(frames)
            if last is not None:
                delta=np.abs(a[25:173].astype('int16')-last[25:173]).mean()
                if delta<.012:frozen.append(frames)
                if delta>35:diff.append(frames)
            last=a;frames+=1
    if proc.returncode or n!=frames:raise ValueError('Decode or frame count error')
    if low:notes.append('Inspect dark background or intentional foreground crop')
    stops=[i for i,j in zip(frozen,frozen[2:]) if j-i==2]
    if stops:notes.append('Possible hold on subject')
    from master93 import meter
    loud,tp=meter(f)
    if tp>-1 or abs(loud+10.3)>1:notes.append('Review AAC peaks/loudness')
    report=dict(frames=frames,readings=bright,low=low,hold=stops,largeChanges=diff,lufs=loud,dbtp=tp,review=notes)
    Path('review/audit97.json').write_text(json.dumps(report,indent=1))
    print('10.0',frames,loud,tp,notes)
if __name__=='__main__':run(sys.argv[1])
