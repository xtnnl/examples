#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/club.ics" -o club.ics
grep -E '^(UID|RECURRENCE-ID|DTSTART|RRULE)' club.ics

python3 - <<'PY'
from datetime import datetime,timedelta
rows=open("club.ics",encoding="utf-8").read().split("BEGIN:VEVENT\n")[1:]
def parse(r):
    return dict(x.split(":",1) for x in r.split("END:VEVENT")[0].splitlines())
a,b=map(parse,rows)
fmt="%Y%m%dT%H%M%SZ"
d=datetime.strptime(a["DTSTART"],fmt)
times=[(d+timedelta(weeks=i)).strftime(fmt) for i in range(3)]
assert a["UID"]==b["UID"]
times[times.index(b["RECURRENCE-ID"])]=b["DTSTART"]
print(times)
PY
