# OPP-012 - Small MSPs / vCISOs: per-client compliance and audit-evidence tracking still in spreadsheets

- **Status:** signal
- **Score:** unscored (ranker) - **Gates:** not assessed
- **Created:** 2026-11-26 - **Last updated:** 2026-11-26 - **Source agent(s):** market-scout (angle: software complaints)

## Who & what pain
Buyer: small MSPs (1-10 staff) and fractional vCISOs selling "compliance as a service" (CMMC, HIPAA, SOC 2-lite, cyber-insurance questionnaires) to SMB clients. Vanta/Drata price by headcount and are aimed at the company being audited, not at a reseller with 20 tiny clients. Today: spreadsheets, OneNote, Word, calendar reminders. Job: gather evidence, build audit timelines, answer questionnaires, track renewals per client.

## Evidence (always link; never invent)
| Date | Source | Type | Quote or datapoint | Link |
|------|--------|------|--------------------|------|
| unverified | r/sysadmin mirror post "For compliance/audit people: how do you actually build evidence timelines?" | pain | Asks if there is "a less painful way ... or if manual timeline hell is just the cost of doing business" (quote as shown in search summary) | https://t.me/s/r_systemadmin/38080 |
| unverified | Same mirror: alert before API key expires; "spreadsheet or calendar reminders" | pain | Adjacent expiry-tracking ask | https://t.me/s/r_systemadmin/38575 (listing nearby; exact post unverified) |
| 2026 (undated) | ScalePad blog | pain (vendor) | Many MSPs "still rely on spreadsheets and disconnected tools to track client compliance" (paraphrase) | https://www.scalepad.com/blog/compliance-blind-spots-are-costing-you-heres-how-to-fix-that |
| 2026-05 | Cynomi blog | pain (vendor) | Spreadsheets break down as client count grows | https://cynomi.com/blog/when-your-security-practice-outgrows-spreadsheets/ |
| unverified | Secureframe survey of 160+ small businesses | pain | Manual audit/compliance work top challenge for 32% | https://secureframe.com/blog/compliance-outsourcing |
| unverified | ChannelE2E | demand | 3 of 4 MSP respondents see compliance as "high growth"; 86% interested in compliance-as-a-service | https://www.channele2e.com/news/using-spreadsheets-to-track-customer-compliance-theres-a-better-way |
| unverified | vCISO Lite on G2 | pricing | Plans from $299/mo (vendor-supplied) | https://www.g2.com/products/vciso-lite/reviews |

All evidence is vendor-authored or snippet-level; real user complaints not yet confirmed. WebFetch blocked for t.me/g2.

## Demand signals
Vendors (Cynomi, ScalePad ControlMap, Kaseya Compliance Manager, Vanta MSP partner program, Secureframe) all target this buyer, so budgets exist. Cyber-insurance and CMMC deadlines push SMBs to buy.

## Competitors
| Name | Pricing | Strength | Weakness / gap | Link |
|------|---------|----------|----------------|------|
| Cynomi | quote (unverified) | vCISO platform | Costs for tiny MSPs unknown | https://cynomi.com |
| ScalePad ControlMap | unverified | MSP-native | Pricing unclear | https://www.scalepad.com |
| Vanta (MSP) | headcount-based | Brand | Not per-client friendly (reseller claim) | https://www.vanta.com/legal/msp-terms |
| vCISO Lite | from $299/mo | Cheap | Vendor claim | https://www.g2.com/products/vciso-lite/reviews |

## Business model candidates
Done-for-you evidence packs / security questionnaire answering for MSP clients (white label), $200-500 per client per month or per questionnaire. AI drafts from client docs. Outbound to MSPs via Reddit r/msp, Discords, ChannelCon lists.

## Unit economics (assumptions)
$300/client x 17 = $5k MRR; delivery 3-4 hrs/client/month.

## Scorecard
Not scored.

## Risks & red-team notes
Crowded with funded vendors; trust/liability for compliance claims; founder has no security domain edge; evidence is vendor-authored so real pain unproven.

## Cheapest next experiment
Search r/msp for questionnaire/compliance-tracking complaints and capture 5 real quotes; offer 5 MSPs one free security-questionnaire completion. Pass: 2 send real client questionnaires.

## Change log
- 2026-11-26: created.
