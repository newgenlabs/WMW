# OPP-021 - Small-business WCAG website audit + remediation sprint (technical services only; never legal response or advice)

> Renamed 2026-11-26 (Business Model Designer). Original framing was "ADA demand-letter response + proof-of-fix package"; that framing fails the regulatory gate (NY Judiciary Law 478, see UPL flag). Filename kept so existing references in scout-log.md and OPP-023 do not break.

- **Status:** validated-desk (conditional: moderate demand; money evidence is vendor-sourced and low-quality; must be scoped as technical remediation only, not legal response; see UPL flag)
- **Score:** unscored (ranker) - **Gates:** not yet assessed (note: offering must NOT be legal advice; partner/refer to attorney)
- **Created:** 2026-11-26 - **Last updated:** 2026-11-26 - **Source agent(s):** market-scout (tailwinds angle)

## Who & what pain
Buyer: owner/manager of a small e-commerce or local-service business (Shopify/WordPress/Wix site, <50 staff) that received an ADA Title III website demand letter or fears one. Job: get the site to a defensible WCAG 2.1/2.2 AA state quickly and produce documented evidence of remediation (which, per commentary below, tends to shape settlements). Today: overlay widgets (disputed), agencies, or a lawyer + settlement. Cost: settlements reported at roughly $5k-$25k plus remediation (vendor/trade-press estimates, not court data).

## Evidence (always link; never invent)
| Date | Source | Type | Quote or datapoint | Link |
|------|--------|------|--------------------|------|
| 2026-10-15 | KRDO/Stacker | demand | Headline: "Website accessibility lawsuits are rising, and smaller businesses are frequent targets" (body not fetched; fetch blocked) | https://krdo.com/news/2026/10/15/website-accessibility-lawsuits-are-rising-and-smaller-businesses-are-frequent-targets/ |
| 2026-03 | Seyfarth ADA Title III blog | pain | Seyfarth count: 3,117 federal website-accessibility suits in 2025 (+27% vs 2024); per search summary, not read directly | https://www.adatitleiii.com/2026/03/federal-court-website-accessibility-lawsuit-filings-bounce-back-in-2025/ |
| 2026 (mid-year) | Seyfarth mid-year via search summary | pain | 5,006 federal Title III suits (all types) in H1 2026; UsableNet projects ~6,176 for 2026 incl. state. Unverified: not read at source | (via WebSearch results, 2026-11-26; see Seyfarth/UsableNet) |
| 2026-11-26 | Search summary of multiple sources | pain | New York leads in filings; ~8 in 10 website suits reportedly filed in state courts (secondary; unverified) | https://stacker.com/stories/small-business/website-accessibility-lawsuits-are-rising-and-smaller-businesses-are |
| 2025-04 | FTC | competitor | FTC finalized order requiring accessiBe to pay $1M over misleading claims its AI tool made sites WCAG compliant | https://ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million |
| n.d. | accessible.org | pricing | "ADA website lawsuits settlement amounts usually range between $5,000 and $20,000" (vendor estimate) | https://accessible.org/ada-website-compliance-lawsuit-settlement-amounts/ |
| n.d. | Moneywise/AOL | pain | Florida flower shop paid >$7k legal fees+settlement (secondary) | https://moneywise.com/news/florida-flower-shop-owner-pays-7k-to-settle-web-accessibility-lawsuit |

## Demand validation (Demand Validator, 2026-11-26)
Evidence quality legend: P = primary, S = secondary/journalistic, V = vendor marketing (biased), U = unverified. All data below came from WebSearch result summaries; WebFetch was blocked, so no page was read in full.

**DEMAND: moderate** (pain/volume strong, but willingness-to-pay for a *non-lawyer remediation package* is only vendor-sourced and price-compressed). Most decisive datapoint: Seyfarth count of 3,117 federal website suits in 2025 (+27% y/y; NY federal courts busiest at 1,021 Title III suits) (S, search summary, 2026-03), versus Fiverr/Upwork Shopify audit+fix gigs listed at only ~$200-$400 (V/U, 2026-11-26), which caps the $1,000 price assumption.

### 1. Search demand
- No Semrush/keyword data pulled (not attempted; Semrush connector exists but was not queried this pass - TODO). Demand proxy is the volume of vendor content ranking for "ADA website demand letter" (accessiBe, BOIA, AudioEye, Acquia, accessibility.com all have dedicated pages; V). Direction: filings up. UsableNet projects ~6,176 web/app suits in 2026, ~20% above 2025 (V, secondary, 2026). 5,006 federal Title III filings H1 2026, +9% vs 4,575 H1 2025 (Clym, secondary citing Seyfarth; U).
- Caveat on NY: federal NY website filings are down ~39% from the 2022 peak as judges tightened standing; plaintiff firms moved to NY state court, roughly 165-269 NY state suits/month in 2025 (S, search summary; not directly comparable). Mizrahi Kroub reported at 3,000+ federal suits plus hundreds in NY state court (S). Barclay Damon alerts track tester plaintiffs (104 suits early 2026, per their court-record count) (S). Net: NY volume is real but court venue is shifting, which makes it harder to measure.

