# OPP-013 - Small trades/home-service shops: per-seat price creep on Jobber/Housecall Pro plus weak data export blocks switching

- **Status:** signal
- **Score:** unscored (ranker) - **Gates:** not assessed
- **Created:** 2026-11-26 - **Last updated:** 2026-11-26 - **Source agent(s):** market-scout (angle: software complaints)

## Who & what pain
Buyer: owners of 2-10 tech home-service shops (HVAC, cleaning, landscaping, plumbing) in the US. Pain: per-seat pricing escalates (Jobber $39/mo 1 user to $169+ teams; Housecall Pro $59 solo to $299 for up to 8 plus add-ons), and one source says Jobber's documented export covers only the client list, so quotes, jobs, invoices must be saved manually before cancelling. ServiceTitan reportedly auto-renews 12-month terms with early termination fees of $5K-$20K (BBB-cited by a comparison site; unverified). Job: switch to a cheaper/flat-price tool without losing history.

## Evidence (always link; never invent)
| Date | Source | Type | Quote or datapoint | Link |
|------|--------|------|--------------------|------|
| 2026 (undated) | Hackceleration switch guide | pain/pricing | "Jobber only offers a documented export for your client list. Your quotes, jobs and invoices need to be saved by hand before you cancel." Also says ~1 in 5 reviews on a large review site are 1-star citing price increases, upsells, support (site unnamed; unverified) | https://hackceleration.com/labs/switch/jobber |
| 2026-05 | Host Merchant Services TCO piece | pricing | Cost comparison for small HVAC shops | https://hostmerchantservices.com/2026/05/total-cost-of-ownership/ |
| unverified | Trustpilot Jobber 143 reviews / Housecall Pro 573 reviews | pain | Pages exist; 1-star themes not read | https://uk.trustpilot.com/review/getjobber.com?page=6 ; https://ca.trustpilot.com/review/housecallpro.com |
| unverified | Competitor blogs (tofu.com, Workiz, Service Fusion) | demand | Many "Jobber/Housecall alternatives" pages, flat-price "unlimited users" pitch | https://tofu.com/blog/housecall-pro-alternatives |
| unverified | Capterra Jobber reviews | pain | Multi-page reviews exist; not read | https://capterra.com/p/127994/Jobber/reviews/?page=2 |

All competitor- or aggregator-authored; real owner quotes not captured. WebFetch blocked for hackceleration.com.

## Demand signals
Heavy SEO competition for "Jobber alternatives" (Housecall Pro, ServiceTitan, Workiz, Tofu all publish) signals buyers actively switching and vendors paying to capture them.

## Competitors
| Name | Pricing | Strength | Weakness / gap | Link |
|------|---------|----------|----------------|------|
| Jobber | $39-169+/mo | Market leader small shops | per-seat, limited export | https://www.getjobber.com |
| Housecall Pro | $59-299/mo | Features | add-ons | https://www.housecallpro.com |
| Service Fusion | flat unlimited users (claim) | price | - | - |
| ServiceTitan | quote, annual | enterprise | termination fees (unverified) | - |

## Business model candidates
Concierge "switching service": export data (CSV/API/scraping with user's login consent), clean it with AI, import into destination tool; $300-800 one-time, upsell to ongoing admin (invoicing follow-up). Partner/affiliate with the flat-price vendors. Risk: vendor ToS around scraping.

## Unit economics (assumptions)
$400 per migration, 3 hrs each; 12/month = $4.8k. Not recurring; needs recurring upsell.

## Scorecard
Not scored.

## Risks & red-team notes
One-time revenue; vendors may improve export; evidence is mostly competitor SEO content; may be a vitamin not painkiller; platform dependency on exporting from closed tools.

## Cheapest next experiment
Read 20 recent 1-star Capterra/Trustpilot reviews of Jobber/Housecall and tally how many cite price or lock-in; post offer in r/hvacbusiness-type communities (unverified exact subs). Pass: 3 owners ask for a migration quote.

## Change log
- 2026-11-26: created.
