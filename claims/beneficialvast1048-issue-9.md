# UBounty Issue #9 Contributor Flow Claim

This note documents a contributor-side test of the UBounty demo workflow for issue #9.

## Checklist

- Browsed the available public bounty information on ubounty.ai.
- Identified `ubounty-app/ubounty-demo#9` as the test bounty for validating the contributor flow.
- Submitted this pull request from a fork so the GitHub webhook and merge-detection path can be tested.
- Provided a Base wallet address for USDC payout after merge.

## Base Wallet for USDC Payout

`0xCef1aA2C1170b16b19A7d6B603a6A130657982b8`

## Experience Notes

The contributor path is clear because the bounty issue states the expected steps directly: find a test bounty, submit a pull request, provide a Base wallet, and confirm payment after merge. The public documentation makes the settlement model easy to understand: merged pull request, creator allocation, then USDC on Base to the developer wallet. The main friction point is that the public bounty list can appear sparse from a plain browser fetch, so the GitHub issue itself is currently the most reliable source of task details. I have not received payment yet; this PR is the test artifact needed before merge and payout verification.
