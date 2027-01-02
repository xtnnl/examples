#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for y in 0 1; do
  curl -fsS -o "row-$y.png" -w "%{http_code} %{content_type}\n" "$BASE/tiles/1/1/$y.png"
done

python3 - "$BASE" <<'PY'
import sys
z=x=1
for side,y in [("north",0),("south",1)]:
    remote=(1<<z)-1-y
    print(side,f"{sys.argv[1]}/tiles/{z}/{x}/{remote}.png")
PY
