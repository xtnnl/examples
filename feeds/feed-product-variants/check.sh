#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/variants.tsv" -o variants.tsv
cat variants.tsv

python3 - <<'PY'
import csv, collections
with open("variants.tsv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
for fields in [("id",), ("item_group_id","color","size")]:
    ix = collections.defaultdict(list)
    for n,r in enumerate(rows,2):
        ix[tuple(r[k] for k in fields)].append(n)
    print([(k,v) for k,v in ix.items() if len(v)>1])
PY

python3 - <<'PY'
import csv
with open("variants.tsv", encoding="utf-8", newline="") as f:
    rows=list(csv.DictReader(f, delimiter="\t"))
first,last={},{}
for r in rows:
    pair=(r["color"],r["size"])
    first.setdefault(r["id"],pair)
    last[r["id"]]=pair
print("first",sorted(set(first.values())))
print("last",sorted(set(last.values())))
PY
