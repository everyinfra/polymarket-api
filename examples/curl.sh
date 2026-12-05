#!/usr/bin/env bash
# Polymarket API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Polymarket API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh markets
#   bash examples/curl.sh events
#   bash examples/curl.sh trades "<market slug>" # markets 结果里的 slug / the slug from a markets row
#
# 翻页：把响应里的 next_page_token 放进 params.page_token 再调一次，每页算一次调用。
# Next page: send the response's next_page_token back as params.page_token. Each page is one call.
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <markets|events|trades> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a market slug" >&2; exit 2; }; }

case "$action" in
  markets | events) params="{}" ;;
  trades)           need; params="{\"market\":\"$value\"}" ;;
  *) echo "unknown action: $action (use markets, events or trades)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"polymarket\",\"action\":\"$action\",\"params\":$params}"
echo
