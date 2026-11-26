# OPP-003 - Commercial lease abstraction and rent-roll cleanup for small landlords, brokers and property managers

- **Status:** validated-desk (low confidence; see Verdict)
- **Score:** unscored (ranker) - **Gates:** not yet assessed (validator note: "buyer who pays today" gate looks passable via lease-admin salaries and posted small-buyer tool prices; no first-hand buyer confirmed)
- **Created:** 2026-11-26 - **Last updated:** 2026-11-26 - **Source agent(s):** market-scout (angle: money already moving)

## Who & what pain
Buyer: small commercial landlords, brokerages, and property managers (roughly 5-200 leases) that lack enterprise lease software. Job: extract key dates, rent escalations, options, CAM and clauses from 30-50 page leases into a spreadsheet or abstract, to track critical dates. Done today by paralegals, offshore abstractors, VAs, or not at all.

## Evidence (always link; never invent)
| Date | Source | Type | Quote or datapoint | Link |
|------|--------|------|--------------------|------|
| 2026-11 | Upwork productized gig | demand | "Accurate commercial lease abstraction and rent roll analysis" | https://www.upwork.com/services/product/consulting-hr-accurate-commercial-lease-abstraction-and-rent-roll-analysis-2049113109683893923 |
| 2026-11 | Upwork | demand | Lease and application management tiers of $600 and $1,200 per month for up to 50+ units (search snippet) | https://www.upwork.com/services/product/admin-customer-support-lease-and-application-management-for-80-dedicated-hours-1758663275491188736 |
| 2026-11 | Fiverr | demand | "US CRE lease abstraction" gig | https://fiverr.com/samyukthamithra/provide-accurate-us-cre-lease-abstraction-e919 |
| 2026-11 | Vendor blogs via search | pricing | Outsourced $75-$400 per lease (one source $200-$600); offshore $25-$60; AI pay-per-lease $10-$30; 4-8 hrs manual per lease. All vendor-sourced, unverified | https://rets.ai/blog/lease-abstraction-cost-in-house-outsourced-ai |
| 2026-11 | Upwork | competitor signal | Freelancers already selling "AI lease abstraction pipeline" | https://www.upwork.com/services/product/development-it-an-ai-lease-abstraction-pipeline-for-your-commercial-portfolio-2047798077938014392 |

Validator additions (2026-11-26). Quality key: A = primary/independent, B = marketplace listing (unverified transactions), C = vendor-authored, biased.

| Date | Source | Type | Datapoint | Quality | Link |
|------|--------|------|-----------|---------|------|
| 2026 (Payscale, NYC) | Payscale | money | NYC Lease Administrator average $68,784, base range $60k-$75k (sample size not shown in snippet) | A- | https://www.payscale.com/research/US/Job=Lease_Administrator/Salary/ae38d465/New-York-NY-Abstracting |
| 2025-04 | Salary.com | money | NY state Lease Administrator avg $64,187 (25th pct $53,370; 75th pct $77,536); NYC $69,972. National lease abstractor avg $58,799 (Salary.com) vs $82,454 (ZipRecruiter, 2026-06) | A- | https://www.salary.com/research/salary/benchmark/lease-administrator-salary/ny |
| 2026-11 | Capterra | pricing | LeaseScale starter $59/mo incl. 3 abstracts (about $19.67 each) | A | https://www.capterra.com/p/10047639/LeaseScale/ |
| 2026-11 | Vendor guides | counter | Outsourcing "hard to justify" for a handful of leases; dedicated tools pay off at roughly 100-500 leases/yr; free ChatGPT workable with manual checking (no independent accuracy study found) | C | https://rets.ai/blog/lease-abstraction-cost-in-house-outsourced-ai |
| 2026-11 | Adventures in CRE | counter (free substitute) | Published ChatGPT lease-abstract walkthrough; Occupier offers free lease tracker and abstract template | C | https://www.adventuresincre.com/chatgpt-real-estate-analyst-lease-abstract/ |
| 2002 (latest found) | US Census Economic Census (web archive) | buyer count | 1,099 nonresidential property manager establishments in NY State (NAICS 531312); 858 in 1997. Stale, state-level only | A (old) | https://webarchive.library.unt.edu/eot2008/20090506222954/http://www.census.gov/prod/ec02/ec0253anyt.pdf |

