"""Download an approved public image or self-contained GLB to the current project."""
import argparse,ipaddress,json,hashlib,socket,urllib.parse as url,urllib.request as web
from pathlib import Path
from PIL import Image
from io import BytesIO
import re,struct

def validate(u):
    p=url.urlparse(u)
    if p.scheme!='https' or not p.hostname or p.username or p.password or p.port not in (None,443):
        raise ValueError('Use a public HTTPS source')
    for z in socket.getaddrinfo(p.hostname,443):
        if not ipaddress.ip_address(z[4][0]).is_global:raise ValueError('Not a public address')
class Redirect(web.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        validate(newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('url');ap.add_argument('name')
    for k in ['page','rights','author','use']:ap.add_argument('--'+k,required=True)
    args=ap.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]+\.(?:png|webp|jpg|jpeg|glb)',args.name):raise ValueError('Name must be a local JPG, PNG, WEBP or GLB basename')
    validate(args.url);validate(args.page)
    path=Path('assets')/args.name;path.parent.mkdir(exist_ok=True)
    if path.exists():raise FileExistsError('Use existing source or assign a new name')
    cap=90*1024*1024
    with web.build_opener(Redirect()).open(web.Request(args.url,headers={'User-Agent':'Makemotionvideo/4.0 local production asset import'}),timeout=45) as r:
        data=r.read(cap+1)
    if len(data)>cap:raise ValueError('Asset exceeds 90 MiB. Select a smaller LOD or download through the source site.')
    if path.suffix=='.glb':
        if data[:4]!=b'glTF' or struct.unpack_from('<II',data,4)!=(2,len(data)):raise ValueError('Invalid GLB')
        meta=json.loads(data[20:20+struct.unpack_from('<I',data,12)[0]])
        if not meta.get('meshes') or any('uri' in t and not t['uri'].startswith('data:') for k in ['images','buffers'] for t in meta.get(k,[])):raise ValueError('Require self-contained GLB with geometry')
        dims={'meshes':len(meta['meshes'])}
    else:
        with Image.open(BytesIO(data)) as im:
            if im.format!={'.jpg':'JPEG','.jpeg':'JPEG','.png':'PNG','.webp':'WEBP'}[path.suffix]:raise ValueError('Format mismatch')
            dims={'size':im.size};im.verify()
    record=dict(asset=path.as_posix(),source=args.page,rights=args.rights,author=args.author,use=args.use,sha256=hashlib.sha256(data).hexdigest(),**dims)
    with path.open('xb') as f:f.write(data)
    with Path('sources.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps(record,ensure_ascii=False)+'\n')
    print(json.dumps(record))
if __name__=='__main__':main()
