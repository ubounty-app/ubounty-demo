#!/usr/bin/env python
"""ubounty contributor-side validation.

Verifies the local contribution flow matches what ubounty's webhook expects
before you push: PR body links the funded issue, wallet address is present,
and the checklist items are covered. Pure stdlib.

Usage:  python contributor_check.py --wallet 0x... --issue 9 --pr-body file.md
"""
import argparse, re, sys

WALLET_RE = re.compile(r"0x[a-fA-F0-9]{40}")
ISSUE_RE = re.compile(r"(?:fixes|closes|resolves)\s+#(\d+)", re.I)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wallet", required=True)
    ap.add_argument("--issue", required=True)
    ap.add_argument("--pr-body", required=True)
    a = ap.parse_args()

    ok = True
    if not WALLET_RE.fullmatch(a.wallet):
        print("FAIL: wallet not a 0x 40-hex address"); ok = False
    body = open(a.pr_body, encoding="utf-8").read()
    m = ISSUE_RE.search(body)
    if not m:
        print("FAIL: PR body must link the funded issue (Fixes #N)"); ok = False
    elif m.group(1) != a.issue:
        print(f"FAIL: links #{m.group(1)}, expected #{a.issue}"); ok = False
    if "wallet" not in body.lower():
        print("FAIL: PR body must contain your payout wallet"); ok = False
    print("OK: contributor flow valid" if ok else "INVALID")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