### 2. Community size and activity
- NOT established. Searches for Reddit/forum threads returned none. No subreddit member counts captured. Pain recurrence is inferred from filing volume only. Gap: need r/shopify, r/smallbusiness, r/webdev, Shopify Community threads for "ADA demand letter" with quotes and dates.
- Repeat-defendant signal (pain recurs): 1,427 suits in 2025 against companies already hit by a prior ADA web claim; ~46% of federal cases are repeat defendants (secondary summary of UsableNet; U). Also anecdote of a store owner re-sued after hiring ADA coders (S/news summary). Implication: one-time fixes don't confer immunity, so a "proof-of-fix" product has a limit, but monitoring has a repeat-need argument.

### 3. Money evidence
| Source | Datapoint | Quality |
|---|---|---|
| accessible.org pricing (2026) | Audits mostly $1,250-$2,750; manual WCAG 2.1 AA small-site audit $1,500-$4,000; ACR/VPAT $350 (WCAG edition); fix validation $195/hr; per page $100-$250 primary pages. States Shopify-owner quotes usually under $2,500 | V |
| BOIA / accessibility.works / webability guides (2026) | Manual audit small site $2,500-$7,000; freelance specialists $100-$200/hr; initial remediation $2,000-$10,000 for <50 pages | V (mutually inconsistent) |
| Fiverr / Upwork Shopify accessibility gigs (2026-11-26) | Audit-only ~$50-$100; audit+fix ~$200-$400 over 1-2 weeks; several sellers offer free 1-page assessments | V/U, individual listings, not benchmarks |
| Settlement/defense cost anecdotes | Kramer Knives: $16k legal fees + $3k site changes, $20k settlement demand; FL flower shop >$7k; vendor range $5k-$20k | S (news) / V |
| FTC v accessiBe (2025-04) | $1M order; proves overlay buyers exist at scale but that credibility is damaged | P (already in table above) |
Read: buyers do pay, but the market bifurcates into $50-$400 gig fixes and $1.5k-$10k expert audits. A $500-$2,000 mid-tier is plausible but not confirmed. Real spend sits with the defense lawyer, who controls the engagement (see counter-evidence).

### 4. Buyer reachability
- Defendants who got letters are private; no list. Proxy lists: Shopify/WooCommerce/Wix store directories and builtwith-style lists, NY business license/Chamber lists, Google Maps (all free/manual; list-building feasible, not verified here). Free scanners (axe, WAVE) let you pre-qualify. Apollo/G2 were not queried.
- Second channel: NY ADA-defense attorneys (identifiable via firm sites, state bar directory) as referral source. Not tested; unproven that they outsource remediation to a solo.
- Public court dockets/filings (NY federal PACER; state NYSCEF) name defendants right after suit, a possible lead source, but contacting just-sued defendants raises ethics/optics and solicitation concerns; check before using. (Reasoned, not sourced.)
- Cold email "your site has WCAG issues" is realistic; but it mimics the demand-letter tester playbook and may land as spam or threat. Reply-rate unknown.

### 5. Counter-evidence
- Price compression: $200-$400 Fiverr audit+fix gigs (V/U).
- Lawyer is gatekeeper: nearly every guide (accessiBe, BOIA, Acquia, accessibility.com, NFIB) says first step is consult an ADA attorney and not to respond/admit liability yourself. A non-lawyer "response" product is contrary to that advice; the addressable piece is only the technical remediation after counsel engages.
- Remediation does not end the matter: plaintiffs may still collect fees; prior settlements do not prevent new suits (UsableNet webinar description, V). A "proof-of-fix" package may not change a settlement demand priced below defense cost (defense-lawyer claim, S).
- Defendants often settle quickly for a fixed sum because defense costs more (S); the money flows to lawyers, not remediators.
- Standing dismissals in SDNY ("courts are done messing around", Button Down newsletter, S) reduce the urgency in some cases.
- Overlay/AI scanning incumbents (accessiBe, AudioEye, UsableNet, accessible.org) market directly to this buyer with an ad budget the founder lacks.
- No evidence found of buyers complaining loudly in public forums (not found, not same as absent).

