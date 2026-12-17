# How to keep the new cycle comparable

[English](next_round.md) · [简体中文](../zh/research/next_round.md)

The process is used for manual review and re-examination. No periodic tasks are scheduled. Original snapshots are kept separately and anonymous data tested by users are separated from open sources.

## First of all, three issues that change order

| Presumption to be overridden | What to find | What happens when you find out? |
| --- | --- | --- |
| Businessmen are willing to buy a single price adjustment review | The most recent assignment was to explicitly submit only the discrepancy forms, exception statements and not the need to log in. English search terms available | The objective of the reconciliation is whether the procurement cost or the retail price is used and traded independently. If you're going to write it down, you'll pay less, you'll divide or you'll get a discount |
| The small team is willing to pay for the old training forms | Existing working books and agency custom exceptions for 10 to 49 teams. It's not like you're going to have to go to the hospital, but you're going to be able to find out what happened | Whether the free form has been met and whether the buyer simply reminds the service. Not to take over the current range if trust person information or legal qualifications are required |
| The continental wholesalers have repeatedly submitted documents in different formats | Billing in client-specified format, monthly liner template, standard version of ERP rejected downstream | At present, the closest is the recitation of technology. Priority is given to identifying buyers, the cost of a recent re-engineering exercise, and the actual cost of the same version and platform. Separate software annual fee from template fee |

If a candidate for a new free equivalent scheme emerges, then the manufacturer's original page, current version, restrictions, prices and users are actually used. Repeated news, use of different languages, collection of developers, proposal for job seekers without increasing the number of independent buyers.

## _Other Organiser

Runs from a full depressor directory. The example directory name can be changed by itself, and the tool is written only to new directories that do not exist, without a network.

~~~sh
python3 tools/rescore.py --out ../next-inputs
~~~

Verify and edit the three entries in the new directory. The other tables are derived results. The new batch also maintains keyword logs, unsuccessful visits, original language and dates visible at reading, and should not use testing to fill evidentiary gaps.

1. **research/sources.jsonl** Every line. Follow all old IDs and old source_keys. New demand starts with D227, background with E156.Enter the new batch with the only internal key. Strictly retain original URLs, names, open shorts, job positioning, dates or gaps, search days, supporting judgement and unverifiable content. The original changes are to be kept in the old and new snapshots. It is prohibited to use the words “by contrast” in the last round to represent a new verification.
2. **research/raw_demand_signals.csv** Each D-numbered article happens to be a primary task. Copy a list, the text is saved by UTF-8.The currency, date, subject matter, payment code, original language of the source and demand must be consistent. B-specific statements are separated from C-deficit material. The new type of issue increases only group records and does not automatically increase scores.
3. **opportunities/opportunity_database.csv** Each direction in a row. Press [Rating Model](../opportunities/scoring_model.md) Revision of six scores, rationale and credibility. Each reason is numbered by one or more actual sources, such as "〔D225 E146〕”.Each group has at least one reason to cite the needs of this group. The new group uses an independent capital English code. Original rank, total, demand_ids, report to compare and these new columns can be empty. The original reporting path would be moved to the review form to avoid new scores pointing to the old conclusions.

If a record is withdrawn, the reasons for the withdrawal are retained in an external historical snapshot and the corresponding sources, needs and all references are processed simultaneously in this round of analysis. It is better to rewrite the reason than to fill it with a new and unrelated link.

## Recount & Duplicate

~~~sh
python3 tools/rescore.py --project ../next-inputs
python3 tools/rescore.py --project ../next-inputs --out ../next-review
~~~

Only sorting is shown when --out is omitted. Default to fix the lower limit for the near term to 2024-01-01, which is easy to compare with the first round. To change the lower limit, rerun with --recent-since and the actual ISO date alone, you cannot simply update a window in one direction.

- The output maintains two subdirectories of research and opportunity. In addition to the three base tables, a strict sample, JSON, sensitivity table and opportunites/review_queue.csv are written separately. The review list records the previous round of rankings, scores, D numbers added or subtracted, new rankings and states requiring manual confirmation. Only the old text, price, E information or scoring reasons are changed to allow for a field-by-field comparison.
- The overall threshold for the new table is separated from comprehensive credibility. The total score is 80 and the credibility is less than a single CMB suspension. Scores never give genuine authentication, collection or development permission. Researchers must check the context, repeat accounts, marketing benefits, free counter-measures, physical channels and technical responsibilities. Tools do not automatically judge semantics.
- In the event of a change in the first ten, the three sets of parameters for independent reporting, channel conditions and finance would be added. There are models that can be used in the original [Recovery Tool](../tools/recalculate.py) Specifies a new path for --input and --output. New groups are not automatically synchronized with old workbooks. The thresholds for the three tests were only applicable to the original offer and could not be applied directly to new products.
- Release new**Internal Snapshot**Each reference and date is checked, all revision is recorded, summaries are replaced and the checklist is verified. First Round [validate.py](../tools/validate.py) Only for raw snapshots. The study did not authorize any public publication.
