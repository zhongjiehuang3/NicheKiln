# NicheKiln · Business opportunity research

[English](README.md) · [简体中文](zh/README.md)

**12 December 2026** · Research complete. No sales or outreach. Keep product development on hold. The proposed first test is a £59 manual supplier price review for English-speaking Shopify merchants, subject to permission.

## Start here

| Question | Read |
| --- | --- |
| What should we test first? | [Two-page decision brief](reports/decision_brief.pdf) · [Executive summary](reports/executive_summary.md) |
| Where could the first buyer come from? | [14-day and 30-day decisions](strategy/final_recommendation.md) · [Field guide](validation/field_guide.md) |
| Why 76 points? | [Ranking and rationale](opportunities/rankings.md) · [Scoring method](opportunities/scoring_model.md) |
| Which market should we try? | [Market comparison](research/market_research.md) · [World Bank indicators](research/regional_indicators.csv) |
| Can I verify an assertion? | [Evidence register](research/evidence_index.md) · [Date and excerpt checks](research/verification_log.csv) |
| How sensitive are the assumptions? | [Interactive workbook](strategy/decision_model.xlsx) · [Cost and sensitivity analysis](strategy/business_model.md) |
| When should a pilot stop? | [Three proposed experiments](validation/top_3_experiments.md) · [Metrics](validation/validation_metrics.md) · [Channel limits](validation/channel_limits.csv) |
| What has been checked? | [Tasks](TASKS.md) · [Decisions](PROGRESS.md) · [Access limits](research/access_limits.md) · [Quality checks](reports/quality_checks.md) |

Keep the folder structure intact. Markdown tables require a compatible reader. D and E identifiers link to external sources. The English tables retain verbatim excerpts, queries, source names and original titles. The Chinese edition in `zh/` preserves the source snapshot.

## Top ten investigations

| Rank | Opportunity | Rank | Opportunity |
| --- | --- | --- | --- |
| 1 | [Supplier price review · 76](opportunities/detailed_reports/01_SKU.md) | 6 | [Batch picking for custom orders · 69](opportunities/detailed_reports/06_PICK.md) |
| 2 | [Training expiry register · 75](opportunities/detailed_reports/02_CERT.md) | 7 | [Room inventory at checkout · 68](opportunities/detailed_reports/07_RENT.md) |
| 3 | [Customer statements · 71](opportunities/detailed_reports/03_STORE.md) | 8 | [Photo migration checks · 67](opportunities/detailed_reports/08_MIG.md) |
| 4 | [Goods receipt labels · 70](opportunities/detailed_reports/04_LABEL.md) | 9 | [Construction photo handover · 66](opportunities/detailed_reports/09_JOB.md) |
| 5 | [Craft repricing · 69](opportunities/detailed_reports/05_CRAFT.md) | 10 | [Settlement reconciliation · 65](opportunities/detailed_reports/10_PAY.md) |

Scores prioritise investigation. None of the candidates has an independent paid order at the proposed price and scope. Prices, conversion, maintenance, labour and repeat business are adjustable assumptions.

## Reusable data


1. [381 Article JSONL](research/sources.jsonl) The primary key is source_id. D001 to D226 are the original demand pages, and E001 to E155 are the background pages for products, regulations, channels, statistics, etc. Each number can be traced to a URL, date or date gap, the time of the abstract, summary, limitation, and grade.5 links support both user statements and product pricing, and demands are not double-counted.
2. [226 items required CSV](research/raw_demand_signals.csv) Connect to D by demand_id, connect to cluster_id [Main task cluster](research/demand_clusters.json) And [Candidate Opportunity Table](opportunities/opportunity_database.csv) of opportunity_id. Each requirement is assigned to only one master task. The number of original pages cannot be considered as a natural number or market share.
3. [Strict subsample](research/strict_sample.csv) It is the 127 line.core_signals and n_core are B-series, which measure the degree of specificity of the original text. Whether the original text includes the step to be sold, see separately [First three fits](research/pilot_evidence_fit.csv) K, O, S.Core actions, adjacent tasks, prices or resolved contradictions cannot be confused with payment types.
4. [Sensitivity of score](opportunities/sensitivity.csv) Connect using the same code.[Financial inputs](strategy/scenario_inputs.csv) and [Financial results](strategy/financial_scenarios.csv) Connect one-to-one with opportunity_id and scenario. The price of the ticket is in local currency and the uniform cost is in pounds sterling. The rate input is decimal, the output gross_margin_pct is a percentage value. CSV is saved as UTF-8 BOM.The empty value represents not being obtained, and 0 is a meaningful value.
5. [Keyword log](research/search_log.csv) Record the number of queries and returns.[Not read the main text](research/open_failures.csv) Including retry. The original website should be updated over time and should be integrated with the new website [Access aperture](research/access_limits.md) Use. The text match results do not confirm the authenticity of the statements or guarantee that the link will be available in the future.

