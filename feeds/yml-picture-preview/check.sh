#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for v in old new; do
  curl -fsS "$BASE/shop/$v.xml" -o "$v.xml"
done
python3 - <<'PY'
from xml.etree import ElementTree as ET
for filename in ("old.xml","new.xml"):
    offer = ET.parse(filename).find("offer")
    print(offer.get("id"), offer.findtext("picture"))
PY

curl -fsS "$BASE/product/a.png" -o a.png
python3 -c 'print(open("a.png","rb").read(8)==b"\x89PNG\r\n\x1a\n")'
