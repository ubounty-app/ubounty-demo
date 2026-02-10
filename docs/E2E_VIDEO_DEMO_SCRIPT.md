# UBounty E2E Video Demo Script (Contributor View)

This document is a **step-by-step script** to record a short end-to-end demo video that proves:
1) x402 payment flow works (creator funds a bounty)
2) GitHub webhook detects merged PRs
3) payout can be allocated and settled to the contributor wallet

It is intentionally written so a maintainer can follow it **without improvising**.

## Target length
- **3–5 minutes** total

## What to show (checklist)
- [ ] Create bounty from a GitHub issue URL
- [ ] Run x402 payment and show transaction confirmation
- [ ] Submit PR (show `Fixes #<issue>` in description)
- [ ] Merge PR (show merge commit in GitHub)
- [ ] Show bounty creator allocation screen
- [ ] Show developer wallet settings saved
- [ ] Show payout received (USDC on Base)

## Pre-req
- A demo repo + issue to fund (can use this repo or any public repo)
- A contributor GitHub account
- A Base wallet address that can receive USDC

## Suggested video structure

### 0) Intro (10s)
- “This is an E2E UBounty demo: fund bounty → PR merge → allocation → payout.”

### 1) Create bounty (45–60s)
1. Open https://ubounty.ai and click **Create Bounty**
2. Paste GitHub issue URL
3. Click **AI Analyze**
4. Set bounty amount (e.g. $10 USDC)
5. Click **Fund & Create**

**Narration:** “We’re funding a bounty for this issue. UBounty will post a bot comment and list it publicly.”

### 2) x402 payment (30–45s)
1. Show x402 modal
2. Click **Pay now**
3. Approve in wallet
4. Wait for success

**Narration:** “Funds are locked in escrow on Base. The bounty is now live.”

### 3) Contributor PR (45–60s)
1. In GitHub: fork → branch → commit
2. Open PR and include `Fixes #<issue>`
3. Wait for checks (if any)

**Narration:** “This links the PR to the issue so UBounty can associate it.”

### 4) Merge + webhook detection (20–40s)
1. Merge PR
2. Refresh UBounty bounty page / creator view
3. Show the merged PR appears in the allocation UI

**Narration:** “This confirms the GitHub webhook + merge detection works.”

### 5) Allocation + payout (60–90s)
1. Creator allocates % to contributor (100% if single PR)
2. Contributor opens https://ubounty.ai/settings
3. Contributor pastes Base wallet address and saves
4. Show payout tx hash / wallet balance update

**Narration:** “Settlement should land in seconds once approved.”

### 6) Outro (10s)
- Summarize what was verified
- Mention any friction points (if any)

## Notes / common pitfalls
- Make sure the PR description includes `Fixes #...` or another explicit reference.
- Use a **fresh Base wallet address** for the demo.
- If payout doesn’t arrive, show:
  - allocation confirmation step
  - settings saved
  - tx hash / status

