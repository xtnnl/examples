#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for v in old new; do
  curl -fsS "$BASE/mail/$v" -o "$v.html"
done
python3 - <<'PY'
from html.parser import HTMLParser
class Images(HTMLParser):
    def handle_starttag(self,tag,attrs):
        if tag=="img":
            a=dict(attrs)
            print(a.get("src"),a.get("alt"))
for f in ("old.html","new.html"):
    Images().feed(open(f,encoding="utf-8").read())
PY

curl -fsS -o logo.png -w "%{http_code} %{content_type}\n" "$BASE/product/a.png"
