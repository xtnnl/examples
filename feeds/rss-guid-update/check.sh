#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for n in 1 2 3; do
  curl -fsS "$BASE/news/$n.rss" -o "$n.rss"
done
python3 - <<'PY'
import xml.etree.ElementTree as ET
for v in [2,3]:
    news={}
    for i in [1,v]:
        item=ET.parse(f"{i}.rss").find("./channel/item")
        news[item.findtext("guid")]=item.findtext("title")
    print(1,v,len(news),news)
PY