### Unauthorized practice of law (UPL) flag - NY, no license
- NY Judiciary Law 478 bars non-admitted persons from practicing law; courts read this to include legal advice and drafting legal documents; AG may sue under 476-a; unlicensed parties may be unable to recover fees; reports go to the DA (nycourts.gov guidance, Justia/nysenate statutes, Doggart v Praeger 2025; S/P via search, not read in full). This is not legal advice.
- RISK AREAS for this offer: (a) drafting or sending a reply to a demand letter; (b) telling a recipient whether they are liable, whether the claim is meritless, or whether to settle; (c) promising "ADA compliant" or lawsuit immunity (also FTC deceptive-claims risk after accessiBe order); (d) a "proof-of-fix" conformance statement worded as a legal defense; (e) taking referral fees from attorneys (fee-splitting/ethics rules for lawyers, likely problematic for them).
- LOWER-RISK framing: sell technical WCAG audit and code remediation, to the business or its attorney; state in writing "not legal advice, no compliance guarantee"; engage under attorney direction where a letter exists. Have a NY attorney review the scope and contract template before first sale (cost: unverified, likely > $0, conflicts with zero-capital; a free-consult or bar-association referral may work).
- Gate check (rubric "regulatory barrier"): passes only if scoped as technical services. If the offer is repositioned as "demand-letter response", gate FAILS.

### Overlap with OPP-023
OPP-023 not read in detail (not requested). Per caller: adjacent, shares delivery skills (WCAG audit, remediation, scanning tooling, AI-assisted fixes). Overlap is on delivery only; buyers/triggers differ per caller's description. Candidate to bundle skills but validate separately; avoid double-counting the same freelancer-price evidence.

### Draft scores (Demand Validator; criteria 1, 2, 4, 6 only; scale 1-5)
- 1 Pain intensity: 3. Large documented suit volume and $5k-$20k exposure, but no first-hand buyer complaints captured (rubric: evidence-based).
- 2 Willingness to pay: 3. Vendors and freelancers sell this, but evidence is vendor marketing and shows $200-$400 at the low end; the lawyer holds the budget.
- 4 Reachability: 3. Store lists are findable and scannable; letter recipients are private; attorney channel untested.
- 6 Market size/expansion: 3. Thousands of suits a year, monitoring subscription path plausible, but incumbents are well-funded and repeat-defendant churn vs single-fix is unclear.

## Demand signals
Rising filings, active vendor market (AudioEye, accessiBe, UsableNet, Level Access). Reddit/forum quotes NOT yet captured (search returned none) - next step. Seasonal driver: none, steady.

## Competitors
Evidence quality key: **[S]** = read via WebSearch result summary only (WebFetch blocked; no page read in full, no screenshots); **[V]** = vendor self-published claim; **[3P]** = third-party aggregator/review site (may be stale); **[I]** = inference. Nothing below is verified at the primary source. Traffic estimates (SimilarWeb/Semrush) were NOT pulled; not available this pass.

### Direct competitors
| Name | Type | Pricing | Strength | Weakness / gap | Evidence | Link |
|------|------|---------|----------|----------------|----------|------|
| accessiBe | Overlay (+ "managed" tiers) | ~$490/yr entry (up to ~5,000 visits/mo); ~$1,490+/yr next tier; monthly ~$49 [3P, may be stale] | Cheap, 1-click install, brand; G2 4.7 (1,555 reviews) praised for setup/support | FTC $1M order (Apr 2025) for misleading WCAG claims; Trustpilot 3.5 (239, vendor does not invite reviews) with cancellation/support complaints; G2 complaints: price, PDFs/video need manual fixes; overlays do not stop suits | [S][3P] | https://ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million ; https://accessibe.com/pricing |
| AudioEye (Nasdaq: AEYE) | Overlay + scanner + managed remediation | Automated ~$49/mo ($490/yr) [3P]; Managed/Self-managed = custom quote; TechRadar says $59 to $500+/mo by page views | Public co.: FY2025 revenue $40.3M (+15%), ARR $40.0M, ~131k customers (mostly partner/marketplace channel), 84% adj. gross margin [S, from earnings release] | Managed pricing opaque; overlay-adjacent; channel-driven, not hands-on for a single small shop [I] | [S] | https://www.barchart.com/story/news/592487/audioeye-reports-record-fourth-quarter-and-full-year-2025-results ; https://audioeye.com:443/plans-and-pricing |
| UserWay | Overlay + monitoring + "Litigation Support Program" | ~$49/mo small site, up to ~$149-329/mo; annual $490-$3,290; monitoring $990/$4,490/$10,990 per yr (100/500/1,500 pages) [3P, 2026 repackaging] | Cheap, bundled legal-support program (not on monthly plans) | Same overlay credibility problem; support program only on annual [S] | [S][3P] | https://userway.org/pricing ; https://pricingsaas.com/companies/userway/diffs/2026Q2 |
| TestParty | AI code-level remediation (Shopify focus) | "Request pricing"; third-party blog guess $1k-$5k/mo (unconfirmed); free Shopify scan app | $4M seed (Jun 2024, Harlem Capital/Urban Innovation Fund); fixes theme source, ~2-wk turnaround claimed; NYC-based per AlleyWatch/TechCrunch coverage [S] | Pricing aimed above a small shop's budget [I]; only 18 Shopify app reviews | [S][V] | https://techcrunch.com/2024/06/25/testparty-raises-4-million-to-help-create-inclusive-websites ; https://testparty.ai/product/shopify-accessibility |
| Accessible.org (audit specialist) | Manual WCAG audit + VPAT/ACR | Audits typically $1,250-$2,750; simple Shopify $1,250-$2,250 (self-published); per-page $100-$250 | Transparent fixed pricing; speaks to small business explicitly | Audit only: ~100-issue remediation "8-10 weeks" by traditional method; no fix | [S][V] | https://accessible.org/?p=4016067 ; https://accessible.org/pricing/ |
| Equalize Digital | WordPress plugin + audits | Plugin free tier; paid $75/mo (5 sites) / Agency $1,800/yr [3P, mixed dates]; $997 "Micro Audit" (header, footer, homepage) | Pre-seed from Emilia Capital (2023); WP-native credibility | WordPress only; micro-audit is partial scope | [S][V] | https://equalizedigital.com/pricing/ ; https://wptavern.com/equalize-digital-raises-pre-seed-funding-for-expanding-accessibility-checker-plugin-development |
| Shopify "AI fix" apps (AccessFix, AccessiFix AI, Adafix, Axeible etc.) | Low-cost app scanners / alt-text fixers | $9-$49/mo; several free plans | Price floor near zero | Listings show ~0 reviews; fixes limited (alt text, guides), no documented proof-of-fix; quality unproven | [S] | https://apps.shopify.com/accessibility-ai-audit-fix ; https://apps.shopify.com/accessifix-ai |
| Enterprise audit vendors (Level Access, Deque, TPGi, Allyant, BOIA) | Manual audit + demand-letter review services | Not published; Level Access has a "demand letter review" service page | Credibility with defense counsel | Priced/sold for mid-market and enterprise [I]; Accessible.org says SMB quotes from such firms run $5k-$10k [V] | [S][V] | https://www.levelaccess.com/service-description-demand-letter-review ; https://accessible.org/small-business-afford-website-ada-compliant/ |

