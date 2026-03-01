#!/usr/bin/env bash
set -euo pipefail

required_files=(
  "docs/issue13-e2e-video-script.md"
  ".github/ISSUE_TEMPLATE/ubounty-e2e-video-demo.yml"
)

for file in "${required_files[@]}"; do
  if [[ ! -f "$file" ]]; then
    echo "Missing required file: $file"
    exit 1
  fi
done

grep -q "Shot 1" docs/issue13-e2e-video-script.md
grep -q "Shot 5" docs/issue13-e2e-video-script.md
grep -q "15–30 seconds" docs/issue13-e2e-video-script.md
grep -q "Fixes #" docs/issue13-e2e-video-script.md

grep -q "Validation checklist" .github/ISSUE_TEMPLATE/ubounty-e2e-video-demo.yml
grep -q "Base wallet for payout" .github/ISSUE_TEMPLATE/ubounty-e2e-video-demo.yml

echo "Issue #13 deliverables validated successfully."
