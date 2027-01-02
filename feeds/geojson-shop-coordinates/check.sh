#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/points.geojson" -o points.json

check_points() {
python3 - <<'PY'
import json
def near(x,y):
    return 37.3 < x < 37.9 and 55.5 < y < 55.95
for f in json.load(open("points.json"))["features"]:
    x,y=f["geometry"]["coordinates"][:2]
    print(f["properties"]["shop"], "ok" if near(x,y) else "swap?" if near(y,x) else "outside")
PY
}

check_points

python3 - <<'PY'
import json,pathlib
p=pathlib.Path("points.json")
batch=json.loads(p.read_bytes())
for item in batch["features"]:
    if item["properties"]["shop"]=="B":
        item["geometry"]["coordinates"]=[37.61,55.76]
p.write_text(json.dumps(batch),encoding="utf-8")
PY

check_points