### Indirect substitutes and do-nothing
| Substitute | Cost signal | Notes | Evidence |
|-----------|------------|-------|----------|
| Freelance/agency audit | $100-$200/hr; small-site audit $1,500-$8,000 across sources | Wide range, all vendor-sourced; remediation is separate and slow | [S][V] https://digitala11y.com/how-much-does-a-web-accessibility-audit-cost ; https://dynomapper.com/?p=5363 |
| Defense/law-firm adjacent | Not found (no flat-fee pricing located). Seyfarth, Barclay Damon publish alerts; defense counsel typically asks the client to bring a vendor audit + remediation timeline | Law firms are a referral channel, not a remediation competitor [I] | [S] https://www.adatitleiii.com ; https://www.barclaydamon.com/alerts |
| Plaintiff-side firms (e.g., Mizrahi Kroub, ~3,000 federal website suits, now shifted to NY state court) | n/a (they are the demand source) | Settlement dynamics set willingness to pay | [S] Barclay Damon alert (link in search results) |
| Shopify's own themes (Dawn/Checkout) | Free | Shopify says merchants are responsible for compliance; Dawn VPAT dated Nov 2021; a Apr 2026 vendor scan flagged Dawn contrast failures (automated, vendor-sourced) | [S] https://shopify.com/accessibility ; https://dev.to/agentkit/we-scanned-10-popular-shopify-themes-for-accessibility-7-passed-465p |
| DIY with free tools (axe, WAVE, WebAIM checklist) | $0 + owner time | Realistic for simple sites, less rigorous | [S] https://dynomapper.com/?p=5363 |
| Do nothing / settle | $5k-$20k settlement (vendor est.) plus own legal fees | Most common default for scared small owners [I] | [V] https://accessible.org/ada-website-compliance-lawsuit-settlement-amounts/ |

### Recurring complaints to exploit (from overlay reviews and commentary)
1. Overlays do not prevent suits: UsableNet quote "119 defendants sued while using a 3rd party widget" (May 2025); TestParty's CourtListener-based tally of 1,000+ (2024) and 1,400+ (2025) overlay-site defendants is secondary and unconfirmed. Links: https://testparty.ai/blog/accessibility-overlay-lawsuits-data ; https://blog.usablenet.com/2025-midyear-accessibility-lawsuit-report-key-legal-trends [S]
2. Subscription/cancellation friction and slow support (Trustpilot accessiBe). [S]
3. Audit-only vendors leave the owner with a PDF of 100 issues and no fix capacity. [V]

## Business model candidates
Designed 2026-11-26. All numbers are ASSUMPTIONS unless a source is cited; funnel rates are deliberately pessimistic (cold reply 1-3%, call-to-close 20-25%). Models considered and dropped: overlay reselling/affiliate (FTC v accessiBe order, ethics); marketplace (no cheap supply side); course/template pack (no trust, $49 checklist can only be a lead magnet); court-docket lead list (solicitation/optics risk, UPL-adjacent; parked); "demand-letter response" in any form (gate fail).

