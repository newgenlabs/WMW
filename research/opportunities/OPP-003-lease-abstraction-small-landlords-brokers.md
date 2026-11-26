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
Designed 2026-11-26 by business-model-designer. Founder: New York, $0, solo, no domain edge. All conversion and time figures are ASSUMPTIONS (pessimistic) unless a link is given. Prices are anchored on file evidence: outsourced $75-400/lease and US services $150-300 (vendor-sourced, rets.ai), offshore $25-60, AI self-serve $10-30 (LeaseScale about $19.67), LeaseBase $19-29/user/mo, NYC lease admin $60-75k/yr (Payscale, Salary.com).

Considered and rejected: micro-SaaS (Prophia about $19M raised, LeaseScale $59/mo, Yardi/MRI bundles: no price room, 0 capital to compete on build); templates/course (Occupier and Adventures in CRE give these free); data/lead product (no data edge); marketplace (no supply/demand evidence); affiliate (no credible program found).

### Model A (RECOMMENDED): Flat-fee backlog cleanup, human-verified ("Lease Backlog Cleanup")
1. **Offer and price.** Fixed scope: up to 20 leases for $1,500 ($75/lease); 50 leases for $3,000 ($60/lease); 100+ leases quoted at $50/lease. Deliverable: a fixed 25-field abstract per lease (parties, premises, term, rent steps, options, notice windows, CAM/expense terms, deposits, assignment/sublet, termination), every field cited to a page number, one rent-roll/critical-date spreadsheet, a 12-month date calendar, signed "verified by" sheet, 7-day turnaround, NDA. Not legal advice; liability capped at fee. Why flat-fee: it moves the comparison away from $20/lease tools (the buyer pays for accountability and a finished, checked backlog) and sits at 25-50% of the $150-300 US human price. Trigger events: sale, refinance, diligence, new property manager takeover, lender request.
2. **Delivery and hours.** AI drafts extraction (founder runs leases through an LLM with a fixed prompt and schema); founder manually verifies every cited field against the page, resolves conflicts and amendments, builds the sheet and calendar. Assumption: 45 min per lease first month, 30 min by month 3 (the file's "20 min" is vendor-sourced and optimistic with no domain edge). 20-lease batch = 15 h now, 10 h later. Plus about 2 h per batch for intake, call, QA, delivery. Tools: $0 in launch (free LLM tier, Google Sheets/Calendar, free e-sign, Stripe or invoice). CAVEAT: client leases are confidential; once the first batch pays, move to a paid no-training LLM tier (assumed about $20/mo) and say so in the NDA.
3. **$0 launch path (first 30 days).**
   - Week 1: build the 25-field template from free public templates (Occupier, Adventures in CRE); produce 2 sample abstracts from public leases (assumption: SEC EDGAR exhibits; verify before use); pull 150 NYC targets (small commercial landlords, boutique property managers, retail/office brokerages with 5-50 leases) via LinkedIn search and broker site team pages; one-page offer; NDA from a free template.
   - Week 2: send 150 touches (about 50 LinkedIn notes, 100 email from a free mailbox; keep under about 30 emails/day to protect deliverability). Message (draft): "Hi [name], I abstract commercial leases for NYC landlords and brokers: every field checked by a person and tied to a page number, plus a calendar of renewal/option/notice dates. If you have leases sitting in a folder, I will abstract one of yours free (redact as you like) so you can judge the accuracy. Two questions: how do you track dates today, and what would a missed option or notice date cost you? [Sample attached]". Offer the first 3 responders a free single-lease sample.
   - Week 3: 150 more touches plus 1 follow-up to week-2 non-responders; run calls (ask what they pay today and how they track dates; log quotes in this file); deliver free samples within 48 h; ask each for one referral.
   - Week 4: pilot-to-paid pitch: "the other [N-1] leases for $1,400 flat, 7 days, calendar included". Send 100+ more touches. Expected result at day 30 (see 4): about 0.6-0.9 paid batches; P(at least 1 paid by day 30) about 40-55% (assumption, Poisson on the funnel below, with sales-cycle lag).
4. **Unit economics (ASSUMPTIONS).**
   - Price $1,500 per 20-lease batch. Cash cost about $5-20 (tools). Gross margin on cash about 98-99%; the real cost is founder time: 17 h at launch = $88/h effective, 12 h later = $125/h.
   - Funnel: cold touch to reply 2% (low end of the 1-3% range); reply to call 50%; call to paid batch 20% (low end of 20-30%). Paid per touch = 0.02 x 0.5 x 0.2 = 0.2%, or 1 customer per 500 touches. CAC is zero cash; about 500 touches at roughly 2 min each = about 17 h of outreach per customer (so full cost about 17 h sales + 17 h delivery = 34 h per $1,500 = $44/h at launch).
   - At 150 touches/week: 0.3 batches/week = about 1.3 batches/month = about $1,950/month, reached no earlier than about week 6-8 after sales lag.
   - $3k/month = 2 batches/month = 0.46/week = about 230 touches/week (35/day): feasible only at the top of solo capacity. Time to reach: about month 3-4 (assumption). Hours at that level: about 34 delivery + 35 outreach/calls per month = about 70-100 h/month.
   - $10k/month = 6.7 batches/month = about 770 touches/week by cold email alone: NOT feasible. Requires referrals (brokers, accountants, attorneys, lenders), repeat batches (assume 25% of clients re-order within 12 months), and bigger batches (two 100-lease batches at $5,000 = $10k). Time: month 9-14 at best, low confidence.
5. **Evolution path.** Manual (months 0-3: founder verifies everything) -> productized (months 3-6: fixed schema, intake form, upload folder, SLA, price list, 3-5 case studies with measured error rates, referral fee to brokers) -> software-assisted (months 6-12, only after about $5k/month: client portal with upload, AI draft, human verify queue, alert emails; white-label verified abstracts to brokerages and small PM firms). Moat that accumulates: (a) published verified-accuracy record (error rate per field) that 0-review startups lack; (b) gold-standard corrected-abstract set per clause type, used to evaluate and tune extraction (with client permission in the NDA); (c) NYC broker/PM referral network; (d) switching cost once their dates live in our calendar. Defensibility stays modest (criterion 8 draft of 2 stands).
6. **Kill criteria.**
   - Reply rate under 1% after 500 touches (about 3 weeks) after one message rewrite: change segment or kill.
   - 0 paid batches after 1,000 touches and at least 5 completed calls: abandon Model A.
   - Fewer than 2 of the first 10 call participants say they currently pay (staff, VA, paralegal, offshore or tool) or lose money from missed dates: pain is not real, park.
   - On the calls, no buyer will accept a flat fee of $1,000 or more for 20 leases (3 explicit refusals citing "ChatGPT or a tool is enough"): kill pricing, rerun at $50/lease or abandon.
   - Founder accuracy: a client check on a pilot finds more than 5% of critical fields wrong (dates, rent, options): stop selling until fixed; two failures in a row, abandon.

### Model B: Critical-date monitoring subscription (add-on to A, also sold standalone)
1. **Offer and price.** $99/mo up to 10 leases, $149/mo up to 25, $249/mo up to 50: calendar plus 120/90/60-day email alerts for renewal, option, notice and escalation dates, plus amendment updates (new lease or amendment abstract at $50). Anchors: LeaseBase $19-29/user/mo, LeaseScale $59/mo (3 abstracts), an NYC lease admin at about $5.4k/month salary equivalent.
2. **Delivery.** Setup is included in the A abstract. Monthly: founder checks the calendar, sends alerts (Google Calendar plus a Sheet and a free mail merge), handles amendments. Assumption: 1 h per customer per month; $0 tools.
3. **$0 launch path.** Not sold cold on its own at first. Offer to every A client at delivery (week 4+) and to the free-sample responders who already have a spreadsheet ("send your sheet, I will audit it against the leases for $X and monitor it").
4. **Unit economics (ASSUMPTIONS).** $149/mo, cost about $0 cash, 1 h/month ($149/h). Attach rate 25-30% of A clients; churn 4%/month. Math: at 1.3 A clients/month, attach adds about 0.35 subscribers/month, so 12 months gives about 3-4 subscribers = about $500/month. $3k MRR = 20 subscribers = about 60 months of attachment at that rate (or about 7 A clients/month for 3 months at 30% attach), so monitoring is NOT the MRR engine at pessimistic conversion; it is retention, upsell and a reason to re-contact. $10k MRR = 67 subscribers: only with a different channel (broker or lender partnerships, or bundling at $99/mo with every cleanup).
5. **Evolution.** Becomes the software layer: alerts, tenant/date dashboard, then the retained recurring revenue base. Moat: the dates live with us (switching cost) and a growing portfolio dataset.
6. **Kill criteria.** Under 20% of A clients take a paid 3-month trial after 10 clients; or churn above 8%/month for 2 months: keep only as a free value-add to A.

### Model C: Marketplace per-lease abstracts (Fiverr/Upwork gigs) as review seeding
1. **Offer and price.** $40-60 per lease, 48-hour turnaround, human-verified, cited fields (gigs already exist: Upwork "Accurate commercial lease abstraction and rent roll analysis", Fiverr "US CRE lease abstraction", Upwork "AI lease abstraction pipeline"). Priced above $10-30 tools on accountability, below the $150-300 US range.
2. **Delivery.** Same pipeline as A, 30-45 min per lease (about 0.6 h average). Gig platforms were blocked for fetch, so listing mechanics, fees and fee levels are unverified; assumption: platform takes about 20% of the order.
3. **$0 launch path.** Week 1: publish 1 gig per platform with the 2 public-lease samples. Weeks 2-4: send tailored proposals/offers; deliver 3 discounted first orders at $25 to collect reviews. Inbound only, no NYC relationships built.
4. **Unit economics (ASSUMPTIONS).** $45 per lease, 20% fee = $36 net, 0.6 h = $60/h effective. Marketplace conversion unknown; assumption 1 order per 100 impressions at 0 reviews, and impressions of a few hundred per month, i.e. 2-5 orders/month = about $70-180/month in the first 2 months. $3k net = 83 leases/month = 50 h/month; time to reach: not reached within 6 months on pessimistic assumptions. $10k net = 278 leases/month = 167 h/month: unrealistic for a solo human-verified model and exposed to $20/lease price pressure.
5. **Evolution.** Reviews feed A's credibility; buyers upsell into batch and monitoring off-platform (check platform terms; many forbid it, so unverified). Moat: reviews only.
6. **Kill criteria.** 0 orders in 30 days after gig live, or net under $25/hour after fees: stop; use only as a reviews channel, not a business.

### Recommendation: Model A, with B bundled as the add-on and C optional
Justification: (1) Largest ticket per sale ($1,500-5,000) so a few wins matter; at 0.2% touch-to-paid the founder needs few customers, not many. (2) Flat-fee batch is a different purchase from the $10-30 per-lease tools: buyer pays for a finished, checked, calendared backlog with a named accountable person, which is the one thing the file's counter-evidence (free ChatGPT, 0-review startups) cannot show. (3) Event-driven triggers (sale, refinance, diligence) give outreach a concrete hook and urgency. (4) Everything can be pre-sold from a free sample using $0 tools; no build. (5) Pessimistic math reaches $3k/month in about month 3-4, but $10k/month is NOT reachable by cold outreach and needs referrals and repeat batches; this is a service business that grows linearly with founder hours and is a weak path to $50k MRR unless Model B or software layers succeed. Honest verdict: viable as a first-revenue vehicle, weak as a long-term scale vehicle.

## Unit economics (back-of-envelope)
Replaces the earlier "$75 per lease, about 20 min, 70 leases = $5k" sketch, which assumed 20 min of review with no ramp and no customer acquisition cost. All inputs are ASSUMPTIONS.

| Item | Model A (batch) | Model B (monitoring) | Model C (marketplace) |
|------|-----------------|----------------------|-----------------------|
| Price | $1,500 / 20 leases ($75 each) | $149/mo, up to 25 leases | $45 per lease |
| Cash delivery cost | $5-20 | about $0 | about $0 plus 20% platform fee ($9) |
| Founder hours | 17 h (launch), 12 h (month 3+) | 1 h/month | 0.6 h per lease |
| Effective $/hour (delivery only) | $88 to $125 | $149 | $60 |
| Gross margin on cash | 98-99% | about 100% | about 80% (fee) |
| Touch to reply / call / close | 2% / 50% / 20% | attach 25-30% of A clients | 1 order per 100 impressions (unverified) |
| Touches per customer | about 500 | n/a (attach) | n/a (inbound) |
| Customers for $3k/month | 2 batches/month | 20 subscribers | 83 leases/month |
| Time to $3k/month | about month 3-4 (about 230 touches/week) | about 60 months by attach alone | not within 6 months |
| Customers for $10k/month | 6.7 batches/month (770 touches/week cold: not feasible; needs referrals, repeat, $5k portfolio batches) | 67 subscribers | 278 leases/month |
| Time to $10k/month | month 9-14, low confidence | needs a new channel | not realistic |

Sensitivity: at 3% reply and 25% close, paid per touch = 0.03 x 0.5 x 0.25 = 0.375%, or 1 per 267 touches (about 1.9x faster). At 1% reply and 20% close, 1 per 1,000 touches (2x slower; kill criteria territory).

## Scorecard
Draft (competitor analyst; ranker owns the rest):
- 5 AI leverage / margin: **4**. AI cuts abstraction from 4-8 hrs to about 20 min review (vendor-sourced hours, https://rets.ai/blog/lease-abstraction-cost-in-house-outsourced-ai); >70% margin plausible at $40-75, but the price ceiling is pressured by $10-30 self-serve tools (https://www.capterra.com/p/10047639/LeaseScale/), so not 5.
- 8 Defensibility: **2**. No data moat in per-lease work; a model-agnostic workflow is easily copied. Mild compounding from an anonymized clause library, NYC broker referrals and recurring date-alert subscriptions. No hard evidence, so capped at 2 per rubric.
Draft (demand-validator; criteria 1, 2, 4, 6):
- 1 Pain intensity: **2**. No first-hand complaints found (Reddit blocked, searches returned vendor content only). Pain plausible (4-8 hrs per lease, missed notice dates) but vendor-asserted.
- 2 Proven willingness to pay: **3**. Posted prices (LeaseScale $59/mo), NYC lease-admin salaries of $60-75k, active marketplace gigs. Not 4 because per-lease prices are vendor-sourced and conflict, and small buyers have $10-30 or free options.
- 4 Reachability: **3**. Findable via LinkedIn and broker sites, but no public directories found; unverified by actual list pull.
- 6 Market size and expansion path: **3**. Adjacent offers exist (critical-date monitoring, rent-roll cleanup, due-diligence batches), but small clients mean low volume per client; $50k MRR likely needs batch or larger clients. No current NYC count.
Draft (business-model-designer; criteria 3, 6, 7):
- 3 Zero-capital launchability: **3**. All tools are free for launch (templates, free LLM tier, Sheets/Calendar, LinkedIn, free NDA) and the offer can be pre-sold from a free sample, but a first paying B2B customer by day 30 is only about 40-55% likely under pessimistic funnel math (about 0.2% touch-to-paid, 400 touches by day 30). Evidence: funnel math in Unit economics; no first-hand buyer yet. Caveat: confidential leases need a paid no-training LLM tier (about $20/mo) once revenue arrives.
- 6 Market size and expansion (confirms 3): **3**. Adjacent offers are real (monitoring $99-249/mo, amendments, rent-roll cleanup, diligence batches, other cities), but cold outreach cannot reach $10k/month (needs about 770 touches/week) and attach-only monitoring would take years to reach $3k MRR; $50k MRR needs software or partners. Evidence: Unit economics table.
- 7 Learnability: **3**. The 25 core fields are learnable in under 4 weeks from free templates (Occupier, Adventures in CRE walkthrough: https://www.adventuresincre.com/chatgpt-real-estate-analyst-lease-abstract/) and each client's own leases and template teach quickly; not 4 because option, CAM and assignment clause interpretation needs judgment, and error cost is high without a domain edge.
Others: not scored.

## Risks & red-team notes
- Accuracy liability on missed clauses; confidentiality of lease documents.
- **Crowding risk: medium-high.** Prophia (about $19M raised, per trackers), Yardi Smart Lease (2026-03-26), MRI Contract Intelligence and VTS agents ship abstraction inside suites, so any customer on those stacks is lost (feature risk is confirmed, not hypothetical). The sub-$60/mo tools (LeaseScale, DealLink) anchor price near $20/lease. General LLMs let a motivated landlord self-abstract for about $0.
- Likely survivors: buyers who will not self-serve and want accountability; this is a service business, so growth is linear in founder time unless dates monitoring recurs.
- Earlier Kira "$2,500/mo" figure is unverified (sources conflict: CA$10k/yr vs $500/mo).
- Lumpy volume.

## Cheapest next experiment
Replaces the earlier version (3 free abstracts to 30 prospects, pass if 5 reply and 2 send paid batches), which needed a 17% reply rate and a paid close inside a week; both are unrealistic under the pessimistic funnel.

**7-day, $0 pre-sell test of Model A.**
- Day 1-2: build the 25-field template and 1-2 sample abstracts from public leases; pull 100 NYC targets (small commercial landlords, boutique property managers, brokerages) with name, role, link.
- Day 3-4: send 100 touches (about 40 LinkedIn, 60 email) with the message in Model A step 3: free one-lease sample plus two questions (how do you track dates, what would a missed date cost).
- Day 5-7: book calls, deliver free samples within 48 h, and on each call state the price ("20 leases, $1,500 flat, 7 days, calendar included") and ask for a written quote.
- **Pass:** at least 3 replies (3%) AND at least 2 calls held AND at least 1 prospect requests a written quote or invoice at $1,000 or more for a batch, AND at least 1 prospect gives a first-hand statement of what they pay or lose today (log the quote in this file).
- **Fail:** fewer than 2 replies out of 100, or 0 calls. Rewrite the message once and rerun on 100 new names; a second failure triggers the Model A kill criteria (park or reframe). Ambiguous (replies but no quote request): run 100 more touches before deciding, do not conclude from one batch of 100 (statistical noise: expected paid per 100 touches is 0.2).
- Cost: $0. Founder time about 20-25 h.

## Verdict
**DEMAND: moderate (low confidence; weak for the sub-$100 per-lease segment specifically).** Most decisive datapoint: a paid market exists (NYC lease administrators about $60-75k per Payscale and Salary.com, 2025-2026; LeaseScale posts $59/mo for 3 abstracts on Capterra), but credible alternatives price at $10-30 per lease or free, undercutting the $50-100 hypothesis by 3-5x, and no first-hand buyer evidence was obtainable. Moved to validated-desk on the 2+ independent money sources rule (salary data, LeaseScale listing); this is the weakest form of pass, so go straight to field validation. Suggest reframing the offer toward batch backlog cleanups (10-100 leases for a sale, refinance or diligence) and monitoring, not per-lease extraction.

Extra experiment steps: (1) pull a 100-name NYC broker and small property manager list from LinkedIn to test reachability; (2) in outreach, ask what they pay today and how they track dates, to capture first-hand quotes; (3) test a flat-fee 10-lease backlog price against per-lease pricing.

## Change log
- 2026-11-26: created from marketplace listings and vendor pricing pages.
- 2026-11-26: demand-validator pass. Added salary data, counter-evidence, reachability, draft scores for criteria 1, 2, 4, 6, verdict, status to validated-desk. Limits: Reddit, G2, Upwork, Fiverr blocked; no Semrush or Trends data; search-snippet based.
- 2026-11-26: business-model-designer pass. Designed Models A (flat-fee backlog cleanup, recommended), B (critical-date monitoring), C (marketplace per-lease); rewrote Business model candidates, Unit economics and Cheapest next experiment with pessimistic funnel math; drafted criteria 3, 6, 7. Status unchanged (validated-desk). All conversion and hours are assumptions; no first-hand buyer data.
- 2026-11-26: competitor-analyst pass. Expanded Competitors table, added Wedge, drafted criteria 5 and 8, verdict contested-with-gap. Corrected Kira pricing. Search-snippet evidence only; no traffic or review-text data.
