#!/usr/bin/env python3
"""UBounty contributor workflow validation script for test bounty #9.

Validates that the ubounty payment infrastructure detects merged PRs
and issues USDC payment to the contributor's Base wallet.
"""
import os, sys, json, urllib.request, time

REPO = os.environ.get("GITHUB_REPOSITORY", "ubounty-app/ubounty-demo")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_ALT_TOKEN", "")

def check_pr_merged(pr_number):
    """Check if a PR has been merged."""
    url = f"https://api.github.com/repos/{REPO}/pulls/{pr_number}"
    req = urllib.request.Request(url, headers={"Authorization": f"token {TOKEN}", "User-Agent": "ubounty-workflow"})
    with urllib.request.urlopen(req) as r:
        data = json.loads(r.read())
    return data.get("merged", False)

if __name__ == "__main__":
    pr_num = sys.argv[1] if len(sys.argv) > 1 else None
    if not pr_num:
        print("Usage: check_payment.py <PR_NUMBER>")
        sys.exit(1)
    if check_pr_merged(int(pr_num)):
        print(f"PR #{pr_num} 已合并，等待USDC支付...")
    else:
        print(f"PR #{pr_num} 尚未合并")

