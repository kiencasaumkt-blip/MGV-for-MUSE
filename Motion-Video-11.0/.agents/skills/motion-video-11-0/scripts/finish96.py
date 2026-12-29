"""Run inside one fully authored project. Keep each phase independently recoverable."""
import sys,subprocess as sp,json
from pathlib import Path
S=Path(__file__).resolve().parent
def run(script,*params):
    print('10.0',script,*params,flush=True)
    sp.run([sys.executable,'-B','-X','utf8',str(S/(script+'.py')),*params],check=True)
if __name__=='__main__':
    from delivery10 import require_voice
    require_voice()
    if set(sys.argv[1:])-{'--check','--capcut'}:raise SystemExit('finish96.py [--check] [--capcut]')
    for name in ('voice.json','cues.json','plan71.json','paper7.json','timeline.json','camera.json','shots.json','sound.json','review/ready71.json'):
        if not Path(name).is_file():raise SystemExit('Complete production stage first: '+name)
    cap='--capcut' in sys.argv
    movie=Path('exports')/(Path.cwd().name+('-CapCut-base' if cap else '')+'.mp4')
    if movie.exists() and '--check' not in sys.argv:raise SystemExit('Move previous export to a versioned filename first')
    for stage in [('roomcheck96',),('direct9','sync'),('plan71','verify'),('detail8',),('artcheck',),('text_sync',),('mix',)]:
        run(*stage)
    from text_sync import verify
    from mix_engine96 import check_mix96
    report=verify()
    check_mix96(json.loads(Path('timeline.json').read_text(encoding='utf-8-sig'))['frames'])
    print('Confirmed SFX:',report['count'],'unique:',report['unique'])
    if '--check' not in sys.argv:
        run('render','all',*(['--capcut'] if cap else []))
        run('audit97',str(movie))
        run('mgv_qc',str(movie),'--job',Path.cwd().name)
        print('Review contact sheet, transitions and listen to AAC before delivery:',movie)