## Demand signals
- **Search demand:** not measured (no Semrush or Trends access this session). Many vendors (rets.ai, sfailabs, V7 Labs, Occupier, Baselane, Visual Lease) publish on lease abstraction cost, critical dates and AI tools, which hints at an active SEO topic but is not volume data. Trend direction: unknown.
- **Community size and activity:** not measured. Reddit/G2/Upwork/Fiverr fetches blocked; a search for practitioner threads on spreadsheet critical-date tracking returned only vendor blogs and DEV Community posts. Pain is unevidenced, not disproven.
- **Money evidence (independent):** (1) NYC lease administrators at about $60-75k (Payscale, Salary.com, 2025-2026) show budget exists at firms big enough to employ one. (2) LeaseScale's posted $59/mo for 3 abstracts is a real small-buyer price, at roughly $20 per abstract. (3) Gigs on Upwork and Fiverr show supply. No public revenue for any vendor or freelancer found. Per-lease prices from vendor blogs conflict by up to 8x ($75 to $600).
- **Buyer reachability:** weak to moderate. About 1,100 nonresidential property manager establishments in NY State (2002, stale). No public member directory found for NYC commercial landlord associations (RSA is residential; its 25,000 vs 4,000 member counts are third-party and inconsistent). A list of 100 would have to be built via LinkedIn and broker sites; not verified by an actual pull.
- **Counter-evidence:** (a) $10-30 per lease AI tools undercut $50-100 by 3-5x. (b) Free ChatGPT plus manual check is a credible substitute for few-lease buyers. (c) Offshore human abstraction quoted at $25-60. (d) Gig listings prove supply, not purchases. (e) Platform suites bundle abstraction (see Competitors).

## Competitors
Evidence quality key: [C] confirmed on a listing/vendor page seen in search; [V] vendor-authored blog or aggregator, may be promotional; [I] inference. WebFetch to sfailabs.com failed (host not allowed), so all figures below come from search snippets only. Review volume for every small-buyer tool found is near zero, so top-3 praises/complaints could NOT be built; only the few data points noted exist.