### Guardrails that apply to every model (UPL / FTC)
- Sell only: automated + manual WCAG 2.1/2.2 AA audit, code fixes, retest, monitoring. Never: reply to or draft anything for a demand letter, assess liability or settlement, say "ADA compliant", "lawsuit-proof" or "defensible". Deliverable language: "WCAG 2.1 AA conformance assessment of pages X, dated D; not legal advice; no guarantee against claims."
- If a prospect mentions a letter or suit: "Talk to a NY attorney first. I do the technical work for you or your attorney." Do not cold-contact just-sued defendants from dockets.
- No fear-framing in outreach (it mimics the tester-plaintiff playbook); lead with a free finding. Include CAN-SPAM unsubscribe/postal address.
- Contract: fixed scope, limitation of liability, no-guarantee clause. Plan: NY attorney review of the template paid from first revenue (cost unverified, assume $300-$800; this is the only cost before revenue and is deferrable until a signed order exists, so the <$500 pre-revenue capital gate holds). Operate as a sole proprietor (no LLC, which has NY filing and publication costs). Stripe fee ~2.9% + $0.30 (assumption: standard rate).

### Model A (RECOMMENDED): Productized "WCAG Fix Sprint" for Shopify/WordPress SMBs, sold direct
1. Offer and price. Fixed scope: up to 10 unique page templates (home, collection, product, cart, checkout-reachable pages, contact, blog), WCAG 2.1 AA audit (axe + WAVE + keyboard + NVDA/VoiceOver pass), fix of all theme-level issues in the Liquid/theme code or WP theme/plugin settings, retest, dated before/after report, plain-language accessibility statement draft (technical, no legal claims). List $750; Starter "Top-10 Fixes" $450; Full (25 templates) $1,250. Anchors: Fiverr/Upwork audit+fix $200-$400 (floor, V/U); Equalize micro-audit $997 (partial, audit only); accessible.org audits $1,250-$2,750 (audit only, no fix); accessible.org says Shopify quotes usually under $2,500; TestParty quote-only. Pessimistic realized average: $600 (heavy discounting toward gig prices).
2. Delivery. AI/automation: scripted axe-core CLI crawl, LLM-drafted Liquid/CSS/ARIA fix diffs, report generation from templates, alt-text drafts. Human: manual keyboard and screen-reader QA, applying/reviewing fixes, client calls. Pessimistic 12 hrs per customer first 10 jobs (40 min scan/report, 6 fix, 3 QA, 1.5 calls/admin), falling toward 7 hrs once fix snippets are reusable.
3. $0 launch path (first 30 days).
   - Wk 1: learn WCAG 2.2 AA via W3C/WebAIM (free); build list of 150 NY-area Shopify/WordPress SMB sites (Google Maps + free Wappalyzer extension); script axe scan; keep sites with 5+ serious issues. Optional: list a $300 Upwork/Fiverr gig only to earn 1-2 reviews/case studies (price-compressed, not the business). Send first 100 emails (free Gmail; no domain purchase) - see Cheapest next experiment.
   - Wk 2: send 150 more; follow up day 4 and day 9; book calls. Message (channel: email, owner/contact-page address): "Hi [name], I ran a free automated accessibility check on [site]. 3 things I found: [specific], [specific], [specific]. They are quick to fix and affect keyboard and screen-reader customers. Happy to fix them for a flat $450, or send the full 1-page report free. Want it? - [name], [city]. Reply STOP to opt out." No mention of lawsuits.
   - Wk 3: calls (15 min, screen-share the scan), send fixed-price Stripe link, deposit 50%. Send 200 more emails.
   - Wk 4: deliver job 1; collect testimonial and permission for before/after case study; send 200 more emails; message 20 NY/US Shopify and WordPress agencies (see Model B).
4. Unit economics (assumptions).
   - Price $750 list, $600 realized; tool cost $0 (free tiers); Stripe ~$17.7 on $600; net ~$582; delivery 12 hrs -> ~$48/hr effective (hours valued at $0 per brief, so cash gross margin ~97%; the real constraint is hours).
   - Funnel (pessimistic): 2% reply (sensitivity 1%), 50% of repliers take a call, 25% of calls close -> 0.25 customers per 100 emails = 400 emails per customer (800 at 1% reply).
   - $3k/mo = 5 customers/mo at $600 = 2,000 emails/mo (~65/day) + 60 hrs delivery + ~15 hrs calls + ~50 hrs scan/send = ~125 hrs/mo. Feasible for this founder; deliverability on free Gmail is the risk (would need a $10-15 domain and warmup, still under $500).
   - Ramp: month 1 ~600 emails -> 1.5 customers (~$900); month 2 ~1,200 -> 3 (~$1,800); month 3 ~2,000 -> 5 ($3,000). Time to $3k/mo: month 3-4. P(at least 1 sale in first 600 emails) if Poisson mean 1.5: ~78%; at 1% reply (mean 0.75): ~53%.
   - $10k/mo = 17 customers/mo at $600 = 6,800 emails/mo: NOT feasible solo by cold email alone. Paths: shift mix to $1,250 jobs (8/mo = 3,200 emails), add Models B and C. Time to $10k/mo: 12-18 months, conditional on B or C working; treat as unproven.
