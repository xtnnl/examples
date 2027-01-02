#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/build.xml" -o build.xml
cat build.xml
printf '\n'

python3 - <<'PY'
import xml.etree.ElementTree as ET
from collections import Counter
root=ET.parse("build.xml").getroot()
counts=Counter()
for case in root.iter("testcase"):
    key=(case.get("classname"),case.get("name"))
    status=next((v for k,v in [("error","error"),("failure","failed"),("skipped","skipped")] if case.find(k) is not None),"passed")
    print(key,status)
    counts[status]+=1
print(sum(counts.values()),counts)
PY
