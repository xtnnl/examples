#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for v in old new; do
  curl -fsS "$BASE/$v.xml" -o "$v.xml"
done
cat new.xml
printf '\n'

python3 - <<'PY'
from xml.etree import ElementTree as ET
from urllib.parse import urlsplit,parse_qs
for v in ("old","new"):
    try: loc=ET.parse(v+".xml").findtext(".//{*}loc")
    except ET.ParseError:
        print(v,"invalid XML")
        continue
    print(loc,parse_qs(urlsplit(loc).query))
PY
