#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/nested.json" -o delivery.json
cat delivery.json
printf '\n'
python3 -c 'import json; print(json.load(open("delivery.json",encoding="utf-8"))["delivery"])'

python3 - <<'PY'
import json
def unique(pairs):
    result = {}
    for key,value in pairs:
        if key in result:
            raise ValueError("повтор: " + key)
        result[key] = value
    return result
try:
    with open("delivery.json",encoding="utf-8") as f:
        print(json.load(f,object_pairs_hook=unique))
except ValueError as error:
    print("Остановить импорт,",error)
PY
