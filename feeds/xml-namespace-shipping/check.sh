#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/shipping.xml" -o shipping.xml
python3 - <<'PY'
import xml.etree.ElementTree as ET
b = ET.parse("shipping.xml").getroot()
print(b.findall("Item"))
print(b.tag, [x.tag for x in b])
PY

python3 - <<'PY'
import xml.etree.ElementTree as ET
b = ET.parse("shipping.xml").getroot()
ns = {"s":"urn:demo:ship:2"}
if b.tag != "{urn:demo:ship:2}Batch":
    raise ValueError("unexpected batch")
for row in b.findall("s:Item",ns):
    print(row.attrib["id"], int(row.findtext("s:Qty",namespaces=ns)))
PY
