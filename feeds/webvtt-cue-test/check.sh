#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../prepare.sh"

for v in old new; do
  curl -fsS "$BASE/cc/$v.vtt"
done

printf '%s\n' "$BASE/cc/old" "$BASE/cc/new"
