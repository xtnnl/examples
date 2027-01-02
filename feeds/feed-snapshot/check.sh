#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/s/17/stock" -o stock.json
curl -fsS "$BASE/s/18/price" -o price.json
python3 - <<'PY'
import json
p,s=[json.load(open(name+".json")) for name in ("price","stock")]
print(p["price"],s["stock"],p["batch"]==s["batch"])
PY

curl -fsS "$BASE/s/index" -o release.json
python3 - "$BASE" <<'PY'
import json,sys,urllib.request as req
doc=json.load(open("release.json"))
def read(kind):
    path=f'/s/{int(doc["batch"])}/{kind}'
    if path != doc[kind]: raise ValueError("path")
    with req.urlopen(sys.argv[1]+path,timeout=5) as r:
        return json.load(r)
p,s=read("price"),read("stock")
ok=p["batch"]==s["batch"]==doc["batch"] and p["sku"]==s["sku"]
print(p["price"],s["stock"],ok)
PY
