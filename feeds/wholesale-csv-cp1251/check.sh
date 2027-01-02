#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS -D price.headers "$BASE/wholesale.csv" -o wholesale.csv
grep -i '^content-type:' price.headers
python3 -c 'print(open("wholesale.csv","rb").read(64))'

python3 - <<'PY'
import csv
from decimal import Decimal
with open("wholesale.csv",encoding="cp1251",newline="") as f:
    table = csv.reader(f, delimiter=";", strict=True)
    assert next(table) == ["sku","title","price"]
    with open("ready.csv","w",encoding="utf-8",newline="") as dst:
        out = csv.writer(dst)
        out.writerow(["sku","title","price"])
        for sku,title,raw in table:
            price = Decimal(raw.replace(",","."))
            print(sku,title,price)
            out.writerow([sku,title,price])
PY
