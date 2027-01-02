#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/expo.ics" -o expo.ics
grep '^DT' expo.ics

python3 - <<'PY'
from datetime import datetime,timedelta
days={}
with open("expo.ics",encoding="utf-8") as f:
    for s in f:
        key,sep,val=s.strip().partition(";VALUE=DATE:")
        if sep: days[key]=datetime.strptime(val,"%Y%m%d").date()
d=days["DTSTART"]
while d<days["DTEND"]:
    print(d)
    d+=timedelta(days=1)
PY
