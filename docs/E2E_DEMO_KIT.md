# UBounty E2E Demo Kit

This is a complete recording pack for showing the UBounty lifecycle end to end:

1. creator funds a bounty with x402
2. contributor submits and merges a PR
3. maintainer allocates the reward
4. contributor receives USDC on Base

The goal is to remove improvisation. A maintainer or contributor should be able to follow this file shot by shot and end with a clean demo.

## Recording target

- Length: `3-5 minutes`
- Aspect: `16:9`
- Resolution: `1440p` or `1080p`
- Cursor: visible
- Browser zoom: `110%-125%`

## Before you record

- Pick the GitHub issue URL you will fund
- Make sure the bounty is visible on UBounty
- Prepare a contributor PR that includes `Fixes #<issue>`
- Prepare a Base wallet that can receive USDC
- Close unrelated tabs and mute notifications

## Storyboard

### Scene 1: Intro

Show:
- UBounty homepage or bounty page
- GitHub issue side by side if possible

Say:
- "This demo shows the full UBounty flow: fund, merge, allocate, and pay out."

On-screen caption:
- `fund -> merge -> allocate -> payout`

### Scene 2: Create and fund the bounty

Show:
- issue URL pasted into the create flow
- AI analysis
- price input
- x402 payment modal
- successful funding state

Say:
- "The creator pastes a public GitHub issue, gets an AI estimate, and funds it with USDC on Base."

Capture checklist:
- bounty amount visible
- wallet address partially visible
- `Base` network visible
- successful transaction or confirmation screen visible

On-screen caption:
- `x402 funding on Base`

### Scene 3: Contributor opens the PR

Show:
- fork or branch
- pull request page
- `Fixes #<issue>` in the PR description

Say:
- "The contributor submits a PR that explicitly links back to the funded issue, so UBounty can track it."

Capture checklist:
- PR title visible
- issue reference visible
- branch visible

On-screen caption:
- `linked PR for bounty tracking`

### Scene 4: Merge detection

Show:
- merged PR state on GitHub
- UBounty creator view or bounty page reflecting the merged PR

Say:
- "Once merged, the GitHub hook should surface the contributor in the allocation UI."

Capture checklist:
- merged badge visible
- contributor identity visible
- allocation interface visible

On-screen caption:
- `GitHub webhook detects merge`

### Scene 5: Allocation

Show:
- maintainer selecting payout percentage
- confirmation action

Say:
- "The maintainer can allocate 100 percent to one contributor, or split rewards across multiple merged PRs."

Capture checklist:
- contributor name visible
- allocation percentage visible
- confirmation step visible

On-screen caption:
- `reward allocation`

### Scene 6: Contributor wallet setup

Show:
- contributor opens settings
- Base wallet field
- saved wallet state

Say:
- "The contributor saves a Base-compatible wallet for settlement."

Capture checklist:
- wallet value partially visible
- successful save state visible

On-screen caption:
- `Base wallet saved`

### Scene 7: Payout confirmation

Show:
- payout success state
- transaction hash or BaseScan
- wallet balance update if available

Say:
- "Once approved, settlement should land to the contributor wallet on Base."

Capture checklist:
- transaction hash visible
- payout status visible

On-screen caption:
- `USDC payout confirmed`

## Short narration script

Use this if you want a compact, single-take voiceover.

```text
This is the UBounty end-to-end flow.
First, a maintainer funds a GitHub issue with x402 on Base.
Next, a contributor submits a PR linked to the issue with Fixes syntax.
After the PR is merged, UBounty detects it and surfaces the contributor for reward allocation.
The maintainer confirms the split, the contributor saves a Base wallet, and the payout is settled in USDC.
```

## Caption pack

Use these captions directly in the editor:

```text
funded on Base
PR linked to issue
merge detected
allocation confirmed
wallet connected
USDC payout sent
```

## Final verification checklist

- [ ] Issue URL is visible at least once
- [ ] x402 funding step is visible
- [ ] Base network is visible
- [ ] PR contains `Fixes #...`
- [ ] Merged state is visible
- [ ] Allocation UI is visible
- [ ] Contributor wallet settings are visible
- [ ] Payout confirmation or tx hash is visible

## Common failure points

- PR is missing the issue reference, so tracking is ambiguous
- contributor wallet is not Base-compatible
- funding transaction is shown, but allocation confirmation is omitted
- payout is claimed verbally, but no transaction or status evidence is shown

## Minimal deliverables

If you do not want a polished video yet, ship this minimum package:

- one screen recording
- one transaction hash
- one merged PR link
- one payout proof screenshot

That is enough to validate the lifecycle even before editing a public marketing video.
