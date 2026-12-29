from web99 import load,output,prepare,P
from plan71 import gate
def main():
 gate()
 rows=[dict(id=r['id'],kind='muse',path=r['file'],sha256=r['sha256']) for r in load('review/ready71.json')['images']]
 if P('supplement99.json').exists():
  extra=load('supplement99.json')
  if any(x['kind'] not in ('web','supplied') for x in extra):raise ValueError('Use Muse for generated images')
  rows+=extra
 if len({x['id'] for x in rows})!=len(rows):raise ValueError('Duplicate image ID')
 output('sources99.json',rows)
 prepare(rows)
if __name__=='__main__':main()