| Name | Type | Pricing | Strength | Weakness / gap | Size/funding | Link |
|------|------|---------|----------|----------------|--------------|------|
| Kira (Litera) | Direct, legal/enterprise | CORRECTION: the earlier "$2,500/mo" is unconfirmed. Capterra lists from CA$10,000 (per user/yr on one page) [V]; Toolradar lists "Small Business" $500/mo for 10 users [V]; sources conflict | Accuracy, brand, Deloitte case (vendor claim) | Enterprise price/implementation; needs training; one G2 review says poor on handwritten docs and lacks doc-system integrations; a 2020 TrustRadius review says no longer value for money and thin support. Tiny review counts (G2 1 review) | Owned by Litera | https://www.capterra.com/p/10011047/Kira/ , https://toolradar.com/tools/kira-systems , https://trustradius.com/reviews/kira-systems-2020-06-19-13-47-56 |
| Prophia | Direct, CRE-specific | Conflicting: Software Advice from $2,500/yr; Capterra shows one-time "Prophia Abstract" at $20 plus custom Essentials/Portfolio plans [V]. Has a "Try it free" instant abstract page [C] | CRE-native (retail/office/industrial), self-serve instant abstract | Custom quotes for real use; no residential/multifamily | Series A $10.2M 2022 (GeekWire); trackers say $18.7-19.3M total; no new round found | https://www.prophia.com/instant-lease-abstract , https://www.geekwire.com/2022/prophia-which-extracts-info-from-commercial-real-estate-contracts-raises-10-2m/ , https://www.softwareadvice.com/property/prophia-profile/ |
| LeaseScale (BIHR) | Direct, small-buyer | Starter $59/mo incl. 3 abstracts (about $19.67 each), usage based [C] | Cheap entry, closest to the wedge | 3-abstract cap on starter; Capterra 0 reviews, G2 1 review (5.0), so trust/accuracy unproven [C] | Unknown; tiny | https://www.capterra.com/p/10047639/LeaseScale/ , https://www.g2.com/products/leasescale/reviews |
| DealLink AI | Direct, small-buyer | $25/mo usage based on Software Advice; $300/yr office license on Capterra [V] | Very cheap | Unknown quality; deal-flow oriented [I] | Unknown | https://www.capterra.com/p/10053627/DealLink-AI/ |
| LeaseBase / LeaseCodex / Occupier | Adjacent lease admin | LeaseBase $19-29 per user/mo (listings disagree) [V]; others quote | Critical-date tracking | Mostly admin/accounting, not done-for-you abstraction [I] | Unknown | https://www.capterra.com/p/10043647/LeaseBase/ |
| Springbord | Direct, managed service | Quote | Managed human service | Enterprise orientation (earlier note; not re-verified) | Unknown | https://springbord.com/lease-abstraction-services |
| Yardi Smart Lease, MRI Contract Intelligence, VTS abstraction agents, Dealpath AI Extract | Platform features (bundled) | Bundled with suites; Yardi post dated 2026-03-26 [C via search] | Zero marginal cost to existing customers | Only help customers already on the platform; small landlords on Excel/QuickBooks not served [I] | Large | https://www.yardi.com/blog/?p=53908 , https://www.mrisoftware.com/products/lease-intelligence/ , https://propmodo.com/how-proptechs-biggest-platforms-are-taking-different-approaches-to-ai-agents/ |
| General DIY AI (ChatGPT/Claude/DocuClipper, dev write-ups on abstracting a lease in 10 min) | Indirect | $0-$20/mo | Free, instant | No audit trail, accuracy and confidentiality risk, buyer must prompt and verify | n/a | https://www.docuclipper.com/solutions/lease-abstraction-software/ , https://dev.to/olubunminelson/how-to-abstract-a-commercial-lease-in-10-minutes-without-costar-or-a-25k-platform-n4j |
| Freelancers / offshore / VAs / paralegals | Indirect | Upwork/Fiverr gigs; vendor blogs say US services $150-300/lease, offshore $50-100 (another says $25-60), AI pay-per-lease $10-30 [V] | Flexible, human judgment | Quality varies, turnaround, confidentiality (inference) | Fragmented | see Evidence links; https://rets.ai/blog/lease-abstraction-cost-in-house-outsourced-ai |
| Do nothing (read lease when a date hits, Excel, broker memory) | Do-nothing | $0 | No effort | Missed renewal/option dates cost real money [I] | n/a | no source; inference |

**Competition verdict: COMPETITION: contested-with-gap**

Traffic estimates (SimilarWeb/Semrush) were not pulled; not available in this pass.

## Wedge
Self-serve AI abstraction is already $10-30 per lease (LeaseScale ~$20, Prophia $20 listing), so selling raw extraction at $50-100 will lose to tools and to ChatGPT. The defensible narrow offer is a done-for-you, human-verified abstract plus critical-dates calendar for NYC small landlords and brokers with 5-50 leases and no lease software, delivered in 24-48 hrs, with a signed accuracy review and NDA. Compete on trust, local relationships and verification (what cheap AI tools and 0-review startups cannot show), not on extraction. Price to the middle: $40-75 per lease versus $150-300 US human services, with a $99+/mo date-alert subscription. Inference: the gap is "trusted human-in-loop for people who will not operate software", not "no tool exists".

## Business model candidates
Per-lease $50-100 with human-verified AI abstraction and 24-48 hr turnaround; upsell a monthly critical-dates calendar and alerts ($99-299/mo). First 30 days: abstract 5 free leases for local brokers or landlords in New York, then convert.

## Unit economics (back-of-envelope)
$75 per lease, about 20 mins review, margin above 80%. 70 leases/month = $5k, or recurring critical-date monitoring.

