#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

python3 - "$BASE" <<'PY'
import sys,json
from urllib.parse import urljoin
from urllib.request import urlopen
from urllib.error import HTTPError
for v in ("old","new"):
    url=sys.argv[1]+"/api/docs/"+v+".json"
    with urlopen(url,timeout=5) as r:
        ref=json.load(r)["components"]["schemas"]["Price"]["$ref"]
    target=urljoin(url,ref)
    try:
        with urlopen(target,timeout=5) as model:
            print(model.status,target,json.load(model))
    except HTTPError as e:
        print(e.code,target)
PY

for path in new.json models/price.json; do
  curl -fsS -o /dev/null -w "%{http_code}\n" "$BASE/api/docs/$path"
done
