"""Verify the distribution, or install one role into an independent workspace."""
from pathlib import Path
import argparse, json, hashlib, shutil, tempfile, os

ROOT=Path(__file__).resolve().parent
RENDER='Motion-Video-11.0'
ENTRY=RENDER+'/.agents/skills/motion-video-11-0/'
META={'WEB.md','README.md','AGENTS.md','SKILL.md','VERSION.txt'}
def digest(p):
    with p.open('rb') as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
        return h.hexdigest()

def validated():
    items=json.loads((ROOT/'manifest.json').read_text(encoding='utf8'))
    for name,h in items.items():
        p=ROOT/name
        if not p.resolve().is_relative_to(ROOT) or p.is_symlink() or not p.is_file() or digest(p)!=h:
            raise SystemExit("Missing or changed: "+name)
    modules=json.loads((ROOT/'muse/index.json').read_text(encoding='utf8'))
    if set(modules)!={p.name for p in (ROOT/'muse').glob('*.md')} or len(modules)!=len(set(modules)):
        raise SystemExit('Invalid module index')
    for name in [*META,'muse/index.json',*['muse/'+f for f in modules],RENDER+'/AGENTS.md',ENTRY+'SKILL.md',ENTRY+'references/36-giong-bong-chuyen-dong.md',ENTRY+'scripts/voice.py',ENTRY+'assets/motion7.mjs',ENTRY+'director10/11-GPU-101.md',ENTRY+'references/40-muse.md',ENTRY+'scripts/muse94.py',ENTRY+'scripts/drive94.py',ENTRY+'references/41-chu.md','muse/11_dao-dien-anh-muse-drive__SKILL.md',ENTRY+'scripts/drama11.py',ENTRY+'scripts/master93.py',ENTRY+'assets/Nam11.wav']:
        if name not in items:raise SystemExit('Missing entry: '+name)
    if (ROOT/'VERSION.txt').read_text().strip()!='5.0' or (ROOT/RENDER/'VERSION.txt').read_text().strip()!='11.0':
        raise SystemExit('Version mismatch')
    n=sum(p.startswith(ENTRY+'assets/sfx5/') and not p.endswith('.json') for p in items)
    actual={p.relative_to(ROOT).as_posix() for p in (ROOT/RENDER).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'}
    if n!=245 or actual!={k for k in items if k.startswith(RENDER+'/')}:raise SystemExit('Incomplete production resources')
    skill=ROOT/ENTRY
    ref=json.loads((skill/'assets/nam11.json').read_text(encoding='utf8'))
    bank=json.loads((skill/'assets/sfx5/index.json').read_text(encoding='utf8'))
    if digest(skill/'assets/Nam11.wav')!=ref['sha256'] or len(bank)!=n or any(r['role']=='music' or items.get(ENTRY+'assets/sfx5/'+r['file'])!=r['sha256'] for r in bank):
        raise SystemExit('Invalid Nam11 reference or effects bank')
    print('MGV 5.0 OK | Motion Video 11.0 |',n,'SFX |',len(modules),'Muse modules |',len(items),'verified files')
    return items

def install(items,role,dst):
    if dst.is_symlink():raise SystemExit('Use a real directory')
    dst=dst.resolve()
    if dst.is_relative_to(ROOT) or ROOT.is_relative_to(dst):raise SystemExit('Choose a separate workspace')
    selected={k:(k[len(RENDER)+1:] if role=='renderer' else k) for k in items if
              (k.startswith(RENDER+'/') if role=='renderer' else k in META or k.startswith('muse/'))}
    def matches(folder):
        return all((folder/p).is_file() and not (folder/p).is_symlink() and digest(folder/p)==items[k] for k,p in selected.items())
    if dst.exists():
        if matches(dst):print('Already installed',role,dst);return
        raise SystemExit('Destination differs. Keep local work and use a new folder.')
    dst.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dst.parent,prefix='.mgv-install-') as tmp:
        folder=Path(tmp)/'package'
        for k,p in selected.items():
            to=folder/p
            to.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/k,to)
        if not matches(folder):raise SystemExit('Installation check failed')
        folder.rename(dst)
    print('Installed',role,len(selected),'files at',dst)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--install',choices=['muse','renderer'])
    ap.add_argument('--dest',type=Path)
    a=ap.parse_args()
    if bool(a.install)!=bool(a.dest):ap.error('Provide --install and --dest together')
    data=validated()
    if a.install:install(data,a.install,a.dest)
