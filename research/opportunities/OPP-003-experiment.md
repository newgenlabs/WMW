# OPP-003 Field Experiment: Lease abstraction, small NYC landlords and brokers

Created 2026-11-26. Planner: field-experiment-planner. Founder: New York, $0, solo, no domain edge. Cost cap: about $20/mo (paid no-training LLM) plus a paid second reviewer only if a pilot is won. Desk status: validated-desk, low confidence. Day-30 odds of a first paid batch: **15-30%** (red-team figure; counts only touches sent by day 14). Most likely honest outcome: a fast, cheap "no" or "iterate".

## 0. Hard guardrails (red-team conditions)
1. No client or prospect lease goes into any free or training-eligible LLM. Before the first real lease, use a paid tier or API with training off and retention minimal; name it in the NDA. Until then only public leases are processed.
2. Marketing samples come from public leases only (SEC EDGAR exhibits: search full-text for "lease" in exhibit 10.x of REIT or retail filers). **Unverified:** sec.gov was unreachable this session. Before use, the founder must read the SEC reuse and copyright notice, confirm the exhibit is publicly filed and not under a confidential-treatment redaction that conflicts with use, and keep the accession number and URL on each sample. Label samples "public SEC filing, abstracted as a demo". If doubtful, skip it. Sample leases are not NYC small-landlord style, so say so.
3. Extraction only. Fields are quoted or paraphrased with page cites. No view on what a clause means, which amendment prevails legally, or what a party should do. Footer on every deliverable: "Data extraction only. Not legal advice. Verify against the original."
4. Pilot accuracy bar: under 1% error on dates, rent, and options, via double pass (AI draft, founder check against cited page, second reviewer on the first 2 paid batches). Do not claim "every field verified" unless it is true.
5. CAN-SPAM: truthful From and Subject, physical mailing address in every email, working one-click or reply opt-out honored within 10 business days, a suppression list kept. No LinkedIn automation, no Google Maps scraping, no bought lists. Manual list-building only.
6. Avoid sale, refinance, and diligence batches until there is an audited track record. No fake testimonials, no fake scarcity, no claims of customers you do not have.

## 1. Hypothesis
At least **3 of 100** NYC small commercial landlords, property managers, or brokers contacted will reply; at least **2** will hold a call; and at least **1** will request a written quote or pay a deposit for a flat-fee batch ($1,500 for 20 leases, $75/lease) or a $300 paid pilot of 4 leases, within 21 days. Falsified if fewer than 2 replies per 100 on two rewrites, or no one will pay $1,000+ for a batch.

## 2. Target list: 100 names, free, manual
Segment (narrow on purpose): owners and managers with roughly 15-40 commercial leases, no lease software, and no obvious in-house lease admin. Prefer a recent trigger such as a new acquisition or a manager change. Brokers are a referral channel, not the main buyer.
1. Sources (record URL for each row in a Google Sheet: name, firm, role, source, public email or form, date, status):
   - NYC ACRIS and NYC Open Data (PLUTO, HPD registrations lists owner/agent names) to find owners of mixed-use or retail buildings. Public data; use it only for finding businesses, not private individuals' home contacts.
   - Firm "team" and "contact" pages from web search: `"commercial property management" Brooklyn OR Queens OR Bronx "retail" site:.com`, `"property management" "retail" "office" "New York" "our portfolio"`, LinkedIn company search (manual, free) for "property management" under 50 staff in NYC.
   - Broker pages (boutique retail and industrial brokerages), local BID and chamber member pages, REBNY and Building Owners associations' public member pages if visible (do not scrape behind logins).
   - Manual LinkedIn people search, titles: "Property Manager", "Asset Manager", "Owner", "Principal", "Lease Administrator" plus "NYC". Read-only; connect by hand, max about 20 per day.
2. Apollo (180 credits): use only after the list is down to about 60 firms with a named decision maker and no public email. Reveal at most 1 contact per firm, cap 60 credits for round 1, keep 120 for round 2. Log credits used.
3. Tag each name: portfolio size guess, trigger event, segment (owner / PM / broker). Aim for at least 60 owners or PMs.

## 3. Outreach assets
Send manually, 20-30 emails per day from a normal mailbox. Every email ends with: `[Name], [business or personal physical mailing address]. Not interested? Reply "no" and I will not write again.`

**Variant A (sample offer, plain)**
Subject: Lease dates for your NYC properties
Hi [first name], I abstract commercial leases into a spreadsheet and a critical-dates calendar (renewals, options, notice windows, rent steps), with page cites so each item is checkable. I am new at this, so I am offering a free sample on a public lease first (attached) and a paid 4-lease pilot at $300 if useful. Two quick questions: how do you track lease dates today, and what has a missed date cost you? 15 minutes this week? [footer]

**Variant B (pain question, no pitch)**
Subject: Quick question on option and notice dates
Hi [first name], I am researching how small NYC landlords keep track of option, renewal, and escalation dates across 15-40 leases. Do you use a spreadsheet, a PM system, or your attorney? I will share what I learn from 10 owners. No sales call needed, a two-line reply helps. [footer]

**Variant C (trigger, for new acquisitions or manager changes)**
Subject: Inheriting leases at [address]
Hi [first name], I saw [public fact, e.g. recent sale or new management listing]. When a portfolio changes hands, the leases usually sit in a folder. I abstract them into a dates calendar, extraction only, no legal advice, using a paid no-training AI workflow plus a manual check against each page. Happy to do one public-lease sample so you can judge the format. Worth 15 minutes? [footer]

Follow-up (day +4, once only): two lines, restate the question, repeat opt-out. LinkedIn: connection note under 200 characters stating who you are and the question, no pitch until they reply.

