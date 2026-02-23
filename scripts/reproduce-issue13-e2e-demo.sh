#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
PAYLOAD_PATH="${1:-$REPO_ROOT/examples/webhooks/merged-pr-event.json}"
VIDEO_PATH="$REPO_ROOT/examples/video/issue13-e2e-demo.mp4"

echo "step_1=verify_merged_pr_webhook"
"$REPO_ROOT/scripts/verify-merged-pr-webhook.sh" "$PAYLOAD_PATH"

echo
echo "step_2=run_webhook_verifier_tests"
"$REPO_ROOT/scripts/test-verify-merged-pr-webhook.sh"

echo
echo "step_3=watch_demo_video"
if [ -f "$VIDEO_PATH" ]; then
  echo "$VIDEO_PATH"
else
  echo "missing demo video: $VIDEO_PATH" >&2
  exit 1
fi
