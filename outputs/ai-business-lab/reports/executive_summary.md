# Will merchants pay for a price review?

[English](executive_summary.md) · [简体中文](../zh/reports/executive_summary.md)

**12 December 2026** · Research complete. Sales have yet to begin.

**Keep full product development on hold.** If an approved channel can reach English-speaking Shopify merchants facing a supplier price change, test a **£59 manual review** over 14 days. Compare one supplier list with one store export, each limited to 250 rows. Return verified cost changes, ambiguous matches and reusable field rules. The merchant decides how to update prices. The proposal caps cash at £60 and labour at 12 hours. Execution still requires authorisation.

The main risk is that buyers expect someone to update the store. Merchants describe checking invoices, changing spreadsheets before editing the store and matching products from barcodes alone. One tender asked for quarterly updates. An earlier award of US$55 involved editing roughly 1,600 products. These show work and outsourcing. Willingness to pay separately for a read-only report remains unproven.

[D226](https://community.shopify.com/t/how-do-you-manage-pricing/408441) · [D225](https://community.shopify.com/t/importing-products-using-the-upc-to-overwrite-not-the-handle/405628) · [D196](https://www.freelancer.com/projects/data-entry/convert-vendor-csvs-shopify) · [D197](https://www.freelancer.com/projects/data-entry/edit-pricing-shopify-site-for)

## Three candidates and the missing evidence

| Priority | Candidate | Closest signals | Test offer | Main reason to stop |
| --- | --- | --- | --- | --- |
| 1 | [Supplier price review](../opportunities/detailed_reports/01_SKU.md) · 76 | Five of 22 mention price differences or matching, including three tenders. | £59 over 14 days, up to £60 cash | A free tier imports 1,000 rows monthly. Another read-only product costs US$15 a month. Simple comparisons have little pricing power. |
| 2 | [Training expiry register](../opportunities/detailed_reports/02_CERT.md) · 75 | Ten of 15 need expiry rules, including four tenders. | £119 over 10 days, up to £55 cash | Free tools support 20 courses. Buyers would need exceptions and an existing layout they want to keep. |
| 3 | [Customer statements](../opportunities/detailed_reports/03_STORE.md) · 71 | Only one of 15 explicitly requires customer-specific formats. It came from a technical provider. | ¥399 over 12 days, up to ¥455 cash, about £50 | Reports of payments for full suites do not establish demand for one template. High platform fees could erase the margin. |

Ten of 24 candidates scored 65–79 and require more evidence. The other 14 scored below 65. New competitor evidence reduced the first candidate's differentiation score from 10 to 6 and total from 80 to 76. Removing the tender signal puts customer statements at 71 and the other two at 69. These differences are too small to choose a winner.

The price review can be completed in one session without store access. Decline unsafe matches before delivery. If a training partner can make introductions and accept synthetic employee rows, start by asking about training instead.

[Rankings and 144 rationales](../opportunities/rankings.md) · [52 evidence checks](../opportunities/red_team.md) · [Sensitivity](../opportunities/sensitivity.csv)

## Labour and acquisition time drive the economics

![First-order contribution under three cost assumptions](assets/unit_contribution.png)

The price review assumes three buyers from 20 qualified quotes, three hours and £6 spent acquiring the batch, 45 minutes of delivery and support per buyer and labour at £20 per hour. With standard UK card pricing and a 5% refund allowance, **£17.67** remains per order before fixed costs and development amortisation. Payment eligibility, card type, tax and actual refunds are unverified. [E050](https://stripe.com/gb/pricing)

- **Include unsuccessful leads.** At 15 minutes per quote, contribution falls to £4.33. Six hours per batch loses £2.34 per order. A £25 acquisition cost ceiling allows 207 minutes for the batch, or 10.35 minutes per quote.
- **Training offers more margin** but adds acceptance delays and misclassification risk. For customer statements, replacing a 0.8% direct charge with a 20% platform fee turns £4.39 into a loss of about £4.03. Repeat purchases remain speculative.
- **Separate revenue and surplus.** A £1,000 monthly top line requires 17 price-review customers. Clearing £1,000 after assumed costs requires 63, above the 56-customer capacity at 100 working hours. Test higher pricing, shorter reviews or repeat partner purchases before raising the target.

[Workbook](../strategy/decision_model.xlsx) · [Thirty scenarios](../strategy/business_model.md) · [Acquisition time limits](../validation/channel_limits.csv)

## Evidence quality

There are **226 demand records and 155 contextual records** across 376 URLs. Deduplication identifies source pages, tenders and reviews. A person can appear more than once. Of the demand records, 205 have traceable grade B statements and 21 are weaker. The strict sample of 127 excludes weaker sources, missing or index-only dates and outsourced tasks. Twelve mention related payments, eight report willingness or a budget and 22 are tenders. No sale of the proposed service has been verified.

Location remains unresolved for 138 English-language and 19 Chinese-language records. The rest suggest mainland China (28), the UK (26), the US (6), Canada (4), Australia (3), Italy (1) and the Netherlands (1). Market context cannot establish residence. Verify payments, legal constraints and channels separately by region.

[Evidence](../research/evidence_index.md) · [Strict sample](../research/strict_sample.csv) · [Regions](../research/market_research.md) · [Method](../research/methodology.md)

## Decision on day 15

1. **Get permission.** Confirm the business entity, payment setup and channel. Respond only to requests or authorised introductions. Try a free solution first. Quote for unresolved conflicts and pause if there is no eligible channel.
2. **Continue manually only if all checks pass.** From 20 qualified quotes, require three independent new buyers who pay in full, accept and receive no refund. At least two must reuse the result independently on another batch, one with a newly arrived file. Two must describe a resulting action. Median delivery and support must stay within 45 minutes, acquisition cost within £25 and average contribution at or above £10. Require no quality incidents or unresolved disputes.
3. **Stop or wait.** Stop after 20 offers with at most one net payment, non-positive contribution, a silent mismatch or a data boundary violation. Wait with two payers, short observation windows, unsettled payments or replays of old files only. By day 30, require a second channel and a repeat payment before considering internal tooling.

[Day 14 and day 30](../strategy/final_recommendation.md) · [Experiments](../validation/top_3_experiments.md) · [Interviews and acceptance](../validation/field_guide.md) · [Contents](../README.md)

This study used public sources and local analysis only. There were no contacts, registrations, payments, publications, customer files or product deployments. Experiment spending and revenue were both £0.
