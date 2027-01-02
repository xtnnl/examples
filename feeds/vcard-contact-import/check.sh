#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

curl -fsS -D contact.headers "$BASE/desk.vcf" -o desk.vcf
grep -i '^content-type:' contact.headers
python3 - <<'PY'
from pathlib import Path
raw=Path("desk.vcf").read_bytes()
print("CRLF",raw.count(b"\r\n"))
for line in raw.decode("utf-8").splitlines():
    print(repr(line))
PY

printf '%s\n' "$BASE/desk.vcf"
