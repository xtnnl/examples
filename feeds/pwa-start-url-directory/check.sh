#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for v in old new; do
  curl -fsS "$BASE/demo/config/$v.webmanifest"
  printf '\n'
done

python3 - "$BASE" <<'PY'
import json,sys,urllib.request as req
from urllib.parse import urljoin
from urllib.error import HTTPError
for v in ("old","new"):
    u=sys.argv[1]+f"/demo/config/{v}.webmanifest"
    with req.urlopen(u,timeout=5) as r:
        page=urljoin(r.url,json.load(r)["start_url"])
    try:
        with req.urlopen(page,timeout=5) as r: print(page,r.read().decode())
    except HTTPError as ex: print(page,ex.code)
PY
