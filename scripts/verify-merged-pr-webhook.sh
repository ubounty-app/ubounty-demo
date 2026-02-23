#!/usr/bin/env bash
set -euo pipefail

PAYLOAD_PATH="${1:-examples/webhooks/merged-pr-event.json}"

if ! command -v jq >/dev/null 2>&1; then
  echo "jq is required" >&2
  exit 2
fi

if [ ! -f "$PAYLOAD_PATH" ]; then
  echo "payload file not found: $PAYLOAD_PATH" >&2
  exit 2
fi

action="$(jq -r '.action // empty' "$PAYLOAD_PATH")"
merged="$(jq -r '.pull_request.merged // false' "$PAYLOAD_PATH")"
pr_body="$(jq -r '.pull_request.body // empty' "$PAYLOAD_PATH")"

if [ "$action" != "closed" ]; then
  echo "invalid webhook: action must be closed" >&2
  exit 1
fi

if [ "$merged" != "true" ]; then
  echo "invalid webhook: pull_request.merged must be true" >&2
  exit 1
fi

if ! printf '%s' "$pr_body" | grep -Eqi '(Fixes|Closes|Resolves) #[0-9]+'; then
  echo "invalid webhook: PR body must include Fixes/Closes/Resolves #<issue>" >&2
  exit 1
fi

repo="$(jq -r '.repository.full_name // empty' "$PAYLOAD_PATH")"
pr_number="$(jq -r '.pull_request.number // empty' "$PAYLOAD_PATH")"
pr_url="$(jq -r '.pull_request.html_url // empty' "$PAYLOAD_PATH")"
contributor="$(jq -r '.pull_request.user.login // empty' "$PAYLOAD_PATH")"
merger="$(jq -r '.pull_request.merged_by.login // empty' "$PAYLOAD_PATH")"
merged_at="$(jq -r '.pull_request.merged_at // empty' "$PAYLOAD_PATH")"

cat <<OUT
webhook_valid=true
repository=$repo
pr_number=$pr_number
pr_url=$pr_url
contributor=$contributor
merged_by=$merger
merged_at=$merged_at
payout_trigger=eligible
OUT
