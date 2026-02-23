#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

"$SCRIPT_DIR/verify-merged-pr-webhook.sh" "$REPO_ROOT/examples/webhooks/merged-pr-event.json" >/tmp/verify_webhook_ok.txt

tmp_payload="$(mktemp)"
cat >"$tmp_payload" <<JSON
{
  "action": "opened",
  "pull_request": {
    "merged": false,
    "body": "No linked issue"
  }
}
JSON

if "$SCRIPT_DIR/verify-merged-pr-webhook.sh" "$tmp_payload" >/tmp/verify_webhook_bad.txt 2>&1; then
  echo "expected invalid payload to fail" >&2
  rm -f "$tmp_payload"
  exit 1
fi

rm -f "$tmp_payload"
echo "tests_passed=true"