## 4. Discovery interview guide (15 min; log verbatim quotes)
1. (2 min) Role, number of leases, how many commercial tenants, where leases live.
2. Past behavior: "Tell me about the last time a renewal, option, or rent step date came up. What happened?" "When did you last read a full lease start to finish, and why?"
3. Tracking today: "How do you track critical dates now (spreadsheet, PM software, attorney, memory, calendar)? Who does it? How many hours a month?"
4. What they pay or lose: "Do you pay anyone (staff, paralegal, VA, offshore, software)? How much? Ever missed or been late on a date? What did it cost?"
5. Workaround: "Have you tried ChatGPT or an abstraction tool? What happened? What did you try?"
6. Trigger: "Any batch of leases you need organized in the next 90 days?"
7. Price reaction (state plainly, then stay silent): "A 4-lease paid pilot is $300. A 20-lease batch is $1,500 flat, 7 days, calendar included. What is your reaction?" Then: "Would you send a purchase order or deposit this week? What would stop you?"
8. Close: "Who else handles this? Can I ask for one intro?" Record whether they asked for a quote (strong signal) or said "interesting" (weak, does not count).

## 5. One-page offer
**Lease Dates Cleanup, NYC small commercial portfolios**
- What you get: for each lease, a 25-field abstract (parties, premises, term, rent steps, options, notice windows, deposits, CAM and expense terms), each with a page cite; one rent and critical-dates spreadsheet; a 12-month alert calendar.
- Method (stated truthfully): AI draft on a paid, no-training service; every date, rent, and option figure checked against the cited page by the founder; second reviewer on the first batches. Target error rate under 1% on those fields, measured and reported to you.
- What it is not: extraction only, not legal advice, no interpretation of which amendment controls. Your attorney remains responsible for legal review.
- Pricing: Paid pilot, 4 leases, $300, 5 business days. Batch, 20 leases, $1,500 flat, 7 days. Pilot fee credited toward a batch within 30 days. Refund of the pilot fee if error rate on dates, rent, or options exceeds 1% on your own check.
- Confidentiality: NDA signed before documents are shared; no free or training-enabled AI; files deleted 30 days after delivery on request; subprocessors named.
- Founder is new: no references yet. First two clients get a fixed price and an accuracy report instead of a testimonial.

## 6. Pre-sell mechanism
1. Free step: a public-lease sample plus the interview. No free work on a prospect's real lease unless the paid no-training tool is already set up and an NDA is signed (max 1 lease, only if they ask).
2. Paid pilot: $300 for 4 leases via Stripe Payment Link (or PayPal.me, Gumroad as fallback), created before outreach. A $50 deposit is the minimum acceptable "real money" signal for those not ready for $300; refundable if you cannot start in 7 days.
3. Batch: $1,500 invoice (50% deposit to start). Do not start any paid work until money has cleared and the NDA is signed.
4. A written quote request counts as "soft pass"; only cleared money counts as "hard pass".

## 7. Pass / fail thresholds (fixed now; do not edit during the run)
Run: 100 touches by day 7, 100 more only if triggered below. Results read at day 21.
| Metric | Fail | Iterate | Pass |
|---|---|---|---|
| Replies per 100 | under 2 | 2 | 3 or more |
| Calls held | 0 | 1 | 2 or more |
| Calls with a first-hand "I pay or lose money today" quote | under 2 of first 10 calls | 2-3 | 4 or more |
| Quote requests at $1,000+ batch or $300 pilot | 0 | 1 | 2 or more |
| Cleared money (deposit, pilot, or batch) | $0 | $50 deposit only | $300+ |
Decision rule:
- **Scale:** at least Pass on replies, calls, and quote requests, AND at least one paid pilot or deposit cleared. Next: deliver pilot under the 1% bar, then 200 more touches plus referral asks to lease attorneys and brokers.
- **Iterate:** any Iterate column or replies but no quote. Rewrite subject and the segment once, rerun on 100 new names. Test the pilot price ($300) against a $150 two-lease pilot.
- **Kill or park:** two rounds of 100 with under 2 replies each, or fewer than 2 of the first 10 calls report paying or losing money, or 3 explicit refusals citing "ChatGPT or a tool is enough". Record in the opportunity file and set status rejected.
- Accuracy rule (post-sale): any pilot with over 1% wrong on dates, rent, or options pauses sales until fixed; two misses in a row ends the offer.

## 8. Daily log (founder fills in)
| Date | Touches sent | Channel (email/LI) | Replies | Opt-outs | Calls held | Quote requests | Money cleared ($) | Apollo credits used | Hours spent | Key quote or objection | Next action |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | | | | | | | | | | | |
| D2 | | | | | | | | | | | |
| D3 | | | | | | | | | | | |
| D4 | | | | | | | | | | | |
| D5 | | | | | | | | | | | |
| D6 | | | | | | | | | | | |
| D7 | | | | | | | | | | | |
(Extend to D21.) Also keep: the target sheet, suppression list, interview notes with verbatim quotes, and EDGAR sample source URLs.

## 9. Results (fill in at day 21)
- Totals: touches __ ; replies __ ; calls __ ; first-hand pay/loss quotes __ ; quote requests __ ; money cleared $__ ; credits used __ ; hours __
- Verdict (scale / iterate / kill): __
- Buyer quotes (what they pay today, how they track dates, price reaction): __
- Surprises and segment signal (owners vs PMs vs brokers): __
- Pilot accuracy, if any (errors on dates/rent/options out of total): __

## 10. After results
Update OPP-003 evidence table with logged quotes, set status to `validated-field` (Pass) or `rejected` (Kill), and ask the ranker to rerun. Iterate keeps `validated-desk`.
