#!/usr/bin/env bash
# pulsewatch - basit uptime kontrolü

SITES_FILE="sites.txt"

while read -r url; do
  [ -z "$url" ] && continue

  result=$(curl -o /dev/null -s -w "%{http_code} %{time_total}" --max-time 10 "$url")
  code=${result% *}
  time=${result#* }

  if [ "$code" -ge 200 ] && [ "$code" -lt 400 ]; then
    status="UP"
  else
    status="DOWN"
  fi

  echo "$(date '+%Y-%m-%d %H:%M:%S') $status $code ${time}s $url"
done < "$SITES_FILE"
