#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/vod/miss.m3u8" -o miss.m3u8
curl -fsS "$BASE/vod/ok.m3u8" -o ok.m3u8
grep 'ts$' *.m3u8

python3 - "$BASE" <<'PY'
from urllib.parse import urljoin
from urllib.request import urlopen
from urllib.error import HTTPError
import sys
for file in ("miss.m3u8","ok.m3u8"):
    for line in open(file):
        part=line.strip()
        if not part or part.startswith("#"): continue
        url=urljoin(sys.argv[1]+"/vod/"+file,part)
        try:
            with urlopen(url,timeout=5) as r: print(r.status,url,len(r.read()))
        except HTTPError as e: print(e.code,url)
PY
