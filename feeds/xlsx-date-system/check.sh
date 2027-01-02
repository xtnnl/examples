#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS "$BASE/march.xlsx" -o march.xlsx

python3 - <<'PY'
from datetime import date,timedelta
from xml.etree import ElementTree as ET
from zipfile import ZipFile
with ZipFile("march.xlsx") as z:
    book=ET.fromstring(z.read("xl/workbook.xml"))
    pr=book.find("{*}workbookPr")
    mac=pr is not None and pr.get("date1904") in ("1","true")
    sheet=ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    n=int(sheet.findtext(".//{*}c[@r='A1']/{*}v"))
d1=date(1899,12,30)+timedelta(days=n)
d2=date(1904,1,1)+timedelta(days=n)
print(n,mac,d1,d2,(d2-d1).days)
PY
