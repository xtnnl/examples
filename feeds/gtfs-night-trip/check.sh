#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/stop_times.txt" -o stops.csv
cat stops.csv

python3 - <<'PY'
import csv
from datetime import datetime,timedelta
def offset(s):
    h,m,sec=map(int,s.split(":"))
    if h<0 or not 0<=m<60 or not 0<=sec<60: raise ValueError(s)
    return timedelta(hours=h,minutes=m,seconds=sec)
day=datetime(2026,10,5)
with open("stops.csv",newline="") as f:
    rows=sorted(csv.DictReader(f),key=lambda r:int(r["stop_sequence"]))
if len({int(r["stop_sequence"]) for r in rows}) != len(rows):
    raise ValueError("duplicate stop_sequence")
last=timedelta()
for r in rows:
    a,d=map(offset,[r["arrival_time"],r["departure_time"]])
    assert last<=a<=d
    print(r["stop_id"],day+a)
    last=d
PY
