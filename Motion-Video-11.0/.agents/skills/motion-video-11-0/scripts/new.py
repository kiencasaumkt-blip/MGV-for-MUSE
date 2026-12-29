from pathlib import Path
import shutil,sys,os,subprocess as sp,json
base=Path(__file__).resolve().parents[1]
ref=base/'assets/v2'
dest=Path(sys.argv[1]).resolve()
if dest.exists():raise SystemExit('Choose a new project name to preserve earlier work.')
if '--demo' in sys.argv:
    shutil.copytree(ref,dest)
else:
    dest.mkdir(parents=True)
    for f in ('type-v2.css','motion-v2.mjs','package.json','package-lock.json'):shutil.copy2(ref/f,dest/f)
    shutil.copytree(ref/'fonts',dest/'fonts')
    for name in ('assets','audio','exports','review'): (dest/name).mkdir()
    (dest/'assets/supplied').mkdir()
    shutil.copy2(base/'assets/project7.html',dest/'index.html')
    for name in ('paper7','images7','morph7','plan71','world95'):
        shutil.copy2(base/('examples/'+name+'.json'),dest/(name+'.example.json'))
    for sample in ('rooms96.example.json','mixed95.json','lens98.json'):
        shutil.copy2(base/'examples'/sample,dest/sample)
    shutil.copy2(base/'examples/hooks.json',dest/'hooks.example.json')
    shutil.copy2(base/'examples/voice.json',dest/'voice.example.json')
    shutil.copy2(base/'examples/camera.json',dest/'camera.example.json')
    shutil.copy2(base/'examples/shots.json',dest/'shots.example.json')
    shutil.copy2(base/'examples/sound-punch.json',dest/'sound.example.json')
    shutil.copy2(base/'examples/sound-punch.json',dest/'sound.json')
for tool in ('room96.mjs','portal98.mjs','world95.mjs','paper7.css','relight8.mjs','studio8.mjs','motion7.mjs','morph7.mjs','subtitles6.mjs','camera5.mjs','cinema.mjs','type-depth.css','photo4.mjs','words4.mjs'):
    if (base/'assets'/tool).exists():shutil.copy2(base/'assets'/tool,dest/tool)
print(dest)
sp.run([shutil.which('npm.cmd' if os.name=='nt' else 'npm'),'ci','--no-audit','--no-fund'],cwd=dest,check=True)
