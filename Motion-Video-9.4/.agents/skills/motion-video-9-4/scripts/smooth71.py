"""Screen-space checks at 30 fps. Flag abrupt motion and decoded repeats. Intentional holds are valid."""
from pathlib import Path
import subprocess as sp,math,json,sys
def analyze(samples,rigs):
    cuts={r['in'] for r in rigs}
    speeds=[{}]
    for prev,cur in zip(samples,samples[1:]):
        speeds.append({k:round(math.dist(prev[k],cur[k]),3) for k in cur.keys()&prev.keys()})
    issues=[];moving=[];peak={};still=[] if samples and samples[0] else [0]
    for f,row in enumerate(speeds):
        if f:
            if max(row.values(),default=0)>.035:moving.append(f)
            elif not samples[f] or samples[f-1].keys()==samples[f].keys():still.append(f)
        for k,v in row.items():
            if v>peak.get(k,[0])[0]:peak[k]=[v,f]
            if not 1<f<len(samples)-1:continue
            left=speeds[f-1].get(k);right=speeds[f+1].get(k)
            if left is None or right is None:continue
            kind=None
            if f in cuts and v>max(10,3*max(left,right)):kind='cut reset'
            elif v<.12 and min(left,right)>3:kind='one frame stop'
            elif v>max(16,3*max(left,right)):kind='single step jump'
            if kind:issues.append(dict(frame=f,layer=k,reason=kind,speed=[left,v,right]))
    fast=[dict(layer=k,peak=v,frame=f) for k,(v,f) in peak.items() if v>32]
    data=dict(review_fast=fast,frames=len(samples),moving=moving,still=still,peak_px_per_frame=peak,inspect=issues)
    Path('review/motion71.json').write_text(json.dumps(data,indent=2))
    print('Review motion71.json:',len(issues),'possible jumps or stalls')
    if fast:print('Shorten travel or begin earlier. Review these fast passes:',fast)
    if still:raise ValueError('No stage motion at frames '+str(still[:20])+'. Move a subject/graphic or measure an animated mesh anchor. Keep captions locked.')
    return data
def decoded(file,n):
    data=json.loads(Path('review/motion71.json').read_text(encoding='utf8'))
    if data['frames']!=n:raise ValueError('Re-run motion scan after retiming')
    # Lower-resolution luminance is used only for analysis. No edits or re-encoding of the master.
    p=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(file),'-map','0:v:0','-an','-vf','scale=180:320:flags=area,format=gray','-fps_mode','passthrough','-f','framemd5','-'],text=True)
    sig=[line.split(',')[-1].strip() for line in p.splitlines() if line and line[0]!='#']
    if len(sig)!=n:raise ValueError('Decoded count mismatch')
    same=[i for i in range(1,n) if sig[i]==sig[i-1]]
    suspect=same
    report=dict(file=str(file),frames=n,duplicate_luma=same,repeats_during_motion=suspect,screen_flags=data['inspect'])
    Path('review/cadence71.json').write_text(json.dumps(report,indent=2))
    if suspect:raise ValueError('Repeated image during intended motion. Check review/cadence71.json and render a fresh master.')
    print('Cadence: decoded',n,'frames. No exact luma repeats during expected movement.')
    return report
if __name__=='__main__':
    decoded(sys.argv[1],json.loads(Path('timeline.json').read_text(encoding='utf-8-sig'))['frames'])
