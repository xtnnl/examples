#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for lang in ru en; do
  curl -fsS "$BASE/lang/$lang" -o "$lang.json"
done
cat en.json
printf '\n'

check_dictionary() {
python3 - <<'PY'
import json,string
from collections import Counter
ru,en=[json.load(open(k+".json",encoding="utf-8")) for k in ("ru","en")]
def names(s):
    return Counter(k for _,k,_,_ in string.Formatter().parse(s) if k is not None)
print("missing",sorted(ru.keys()-en.keys()))
print("extra",sorted(en.keys()-ru.keys()))
for key in sorted(ru.keys() & en.keys()):
    a,b=names(ru[key]),names(en[key])
    if a!=b: print(key,a-b,b-a)
PY
}

check_dictionary

python3 - <<'PY'
from pathlib import Path
import json
p=Path("en.json")
en=json.loads(p.read_bytes())
en["paid"]=en["paid"].replace("{total}","{sum}")
en["address"]="Address"
p.write_text(json.dumps(en),encoding="utf-8")
print(en["paid"].format(sum=125))
PY

check_dictionary