5. Evolution path. Manual service (months 0-3) -> productized fixed-scope SKU with checklists and reusable fix snippets per popular theme (Dawn, Impulse, Prestige, Astra, Kadence) (months 3-9) -> internal tooling (crawl + LLM fix-diff + report generator, 7 hrs/job) -> software (Shopify app or hosted dashboard: theme-specific fix packs plus regression monitoring with human-verified fixes) once 30+ jobs exist. Moat that accumulates: theme-specific fix library and failure dataset, NY case studies, agency/attorney referral relationships, monitoring subscribers (switching cost). Weak moat honestly: copyable by a funded TestParty; speed and price in the $500-$1,500 band are the edge.
6. Kill criteria. Abandon Model A as lead if: (a) two consecutive 100-email batches get <=1 reply each (channel dead); or (b) 1,000 emails sent, 0 paid jobs; or (c) after 10 priced pitches, realized price <$400 or effective rate <$30/hr (it is the gig market); or (d) any complaint that frames the work as legal advice (stop and reassess scope); or (e) 2 delivered clients dispute value because they were sued anyway and demand refunds.

### Model B: White-label remediation for agencies and NY ADA-defense attorneys (channel play, same delivery)
1. Offer and price. "Remediation subcontractor": agencies/freelance web shops and defense firms send their client's site; founder delivers the same sprint under the partner's brand or with a technical exhibit report. Wholesale $500 per Fix Sprint to agencies (they resell at $1,000-$1,500; anchor: agency retail audits $1,500-$8,000); $1,000-$1,250 per matter for attorney-directed work (anchor: defense counsel asks clients for vendor audit + remediation timeline; Level Access demand-letter review exists at enterprise level). NO referral fees to or from attorneys (fee-splitting/ethics risk); partner bills client, or client pays the founder directly for technical work.
2. Delivery. Same as A; 10 hrs per job at first, 7 once templates reused. Reports delivered as technical documents addressed to the partner. Founder never communicates legal positions.
3. $0 launch path. Wk 2-4: email 15 NY ADA-defense/small-business firms (public firm sites, state bar directory) and 40 agencies (Shopify Partner directory, WordPress/Wix freelancers, NY agencies). Message: "I do fixed-price WCAG audit + remediation for small Shopify/WordPress sites (flat $500 wholesale, 7-10 days, technical report, not legal advice). If a client of yours needs the technical work done, send me one site and I will do the first one at a discount for feedback." Ask one call. Wk 4: first pilot job.
4. Unit economics (assumptions; all unverified). Attorney arm: assumed universe 150 NY firms (TODO: count), 3% reply, 50% call, 25% pilot = 0.56 partners per 150 emails; 0.25 jobs/partner/mo (pessimistic; they may prefer Level Access/Deque) = 0.14 jobs/mo = ~$140/mo. Negligible at launch; compounding only. Agency arm: assumed universe 2,000 (TODO), same funnel gives 7.5 partners x 0.3 jobs/mo x $500 = ~$1,125/mo after ~2,000 emails (about 1 month of sending). $3k/mo needs ~20 active agency partners (~5,300 emails or ~5-7 months of mixed effort) -> time to $3k: month 6-9. $10k/mo: 65+ partners; not credible before month 18+.
5. Evolution. Referral to white-label to a partner portal with fixed pricing, then API-style intake (URL in, scan + quote out). Moat: partner relationships and per-partner reusable theme fixes.
6. Kill criteria. 0 of 15 attorney calls produce a pilot in 45 days -> drop attorney arm. <3 agency partners with a paid job after 1,500 agency emails -> drop agency arm.

