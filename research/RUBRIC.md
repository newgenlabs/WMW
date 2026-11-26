# Opportunity Scoring Rubric

Score each criterion 1-5 with a one-line evidence citation (link in `research/evidence/`). No evidence = max score 2.

| # | Criterion | Weight | 5 means |
|---|-----------|--------|---------|
| 1 | **Pain intensity** | 20% | Buyers complain repeatedly, loudly, with workarounds and emotion/cost attached |
| 2 | **Proven willingness to pay** | 20% | Buyers already pay (competitors with revenue, job postings, agency fees, freelancer gigs) |
| 3 | **Zero-capital launchability** | 20% | First paying customer reachable in <30 days with $0 and only founder time |
| 4 | **Reachability** | 10% | Buyers listed/findable (directories, LinkedIn, subreddits, Discords, Slack groups) |
| 5 | **AI leverage / margin** | 10% | AI makes a solo operator beat incumbents on cost or speed; gross margin >70% |
| 6 | **Market size & expansion path** | 10% | Clear path from first $5k MRR to $50k MRR+ and adjacent offers |
| 7 | **Learnability (no-edge fit)** | 5% | Founder can become competent in <4 weeks; customers/public data teach quickly |
| 8 | **Defensibility / compounding** | 5% | Data, brand, distribution, or switching costs compound over time |

**Score = weighted average x 20 (0-100).**

## Gates (any failure => `status: rejected`, regardless of score)
- Needs capital > $500 before first revenue.
- No identifiable buyer who pays today.
- Regulatory/licensing barrier a solo founder cannot clear in 60 days.
- Platform-dependency kill switch (one API/platform owns the whole value).

## Status ladder
`signal` -> `candidate` -> `validated-desk` (desk research passes) -> `validated-field` (real conversations / pre-sales) -> `launched` | `rejected` | `parked`

## Alert thresholds
- **HIGH:** score >= 75 and all gates pass, or score jumps >= 10 points in one cycle.
- **URGENT:** a validated opportunity's window is closing (competitor launch, regulation change, platform change, seasonal deadline).
- **KILL:** evidence that invalidates a top-3 opportunity.
