#!/bin/sh
set -eu
: "${BASE:?Set BASE to the origin of your lab}"
case "${1-}" in /pay|/hooks/yookassa) ;; *) echo "Use /pay or /hooks/yookassa";exit 2;; esac
case "${2-}" in probe.json|event.json) ;; *) echo "Use probe.json or event.json";exit 2;; esac
curl -sS --max-time 12 -H 'Content-Type: application/json' --data-binary "@$2" \
  -w 'HTTP %{http_code}  %{content_type}\n' "${BASE%/}$1"
