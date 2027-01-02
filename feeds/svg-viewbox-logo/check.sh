#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for v in old new; do
  curl -fsS "$BASE/brand/$v.svg" -o "$v.svg"
done
python3 - <<'PY'
import xml.etree.ElementTree as ET
for v in ("old","new"):
    root=ET.parse(v+".svg").getroot()
    x,y,w,h=map(float,root.get("viewBox").split())
    c=root.find("{*}circle")
    end=float(c.get("cx"))+float(c.get("r"))
    print(v,root.get("viewBox"),x+w,end,end<=x+w)
PY

printf '%s\n' "$BASE/brand/old.svg" "$BASE/brand/new.svg"