### Model C: Accessibility monitoring subscription (attach/expansion, not a launch model)
1. Offer and price. $99/mo up to 50 pages: weekly automated axe crawl, human triage monthly, fix of regressions (new theme/app/content issues), quarterly retest report. Agency white-label $59/mo. Anchors: UserWay monitoring $990/yr per 100 pages (~$82/mo), Equalize $75/mo (5 sites), accessiBe/AudioEye ~$49/mo overlays. Repeat-defendant data (about 46% of federal cases per a secondary UsableNet summary, unverified; 1,427 repeat suits in 2025) argues for recurring need but also warns that monitoring does not prevent suits; never claim protection.
2. Delivery. Cron-driven free axe-core crawl (GitHub Actions or local script), LLM triage summary, 1.5 hrs/customer/mo human.
3. $0 launch. Offer at day 30 after each Sprint (month 2 onward) and as a bundle to agencies. No cold sell.
4. Unit economics. Attach 25% of Sprint customers (assumption), churn 5%/mo (assumption). At 5 Sprints/mo: 1.25 new subs/mo, steady state 1.25/0.05 = 25 subs = ~$2,475 MRR, reached about month 20 (63% of steady state ~month 20). $3k MRR would need 31 subs; $10k needs ~101 subs (~5 new/mo, i.e. ~20 Sprints/mo or direct/agency sales). Cash margin: 1.5 hrs for $99 = $66/hr, better than A. Total time to $3k MRR from monitoring alone: 24+ months; as part of A+B+C blend, month 6-9 pessimistic.
5. Evolution. Scripts -> dashboard -> Shopify app / hosted SaaS with theme-pack fixes. Moat: historical scan data per site, switching cost.
6. Kill criteria. Attach rate <10% after 15 Sprint customers, or churn >10%/mo after 6 months -> do not build software; stay a service.

### Recommendation: Model A, with B-agency arm in parallel from week 3 and C as attach
Justification: A is the only model sellable within 7-14 days with no gatekeeper, no legal review before first sale, and a free scan as proof of value; direct customers also teach what price the market bears ($300 gig floor vs $1,250+ audit ceiling) and generate case studies that B needs. B and C compound but are gated on A's output (jobs, reputation, reusable fixes). Honest ceiling: A alone realistically tops out near $3-5k/mo for a solo founder; $10k/mo requires B and/or C to work, which is unproven. Real spend still sits with defense lawyers, so B-attorney is an option value bet, not the plan.

### Unit economics summary (pessimistic, assumptions)
| Model | Price | Hrs/cust | Effective $/hr | Cash GM | CAC channel and rate | Cust for $3k | Cust for $10k | Time to $3k | Time to $10k |
|---|---|---|---|---|---|---|---|---|---|
| A direct sprint | $600 realized | 12 -> 7 | $48 -> $83 | ~97% | cold email 2% reply, 25% close, 400 emails/cust | 5/mo | 17/mo (8/mo at $1,250) | month 3-4 | 12-18 mo, needs B/C |
| B agency white-label | $500 wholesale | 10 -> 7 | $50 -> $71 | ~97% | outreach 3% reply, 25% pilot, 0.3 jobs/partner/mo | ~20 partners | 65+ partners | month 6-9 | 18+ mo |
| C monitoring | $99/mo | 1.5/mo | $66 | ~97% | attach 25%, churn 5%/mo | 31 subs | 101 subs | 24+ mo alone | 36+ mo alone |
Gross margin counts hours at $0 per brief; cash costs: Stripe fees, $0 tools (free tiers), deferred attorney contract review ($300-$800 assumed).

### Draft scores (Business Model Designer, scale 1-5)
- 3 Zero-capital launchability: 3. Evidence: freelance gigs at $200-$400 prove a buyer can be reached and charged $0-up-front today (Fiverr/Upwork, V/U); pessimistic funnel gives ~78% chance of first sale within ~600 emails (model, not data); free tools (axe, WAVE, NVDA) cover delivery. Held at 3 because price-compressed first sales are likely and the contract review is a deferred cost.
- 7 Learnability: 3. WCAG, WebAIM, W3C WCAG-EM and axe docs are free and public; customers' scans teach quickly; manual screen-reader QA and Liquid/theme code take real effort, and the founder's coding level is unknown in PROFILE.md (would be 4 if the founder codes). Feasible in <4 weeks for the scoped sprint, not for edge cases.
- 6 Expansion: 3. Path exists (agency white-label, monitoring, theme-fix library, OPP-023 Title II adjacency) but $10k MRR is unproven and incumbents are funded.
- Gates: regulatory passes only under technical-only scope; capital <$500 before first revenue passes; no single-platform kill switch if both Shopify and WordPress are served (Shopify-only would be a risk).

## Wedge
Narrowest offer: a fixed-price (~$750-$1,500, price is a hypothesis) "audit + fix + proof-of-remediation pack" for Shopify (and secondarily WordPress) stores under ~50 pages, for NY-area owners who have just received a complaint or letter, delivered in about 7-10 days and handed to their attorney as an exhibit (dated audit, issue list, before/after, accessibility statement, retest). It sits in the gap between $490/yr overlays (distrusted, FTC order, do not stop suits), audit-only shops ($1.25k-$2.75k, no fix), and TestParty-type managed remediation (quote-only, apparently monthly retainer). Founder in NY can network with NY defense attorneys as referral partners. This is a services business first; AI speeds scanning, code-fix drafting and report writing, but manual keyboard and screen-reader QA stays human. The offer must be framed as technical remediation, never legal advice. Inference: the gap is plausible but unproven; no source confirmed small buyers cannot find a $1-2k fixer.

