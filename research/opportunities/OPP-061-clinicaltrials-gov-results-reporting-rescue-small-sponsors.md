# OPP-061 - ClinicalTrials.gov results-reporting rescue for small sponsors and investigator-sponsors

- **Status:** signal
- **Score:** unscored (ranker) - **Gates:** capital pass (laptop, free registry); regulatory CONDITIONAL (data-entry service only, never legal or regulatory advice; sponsor remains the legally Responsible Party); licensing pass
- **Created:** 2026-11-27 - **Last updated:** 2026-11-27 - **Source agent(s):** market-scout (biotech focus)

## Who & what pain
Buyer: small biotechs, academic investigator-sponsors, and small device/drug sponsors who received FDA's March 30, 2026 reminder about missing results on ClinicalTrials.gov, or who have trials past the 1-year-after-primary-completion results deadline. Job: turn a clinical study report or statistical tables into the structured results modules (participant flow, baseline, outcome measures, adverse events), pass the NLM QA review loop, and fix registration records. Today: in-house coordinator time, a university regulatory office, or ad hoc consultants. Cost of the problem: civil money penalties up to $10,000/day on paper, plus funding and reputational exposure.

## Evidence (always link; never invent)
| Date | Source | Type | Quote or datapoint | Link |
|------|--------|------|--------------------|------|
| 2026-04 (search summary of law-firm alert; page not opened) | Greenberg Traurig alert | pain/tailwind | FDA sent reminders (Mar 30) to 2,200+ sponsors and researchers covering about 3,000 registered trials appearing to lack required results | https://www.gtlaw.com/de/insights/2026/4/fda-sends-notices-to-more-than-2200-sponsors-regarding-unpublished-clinical-trial-results |
| 2026-06 (search summary; page not opened) | Foley practical guide | pain | Advises designating a ClinicalTrials.gov coordinator "even on a part-time basis" and auditing active trials for due results | https://www.foley.com/insights/publications/2026/06/clinical-trial-transparency-enforcement-a-practical-guide-for-sponsors-and-research-sites-after-fdas-april-2026-reminders/ |
| undated (search summary) | UCLA CTSI ORA | pricing | Per-study fees: $1,500 registration, $2,500 results entry by staff, $1,000 guided entry | https://ctsi.ucla.edu/articles/simplify-clinicaltrialsgov-registration-and-results |
| undated (search summary) | FDA notices table | pain | Formal Notices of Noncompliance dated 2025-2026 exist (examples named in snippet: Addex Pharma, Duchesnay); unverified whether table is current | https://www.fda.gov/science-research/clinical-trials-and-human-subject-protection/clinicaltrialsgov-notices-noncompliance-and-civil-money-penalty-actions |
| undated (search summary) | OMB burden estimate quoted by UW | cost | Results reporting estimated 10-45 hours per study | https://uwclinicaltrials.org/?p=1298 |

Evidence quality: all from search snippets, no page read; no first-hand buyer quote.

## Demand signals
Public lead list is derivable from the registry itself (completed trials, results not posted, small sponsor). Amass TrialCore was not available as a callable tool in this session, so list size is unverified. Institutional price anchors of $1,000-2,500 per study suggest a $750-2,000 external price.

## Competitors
| Name | Pricing | Strength | Weakness / gap | Link |
|------|---------|----------|----------------|------|
| University regulatory offices (UCLA ORA; UW free) | $1,000-2,500/study or free | Internal trust | Only serve their own faculty | see above |
| Citeline TrialScope Disclose | enterprise, unverified | Large-sponsor software | Overkill for 1-5 trials | https://www.citeline.com/en/disclose-roi-calculator |
| CROs / medical writers | unverified | Full service | Minimum project sizes, unverified | n/a |

## Business model candidates
Flat fee per study ($750-1,500) for results-module entry plus QA-comment responses, from sponsor-supplied tables; cleanup of old records. Path: service -> checklist/template pack -> compliance-tracker for sponsors with multiple trials. First 30 days at $0: learn PRS data elements from NLM public documentation, build a sample results record from a public completed trial, email 50 small sponsors from the registry.

## Unit economics (assumptions)
10-25 hours per study first time, falling with templates; at $1,000 that is $40-100/hr initially. Margin high (no COGS). Limits: needs sponsor stats outputs; cannot create analysis. AI leverage: table-to-structure extraction with human check.

## Scorecard
Unscored (ranker).

## Risks & red-team notes
- FDA letters were voluntary reminders; formal penalties appear rare (one undated source says none assessed). Urgency may be weaker than the headline.
- Liability: wrong data is a misstatement under the sponsor's name; need written sponsor sign-off, confidentiality terms, and error-limited contract. No E&O quote obtained.
- Scope: never advise on whether a trial is an "applicable clinical trial"; that is legal/regulatory advice (flag UPL-adjacent). Frame as data entry from sponsor determination.
- Nursing license not needed or used; no scope-of-practice issue. Nursing background gives modest AE-terminology literacy only.
- Confidential trial data handling (no consumer AI tools on unpublished data).
- Likely buyer is a coordinator, not a decision-maker with budget; unknown.

## Cheapest next experiment
Pull 100 small sponsors with completed trials lacking results from the public registry (manual search, $0), email a 3-line note with one free "gap check" of their record against public rules. Pass: 5 replies, 2 calls, 1 written quote request at $750+ within 7 days.

## Change log
- 2026-11-27: created by market-scout.
