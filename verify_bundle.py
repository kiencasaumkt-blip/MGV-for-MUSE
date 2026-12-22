from pathlib import Path
import json,hashlib
base=Path(__file__).resolve().parent
items=json.loads((base/'manifest.json').read_text(encoding='utf8'))
for name,expected in items.items():
    path=base/name
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise SystemExit("Missing or changed: "+name)
print("MGV for MUSE 5.0.1 OK",len(items),"files")
