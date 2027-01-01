#!/bin/sh
i=1
while [ "$i" -le 10 ]; do
  stamp=$(date -u '+%Y-%m-%dT%H:%M:%SZ')
  body=$(curl -qfs --max-time 4 --max-filesize 1024 "$1/probe.txt?n=$i")
  rc=$?
  if [ "$rc" -ne 0 ]; then
    result="curl-$rc"
  elif [ "$body" = live-74 ]; then
    result=ok
  else
    result=wrong-body
  fi
  printf '%s %02d %s\n' "$stamp" "$i" "$result"
  i=$((i + 1))
  sleep 5
done
