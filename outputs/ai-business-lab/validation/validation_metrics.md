# How do you judge from the record whether or not to continue?

[English](validation_metrics.md) · [简体中文](../zh/validation/validation_metrics.md)

Here's the recording protocol for a test. The project has not been launched [Table of quotations and results](cohort_log.csv) And [Time-cost schedule](expense_log.csv) Just the header. D numbering, simulation cases, friend orders, pro bono trial or own purchase by the founders cannot be filled as a pay-as-you-go user.

## Fixed population and denominator

1. Determination of the scope of approval, test price, effective date and cost cap before any real exposure. Each Quote version of a project is presented in one folder. One business owner, one code, cannot count three colleagues. A valid offer is included only if the independent buyer has the right to decide or submit the expenditure, meets the scene, knows the full price and boundary and does receive the quotation. Those who refuse to purchase and choose free tools also remain at the denominator.
2. All search, screening and follow-up times are entered into the client ' s accounts, including advice not eligible for quotations, unsuccessful bids, demonstrations and channel preparation. Each channel records the heavy numbers of people and is responsible for the entry point that brings about effective dialogue for the first time. When the partner buys multiple sets, only one buyer uses the door shop to record them.
3. Activate requires buyers to carry out their tasks and read the results on representative information. It's not even a sign-up, a demonstration, or a link. The down payment is based on a fully settled order and cannot be treated as income in the price increase, acceptance of quotations, payment intentions, billing processing or third-party hosting.
4. The net amount is also subject to receipt and inspection without refund. Neither part of the refund nor the full refund is counted against successful persons. Reassignments, disputes or arrivals are pending. Net rate = net amount of total qualified offer. It is not confused with the contribution of gross domestic product (GDP) by placing cash on a genuine account and withholding refunds.
5. The second use must be completed independently of the other day. New jobs, another batch of history and the reopening of the same document are separated. Reopening does not count for reuse. The training forms are counted in at least 7 days apart. A comparison of the denominator is a net acceptance payment and sufficient observation days have been left. There should be no claim of natural retention when there is no real opportunity for a new schedule to be used. Unused people cannot be sifted to lift the reuse rate.
6. The number of source lines, the line to be confirmed, the result of the processing and the operation are calculated first by hand. Reuse is the use of a signal and the second separate payment is the repurchase. Repurchases are recorded in separate orders and the first round does not allow for repurchases to be broken into new guests. The first round does not run A/B significantness tests.

## Heads and engagements

It is recommended that two empty tables be copied to a local folder dedicated to the test. Write only code names, cell phone numbers, specific businesses, original billings, payment vouchers, cloud palette addresses or a combination of reversible identities. Example value is only available options. Fields that require numbers should be filled with numbers and 0 only when the cost is recognized as 0. Do not treat unknown costs as zero. The date of the event was left blank.

| Quote and Results Table Fields | Fill caliber |
| --- | --- |
| project,case_id | SKU, CPT or STORE.The number is the only random code for the group, which does not relate to the original post, mailbox or order number |
| channel | Partners, Market station projects, optin voluntary registrations, events licensing activities, other approved sources |
| quote_day,quote_local | The first offer was made on a relative date, starting with 1.Unifiedly fill 59, 119 or 399, distinguishing between Pounds sterling and renminbi by project |
| activation_day,accepted_day | The date of completion of the first mission independently, the corresponding date of formal acceptance and acceptance. The offer is in advance, the acceptance is not earlier than the activation |
| settled_day,received_local | Totals on actual date of entry and settled ballots. Only this round of standard full prices is supported, and the refunds are retained in the original receipts |
| refunded_local,fee_local | Cash refunds and actual non-recoverable payments, transactions, cash withdrawals, etc. If the platform is given only net, it will be returned first on a formal statement of settlement to avoid duplication of deductions |
| direct_cost_local,delivery_min,support_min | The direct cash costs of the case do not include channel fees. Minutes after delivery and sale, including customization work already done after non-offer. Generic Pre-Sale Presentation Winner |
| second_day,second_kind | No empty and zero, new batch, another historical playback. Training projects only use change to indicate another independent increase or change |
| action_verified | 0 or 1.The payer did make an accountable review, adjustment or decision based on the results. For example, checking or confirming the suspension of price adjustments upstream |
| incident,open_risk | 0 or 1.Errors, errors are valid, serials, leaks, etc. are recorded 1 and suspended. No solution, unrefundable or unresolved 1 |
| reason | Only short codes are filled out, and it is recommended free, scope, price, timing, no_batch, unclear, pass, other. Original interview left on client side |

| Time Cost Fields | Fill caliber |
| --- | --- |
| project,day | Line with project and relative date, based on actual activity |
| category | acq One-time preparation before all customers and sales, other test expenses. Only one event per event |
| channel | acq must be assigned to partner, markt, optin, event or other. Preparation and other expenditures left blank. Joint inputs are allocated to the corresponding channels on a time-consuming basis. The cost of failure in the absence of a channel for quotations is retained |
| minutes,cash_local | Actual minutes and cash in local currency are not duplicated in the individual list. Platform single commission only once in fee_local |

## Calculate and Stop Order

- CAC = total cash received and manual first-time settlement. Decision-making is based on a more stringent net payment of CAC, which is based on the recipient ' s unrefunded client. The cumulative receipt of client input without a deal is missing.
- Test contribution = net payment x original price - total case handling fees and direct cost - full delivery and support of hours - total receipt expenses and time value. The remaining cash portion of the refund is retained in the cash account and is not required to increase successful income. A one-time preparation and other cost test gains or losses are also deducted. Refund rates for the provisioning of financial models are not measured to be repeated.
- Hours of work are calculated at £20/h and the renminbi is calculated at the rate of Yen per pound sterling 9.10.The original currency records are maintained at all times. The experiment is not a substitute for statutory accounts. First-rate contribution to test contribution ÷ net pay. Actual taxes, swaps and disputed costs are recalculated after cost.
- The authorization, privacy and quality first, the cash and working hours ceiling, then the observation period and sample, before payment, reuse and profit. Early interruptions, voluntary and eligibility checks, the de-identification of each sub-budget and real documents are subject to manual checking. No scripts are granted continuing permission.
- Insufficient payment or insufficient information does not automatically prolong the experiment. Strict distinction is made between no channels, no payments, no opportunities for reuse, errors in technology and the absence of viable recipients. See the specific threshold [Three experiments](top_3_experiments.md).

## Recost with tools

Implemented in the project root directory.command to read only two tables in the specified folder, and the default empty version of this directory. Do not network, do not send messages and do not change the contents of disks.

~~~sh
python3 tools/pilot.py
python3 tools/pilot.py --folder /path/to/approved-cohort
~~~

The output gives samples, reuses, mass, time-consuming, client input and contributions.by_channel shows price quotations, settlement, no outstanding net acceptance payments, client input, net payment CAC and channel contributions for each channel. The overall cost and contribution is not available in the absence of any bid entry records. The zero-priced but expensive entry still excludes all inputs. The outstanding amount remains at the quote denominator and cannot be included in the net amount paid.

The first round is strictly sequenced and locks in the number of qualified offers that have reached the predefined level, and the selective exclusion of rejectionists is prohibited. The excess sample opens another round. Scripts must be used after the end of the round to judge the observation window at the planned end of the day. When a true record is incomplete, it should not be forced to operate and the outstanding cases remain provisional. The next round of copying new forms and counting separately cannot replace the non-payment sample with the previous round of closed transactions.