## Crowding assessment
- Direct overlay field is saturated and cheap (~$490/yr, UserWay/accessiBe/AudioEye with $40M public-company scale), but that segment is the weak one, not the wedge.
- Code-level, small-merchant remediation is thinner: TestParty ($4M seed, quote-only), audit shops, WordPress specialists. Contested, not saturated. New AI Shopify apps ($9-$49/mo) are a price-floor threat for the "scan + alt text" slice only.
- Big-platform risk: Shopify states merchants own compliance and Dawn still has open issues; a bundled Shopify auto-fixer is possible but not signalled in anything found [I]. Overlay vendors adding "litigation support" programs show incumbents moving toward the legal-adjacent angle (UserWay).
- Traffic/SimilarWeb/Semrush not collected; Semrush MCP not used this pass.

## Scorecard
Not scored (ranker's job). Draft scores from competitor analysis (evidence = links above; all vendor/search-summary grade, so capped by rubric's evidence rule where noted):
- **5. AI leverage / margin: 3 (draft).** Scanning, fix drafting and reporting are automatable and labor-only margin is high (>70% plausible at $1k with 6-10 hrs), but manual assistive-tech QA and per-site custom theme work limit 5-10x leverage; overlays/apps already automate the cheap slice.
- **8. Defensibility: 2 (draft).** No data/switching-cost moat in a one-off fix; some compounding via attorney referral relationships, a NY case-study library, and a monitoring subscription upsell. Reputation risk if a client is still sued.
- Competitor-implied note for criterion 2 (willingness to pay): strong existence proof (AudioEye $40.3M revenue, audit shops list $1.25k-$2.75k, settlements $5k-$20k), though sourced from vendors.

**COMPETITION: contested-with-gap**

## Risks & red-team notes
- Crowding: see Crowding assessment. Biggest threat is a funded AI remediator (TestParty) pricing down, or overlays rebranding as "litigation support."
- Overlay credibility collapse (FTC order) helps positioning, but buyers who already paid $490/yr may feel they "did something" and delay.
- Evidence gap: no price of any competitor was read from a primary page; no Reddit/forum quotes; no traffic data. Re-verify before scoring.
Quasi-legal adjacency (do not promise lawsuit immunity; FTC scrutiny of compliance claims). "Frivolous suit" narrative; some NY courts dismiss on standing. Crowded vendor field. Learning WCAG manual testing takes real effort. Buyers act reactively (after letter), so urgency is high but pipeline lumpy.

## Cheapest next experiment
Revised 2026-11-26 (prior version: 40 emails, 3+ replies = 7.5% reply, too optimistic vs the 1-3% pessimistic assumption). Cost $0, 7 days.
- Days 1-2: build a list of 100 NY-area Shopify/WordPress SMB sites (Google Maps + free Wappalyzer), run free axe/WAVE scans, keep sites with 5+ serious issues, write a 3-finding note for each.
- Days 3-5: send 100 emails from free Gmail using the Model A message (no lawsuit language, unsubscribe line, postal address). Also send 15 NY ADA-defense firms and 25 agencies the Model B message.
- Day 6-7: follow up once; tally.
- Pass: >=3 replies from the 100 owner emails (3%, upper end of pessimistic range) AND >=2 booked calls; stretch: 1 written yes to a $450+ fixed-price order. Marginal (1-2 replies, 1-2%): run one more batch of 100 with a rewritten subject/finding. Fail: <=1 reply from 100, twice in a row (kill email channel per Model A kill criterion a). Side readout: any replies from the 40 partner emails (>=2 replies = B worth pursuing).
- Note: a paid sale inside 7 days is not expected at pessimistic rates (0.25 customers per 100 emails); the experiment measures reply and call rate, not revenue.

## Change log
- 2026-11-26: Business Model Designer pass: renamed to technical-only WCAG audit + remediation (UPL gate); wrote Models A (direct Fix Sprint, recommended), B (agency/attorney white-label), C (monitoring attach), pessimistic unit economics, draft scores 3/7/6 = 3/3/3, revised cheapest experiment. Open TODOs: count of NY ADA-defense firms and agencies, NY attorney contract review cost, founder coding level, Reddit/forum pain quotes.
- 2026-11-26: Demand Validator pass: DEMAND moderate; added demand validation, UPL flag, draft scores 1/2/4/6 = 3/3/3/3; status signal -> validated-desk (conditional). Community size, Semrush data, and Reddit quotes still missing.
- 2026-11-26: competitor-analyst pass. Added Competitors (direct/indirect), Wedge, crowding, draft scores for criteria 5 and 8, verdict contested-with-gap. All via WebSearch summaries (WebFetch blocked); no screenshots, traffic, or primary-page pricing.
- 2026-11-26: created from tailwinds scan. Fetches of Seyfarth/KRDO blocked by network; stats come from search summaries - verify.
