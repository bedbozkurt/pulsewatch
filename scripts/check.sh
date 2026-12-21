#!/usr/bin/env bash
# pulsewatch - basit uptime kontrolü

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
SITES_FILE="$PROJECT_DIR/sites.txt"
LOG_DIR="$PROJECT_DIR/logs"
LOG_FILE="$LOG_DIR/pulsewatch.log"

mkdir -p "$LOG_DIR"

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

  echo "$(date '+%Y-%m-%d %H:%M:%S') $status $code ${time}s $url" | tee -a "$LOG_FILE"
done < "$SITES_FILE"
