# UBounty x402 + GitHub Hook E2E Demo Kit

This document is a ready-to-record script and operator checklist for issue #13.
It shows the full UBounty lifecycle: create a bounty, fund it with x402 on Base,
link a GitHub pull request, detect the merge through the GitHub hook, and release
USDC to the developer wallet.

## 15-30 Second Video Script

Use a 1920x1080 browser recording and keep each step short.

Ready-to-review walkthrough asset: [issue-13-x402-github-hook-demo.gif](assets/issue-13-x402-github-hook-demo.gif).
It uses the repository's existing UBounty screenshots and runs as a 16-second
loop for maintainers who want a quick visual check before recording a narrated
browser video.

| Time | Screen | Narration |
|---:|---|---|
| 0-4s | UBounty create page | "Paste a public GitHub issue URL and let UBounty analyze the bounty." |
| 4-8s | Bounty amount and x402 modal | "Set the USDC amount, then fund the bounty with an x402 Base payment." |
| 8-12s | GitHub issue bounty comment | "UBounty verifies funding and posts the funded bounty instructions on GitHub." |
| 12-17s | Pull request description | "The contributor opens a PR with `Fixes #13` so the GitHub hook can link it." |
| 17-22s | Merged PR / UBounty decision screen | "After merge, the bounty creator allocates the payout to the merged PR." |
| 22-27s | Developer wallet settings | "The developer saves a Base wallet address and receives USDC after approval." |

To regenerate the GIF from the source screenshots:

```bash
convert -delay 400 -loop 0 \
  01.create-bounty.png \
  02.x402payment.png \
  03.making-payment-decision.png \
  04.dev-Wallet-setting.png \
  -resize 960x -layers Optimize \
  docs/assets/issue-13-x402-github-hook-demo.gif
```

## GitHub Issue Template

```markdown
## Bounty Goal

Create a small change that validates UBounty's x402-funded GitHub bounty flow.

## Requirements

- Submit a pull request that resolves this issue.
- Include `Fixes #<issue-number>` in the PR body so UBounty can detect the link.
- Keep the change reviewable and self-contained.
- After merge, save a Base wallet address in UBounty settings for USDC payout.

## Acceptance Criteria

- The PR is merged by the maintainer.
- UBounty detects the merge through the GitHub hook.
- The bounty creator allocates the payout to the merged PR.
- The developer receives USDC on Base and posts a short settlement note.
```

## Pull Request Template

```markdown
Fixes #13

## Summary

- Adds the requested x402 + GitHub hook demo artifact.
- Documents the funded-bounty, linked-PR, merge-detection, and payout steps.
- Includes a short recording script that can be used for a 15-30 second video.

## Payout

Base wallet for USDC payout: `0x1f0130669ca6fd02e025a984cc038f139df19a2f`

## Verification

- Reviewed against the issue #13 acceptance criteria.
- Confirmed the PR body includes `Fixes #13` for UBounty merge detection.
```

## Hook Event Checklist

The GitHub hook should only release a bounty candidate after these events line up:

1. A funded UBounty exists for the GitHub issue.
2. The pull request body contains `Fixes #13`, `Closes #13`, or `Resolves #13`.
3. GitHub sends a `pull_request.closed` webhook with `merged: true`.
4. The merged PR belongs to the same repository and base branch as the funded issue.
5. UBounty surfaces the merged PR on the allocation screen.
6. The creator allocates the payout or the auto-split timeout is reached.
7. The developer has a valid Base `0x...` wallet saved.
8. The settlement transaction sends USDC on Base to the saved wallet.

## Example Webhook Payload Fields

The hook implementation does not need the full GitHub payload for the demo. These
fields are enough to explain the integration boundary:

```json
{
  "action": "closed",
  "pull_request": {
    "merged": true,
    "number": 123,
    "html_url": "https://github.com/ubounty-app/ubounty-demo/pull/123",
    "body": "Fixes #13",
    "user": { "login": "contributor" },
    "base": {
      "repo": { "full_name": "ubounty-app/ubounty-demo" },
      "ref": "main"
    }
  }
}
```

## Settlement UX Notes

- The most important contributor instruction is the `Fixes #13` PR-body link.
- The wallet step should clearly state Base Mainnet and USDC before saving.
- If the creator does not allocate immediately, the UI should show the auto-split
  timing so contributors know when payout can still happen.
- After payment, the issue or PR thread should include the BaseScan transaction so
  future contributors can verify the end-to-end path.
