# Scope of review and remaining uncertainty

[English](quality_checks.md) · [简体中文](../zh/reports/quality_checks.md)

The search and validation date is 2026-12-12. Public research only checks visible text, date, source relationship and algorithm. One page could not be read to prove the identity of the person, the back office loss, the execution of the quotation or the net profit.

## Evidence

| Inspection | Results | It still doesn't mean anything |
| --- | --- | --- |
| [Original records](../research/sources.jsonl) | 226 requirements, 155 items of other information, with 381 rows and 376 URLs.5 application pages provide both evaluations and background with only one D number. | Not equal to 376 businesses. Different posts may also come from the same operator. |
| [Page Syndication Check](../research/verification_log.csv) | The 380 line record compares the links to the original text and the rows in which the content is returned in public this time. A blank and quotation mark, with an automatic community summary, goes back to the text below. There is another institutional interface. | Text matching does not verify the authenticity of statements. The page may be updated or a different price may be shown elsewhere. There is no permanent web page, contact person or all comments. |
| Date | 182 rows have the corresponding date text on the original page, 13 rows from the public index of the same address, 3 behavioral time stamping on the same page, and 182 lines are inaccurate to the day. E145 separate column database update date. The date may be the date of comment, the date of issuance, the date of verification, the date of embarkation or the date of update. | Date text does not guarantee the first time of publication. Explanation by date_note that the date of search is never used as the original date of publication. |
| [Strict sample](../research/strict_sample.csv) | 127 excludes C, no exact date, only the index date and Freelancer. Includes the self-statement of the relevant payments under 7, the intent under 4, the indirect effect of 23, the price resistance under 7 and the unknown under 86. | The rigorous sample still differs from region, age, platform and self-platform. It is not possible to calculate the overall rate of payment. |
| [Regional data original response](../research/wdi_response.json) | Compared to World Bank indicators, countries and years.11 of 2025 in 3 year 33 response is consistent with the regional table. | International dollars are used only as an environmental background and cannot be considered a subscription price, exchange rate or the number of people to be served by this product. |
| Key evidence back | D225 matches the bar code, D226 changes the invoice, D196 updates quarterly, D197 historically selected and D216 client-specified formats are returned to the original text. The E146, E149, E151, E152 page is read again to the amount or price. E147 and E148 have a readback error, and two other open category links have been successful. | A record of failures was kept. No real-time requests were launched for all web sites, and no attempts were made to log in, install or bypass restrictions. |

The D055 and D168 pages are also linked to the same day when the date is reviewed. The date of the header zero is now positioned in the index, neither of which has been placed in a strict subset. Changes to the source page should be preceded by short summaries and language. Degraded or marked as not being reviewed if found, no alternative evidence may remain at the source.

## Ranking and Reverse Review

- Demand keys, standardized forum theme numbers, commissioning paths, short weights. Each demand is given only one main task. Reaggregate groups B according to the original table, rigorous sample, date, channel, type of payment and regional composition.
- Each 24 direction has the 6 sub-justification and original page references, rechecking the sub-ceiling, total sub-threshold threshold, splitting order and 3 set of pressure results. The weight is 25, 25, 20, 15, 10, 5.See changes between initial and final rankings [Decision-making history](../PROGRESS.md).
- [Compatibility review](../opportunities/red_team.md) Covers the first three full 52 bars, which contain the core actions 5, 10 and 1.Both the subgroup and the six-dimensional score are analytical judgements, with no second reference calibration. First change in fee proof power for exclusion packages. Inputs cannot be determined by one or two gaps alone.

## Calculator and File

| Project | Actual verification |
| --- | --- |
| CSV Model | [Original Calculator](../tools/recalculate.py) Use the decimal number to produce a field-by-field comparison of the results with the accompanying 30 line.[Independent Validation](../tools/validate.py) Each group of 36 items is calculated using fractions, including cost items, gross profit, LTV, flattening, capacity, critical prices and four pressures. The difference between the amount and the ratio is half of the output unit, with a precise match between the number and category. Three channels of time and boundaries are considered separately. |
| Workbook | 3-class switch completed in spreadsheet computing engine. The 30 group x 31 item calculation and the 30 group x 10 summary references per round. Reset the client time, hourly pay, blanks and zero-sum transactions, and then rerun once he recovers. Checks the error values, the rendering of three tables and the output file cache. Do not run individually in Microsoft Excel, Numbers or WPS. |
| Show precision | The base first list is £17.665 on Decimal. The book contribution is three and the report is rounded to £17.67 on a decimal basis. Summarizing and levelling does not use rounded single-time displays. The experimental finance was actually based on the billing. |
| Testing tools | The 49 simulator check consists of three thresholds, an empty log, refunds, pending, insufficient quotations, historical releasing only, seven days window, date sequence, negative numbers, lack of cost, duplicate numbering, zero transaction and channels for not bringing quotations. The border test first omits the trial cash for £6, and then completes the 207 minutes to meet CAC, 208 minutes exceeding. Fiction calculations are used only for program tests and are not written in research or user records. |
| Reordering | The results of the regenerated rigorous sample, grouping and sensitivity are consistent with the snapshot. Remove a copy of the isolation and restore a true record, and review lists are reduced and increased, respectively. It is also observed that existing catalogues, cross-border scores are not covered and credible moratoriums with high scores are not covered. |
| Briefing | Page by page, check title, Chinese currency, tables, pictures and page numbers.11 links are consistent with the source account. The initial title font is not marked with a pound sterling symbol and has been changed to Chinese currency and rechecked. |
| Reference and Directory | All Markdown extra-chains and numbering match the source table. Checks the existence of local relative links. The header, format and primary key of the data file are checked separately. Compressed packages exclude system files, personal paths, caches, original workspaces and intermediate test materials. |

## Fixed snapshot recurrence

Runs the following read-only command for ani-business-lab root directory after depression.--integrity compares the summary of the delivery documents, and the list itself is not included in the list. The check can only detect changes in content, not electronic signatures. The tools do not reread external websites, authenticate advertising content or actual collections.

~~~sh
python3 tools/validate.py --integrity
python3 tools/recalculate.py
python3 tools/lookup.py --topic SKU --fit K
python3 tools/pilot.py
~~~

The default output for all three experiments was not started. Manual determinations still include delegation of authority, industry compliance, qualified quotations, same enterprise or not, actual withdrawal period, quality, sub-budget, channel cost sharing and removal of information. External licences, genuine payments and retentions are still subject to independent verification.
