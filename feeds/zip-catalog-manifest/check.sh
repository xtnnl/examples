#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/docs.zip" -o sample.zip
python3 -m zipfile -l sample.zip

python3 - <<'PY'
import zipfile,csv,io,collections
with zipfile.ZipFile("sample.zip") as z:
    names=[i.filename for i in z.infolist() if not i.is_dir()]
    if len(set(names)) != len(names): raise ValueError("duplicate paths")
    actual=set(names)-{"items.csv"}
    wanted=collections.defaultdict(list)
    with io.TextIOWrapper(z.open("items.csv"),encoding="utf-8",newline="") as f:
        for row in csv.DictReader(f):
            wanted[row["file"]].append(row["id"])
    for key in sorted(wanted.keys()-actual): print("missing",key,wanted[key])
    print("extra",sorted(actual-wanted.keys()))
PY