## Local Inspection and Search

Execute in this directory. The tool depends only on the standard library for Python 3.9 and later. Do not run it when you just want to read the report.

~~~sh
python3 tools/validate.py --integrity
python3 tools/lookup.py D225 E146
python3 tools/lookup.py --topic SKU --fit K
python3 tools/lookup.py --market CN --pay P --format jsonl
python3 tools/lookup.py --strict --contains price
python3 tools/recalculate.py
python3 tools/pilot.py
~~~

[Find the tools](tools/lookup.py) Filter by number, market, payment type, strength of evidence or keyword. When using --format jsonl, the standard output is one result per row, and the match number is sent separately to the standard error.[Validator](tools/validate.py) Verify the clustering, threshold, scenario, link, and financial tables of this fixed snapshot, --integrity simultaneously [SHA-256  list](MANIFEST.sha256).The summary should be different after the document has been changed. Local validation does not re-visit the website.

### Measure your own costs

In the workbook's "Decision" D 4, enter 1, 2, or 3."Parameters" G 4  modify the hourly rate, I 4  modify the total monthly hours. The blue letters on the yellow background are input, the other values are linked by formula. Enter the cost at zero in 0, leaving the field empty will prompt you to fill it in. First-order contributions are displayed to three decimal places, rounded to the nearest decimal, and actual payments are based on channel invoices. The workbook will not be written back to CSV.

To recalculate in bulk, first remove the [scenario_inputs.csv](strategy/scenario_inputs.csv) Copy changes to another working directory and use them again [Measurement tools](tools/recalculate.py) Specifies the name of the --input and --output files that do not yet exist. The test log is used for true zero transactions and cannot be replaced by a positive scenario. After copying the two blank tables to the independent test catalogue,[Testing tools](tools/pilot.py) You can point to this directory with  --folder. See [Full record notes](validation/validation_metrics.md).

## How to continue the next round

Look [Next round of research manuals](research/next_round.md).[Rearrange tool](tools/rescore.py) A new round of candidate lists, checklists and four sets of rankings could be generated from raw evidence and manual scoring, without modifying the current version.

- Copy to the new date directory first, and keep this snapshot and checklist. In the new directory, record the start time, the issue to override, the allowed data sources, and the counter examples to look at. It cannot be automatically considered current because of the last link.
- The new demands are from D227, and the background sources are from E156, with the old numbers no longer used. The original language and time are checked, followed by the subject number, the same application, the same comment, the abstract and the reproduction. The new data is only entered in the retrieval or failure log when the body cannot be located. Retains conflicts and resolved leads.
- Updated the hierarchy of principal tasks, payments and evidence, with justification and citations written item by item by six-dimensional anchors. The original allocation, adjustment, cause and new allocation are written into the progress log. Updates to the sensitivity table and top ten topics. Changes in financial assumptions should be retained in the new version and recalculated to the same scale. The number of snapshots in the validation procedure is the return baseline for this version, and the expansion requires updating expectations in the copy and manual review.
- Only after explicit authorization can the corresponding real external action be undertaken. The first round is calculated from the date of approval, on the basis of the locking sample and failure cost, respectively. No automatic communication, payment, tracking or deployment after suspension. Insufficient information or new batch not yet received, remained pending.
