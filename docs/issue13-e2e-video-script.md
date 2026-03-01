# Issue #13 — E2E Video Demo Script (15–30s)

This script is designed so anyone can record a clean end-to-end bounty flow in under 30 seconds.

## Goal
Show this complete flow:
1. Bounty creation with x402 funding prompt
2. Payment confirmation / funded state
3. GitHub PR merge hook trigger context
4. Creator allocation screen
5. Developer wallet setup for payout

## Recommended Recording Setup
- Resolution: 1280x720 or 1920x1080
- Frame rate: 30fps
- Length: 15–30 seconds
- Cursor highlight: ON

## Shot List + Voiceover

### Shot 1 (0s–5s): Create Bounty
- Open `ubounty.ai/create`
- Paste issue URL and show AI analysis/funding amount
- Keep this line visible: **Fund & Create Bounty**

Voiceover:
> "Start by selecting a GitHub issue, reviewing AI pricing, and funding it in USDC."

### Shot 2 (5s–10s): x402 Payment Prompt
- Show x402 modal (wallet, amount, Base network)
- Click **Pay now**

Voiceover:
> "The x402 flow opens directly and confirms payment on Base in a few seconds."

### Shot 3 (10s–16s): GitHub Hook Context
- Show the GitHub issue with UBounty funded comment
- Briefly switch to merged PR view with `Fixes #...` in PR description

Voiceover:
> "After merge, UBounty detects the linked PR automatically through GitHub hooks."

### Shot 4 (16s–22s): Payment Allocation
- Show allocation decision UI and assign 100%
- Confirm payment decision

Voiceover:
> "The bounty creator allocates payout across merged contributors with one click."

### Shot 5 (22s–28s): Developer Wallet + Payout
- Show settings wallet field (`0x...`) and save action
- End with payout confirmation state

Voiceover:
> "Developers connect a Base wallet once and receive USDC instantly when approved."

## Acceptance Checklist
- [ ] Video includes all 5 shots above
- [ ] PR and issue linkage is visible (`Fixes #13` or equivalent)
- [ ] x402 payment modal is shown clearly
- [ ] Allocation decision is shown clearly
- [ ] Wallet setup is shown clearly
- [ ] Output duration is 15–30 seconds

## Suggested Output Files
- `examples/video/issue13-e2e-demo.mp4`
- `examples/video/issue13-e2e-demo-caption.txt`

## Notes
- You can blur wallet addresses if needed.
- If using static screenshots instead of full live capture for any segment, add a caption explaining what action happened.