## Scorecard
Draft (competitor analyst; ranker owns the rest):
- 5 AI leverage / margin: **4**. AI cuts abstraction from 4-8 hrs to about 20 min review (vendor-sourced hours, https://rets.ai/blog/lease-abstraction-cost-in-house-outsourced-ai); >70% margin plausible at $40-75, but the price ceiling is pressured by $10-30 self-serve tools (https://www.capterra.com/p/10047639/LeaseScale/), so not 5.
- 8 Defensibility: **2**. No data moat in per-lease work; a model-agnostic workflow is easily copied. Mild compounding from an anonymized clause library, NYC broker referrals and recurring date-alert subscriptions. No hard evidence, so capped at 2 per rubric.
Draft (demand-validator; criteria 1, 2, 4, 6):
- 1 Pain intensity: **2**. No first-hand complaints found (Reddit blocked, searches returned vendor content only). Pain plausible (4-8 hrs per lease, missed notice dates) but vendor-asserted.
- 2 Proven willingness to pay: **3**. Posted prices (LeaseScale $59/mo), NYC lease-admin salaries of $60-75k, active marketplace gigs. Not 4 because per-lease prices are vendor-sourced and conflict, and small buyers have $10-30 or free options.
- 4 Reachability: **3**. Findable via LinkedIn and broker sites, but no public directories found; unverified by actual list pull.
- 6 Market size and expansion path: **3**. Adjacent offers exist (critical-date monitoring, rent-roll cleanup, due-diligence batches), but small clients mean low volume per client; $50k MRR likely needs batch or larger clients. No current NYC count.
Others: not scored.

## Risks & red-team notes
- Accuracy liability on missed clauses; confidentiality of lease documents.
- **Crowding risk: medium-high.** Prophia (about $19M raised, per trackers), Yardi Smart Lease (2026-03-26), MRI Contract Intelligence and VTS agents ship abstraction inside suites, so any customer on those stacks is lost (feature risk is confirmed, not hypothetical). The sub-$60/mo tools (LeaseScale, DealLink) anchor price near $20/lease. General LLMs let a motivated landlord self-abstract for about $0.
- Likely survivors: buyers who will not self-serve and want accountability; this is a service business, so growth is linear in founder time unless dates monitoring recurs.
- Earlier Kira "$2,500/mo" figure is unverified (sources conflict: CA$10k/yr vs $500/mo).
- Lumpy volume.

## Cheapest next experiment
Offer 3 free abstracts to 30 NYC small landlords and brokers; pass if 5 reply and 2 send paid batches.

## Verdict
**DEMAND: moderate (low confidence; weak for the sub-$100 per-lease segment specifically).** Most decisive datapoint: a paid market exists (NYC lease administrators about $60-75k per Payscale and Salary.com, 2025-2026; LeaseScale posts $59/mo for 3 abstracts on Capterra), but credible alternatives price at $10-30 per lease or free, undercutting the $50-100 hypothesis by 3-5x, and no first-hand buyer evidence was obtainable. Moved to validated-desk on the 2+ independent money sources rule (salary data, LeaseScale listing); this is the weakest form of pass, so go straight to field validation. Suggest reframing the offer toward batch backlog cleanups (10-100 leases for a sale, refinance or diligence) and monitoring, not per-lease extraction.

Extra experiment steps: (1) pull a 100-name NYC broker and small property manager list from LinkedIn to test reachability; (2) in outreach, ask what they pay today and how they track dates, to capture first-hand quotes; (3) test a flat-fee 10-lease backlog price against per-lease pricing.

## Change log
- 2026-11-26: created from marketplace listings and vendor pricing pages.
- 2026-11-26: demand-validator pass. Added salary data, counter-evidence, reachability, draft scores for criteria 1, 2, 4, 6, verdict, status to validated-desk. Limits: Reddit, G2, Upwork, Fiverr blocked; no Semrush or Trends data; search-snippet based.
- 2026-11-26: competitor-analyst pass. Expanded Competitors table, added Wedge, drafted criteria 5 and 8, verdict contested-with-gap. Corrected Kira pricing. Search-snippet evidence only; no traffic or review-text data.
