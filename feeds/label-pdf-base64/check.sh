#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS -D response.txt "$BASE/labels/24" -o label.json
grep -i '^content-type:' response.txt
python3 -c 'import json; d=json.load(open("label.json")); print(d.keys(),d["media"],d["bytes"])'

python3 - <<'PY'
from pathlib import Path
import base64,json
d=json.loads(Path("label.json").read_bytes())
payload=base64.b64decode(d["content"],validate=True)
print(len(payload),payload[:5])
if len(payload)!=d["bytes"] or not payload.startswith(b"%PDF-"):
    raise ValueError("unexpected label")
Path("sample-24.pdf").write_bytes(payload)
PY
