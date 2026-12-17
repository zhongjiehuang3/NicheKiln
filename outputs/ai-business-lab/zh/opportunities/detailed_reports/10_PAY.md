# 10　结算差异标注（暂名）

研究日 2026-12-12 · PAY · 英语商户，先单店单币种 · [总排名](../rankings.md) · [台账](../../research/evidence_index.md)

## 执行摘要

**65/100，需要补充证据。综合证据中。** 不进入前三。原生已能按结算币种导出，剩余问题可能只是报表入口。基准首单略有正贡献，但按本轮假设再多接单也会先碰到工时上限。

情景试价 **£49**，基准首单扣除获客后贡献 **£2.32**。这是假设测算，尚无本项目付款。内置报告与专用应用已覆盖常见场景，数据风险高。

## A　谁在何时需要它

面向自己核对 Shopify Payments 的店主或记账助理。把一批结算明细与订单汇总按币种和时间分组对照。

同一笔 Shopify Payments 打款含多笔销售、退款和调整，记账助理想知道为什么当天订单加总对不上到账。只交一份按结算批次和币种解释范围差异的只读清单，不做会计分录、报税或银行连接。

## B　需求、频次与买家证据

本组有 10 个不同需求原页，9条B级，1条C级。3条B级有2024年起的明确日期，9条进入严格子样本，两者有重叠。相关自述付过费0条、明确愿付或预算0条、公开外包任务1条。不同交付范围不能合并算转化。

有商家要把订单与结算表按号手工拼接，有人逐笔算毛额，还有人只想找到某区间费用。后两项可能靠已有报表解决。[D092](https://community.shopify.com/t/how-can-i-get-a-report-showing-net-payout-after-processing-fees/77327)、[D098](https://community.shopify.com/t/payout-transactions-details-page-changes-no-subtotal-for-gross-charge-amount/372383)、[D096](https://community.shopify.com/t/how-to-view-all-shopify-payments-fees-on-all-orders/229448)

另一商户报告试用同步受阻。一个项目把电商与批发、两个账户的全套清账打包采购，标价US$8至15/小时。全套记账需求不能证明愿为差异解释单独付费。[D124](https://apps.shopify.com/a2x/reviews?ratings%5B%5D=1)、[D218](https://www.freelancer.com/projects/accounting/quickbooks-reconciliation-40625755)

### 可核的市场边界

平台商户总量披露不能识别用哪种支付、会计系统和退款流程。[E047](https://www.sec.gov/Archives/edgar/data/1594805/000159480526000007/shop-20251231.htm) 只有单一结算币种、需要两表核查、已尝试原生导出仍有问题的店铺符合试验。需按独立商店计数，不能按交易笔数估买家。

## C　对手已经做到了什么

| 竞品或替代 | 功能与收费 | 评价、限制和切入口 |
| --- | --- | --- |
| Shopify 内置报告 | 查看打款构成、导出明细，活动报告含期初和期末等，可下 PDF | 入口变化和字段粒度可能让人误以为缺功能，须先让用户按当前帮助重试 [E034](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details)、[E035](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report)、[D097](https://community.shopify.com/t/how-can-i-track-monthly-credit-card-fees-on-my-e-commerce-platform/48342) |
| A2X 与 Open Payout | 前者$29/月最多200单，后者$8/月最多100单 | 直接接会计系统可减少后续手工。A2X 试用问题为单条评价，不能推断普遍失败 [E116](https://apps.shopify.com/a2x)、[E127](https://apps.shopify.com/open-payout)、[D124](https://apps.shopify.com/a2x/reviews?ratings%5B%5D=1) |
| Clearfin | 近30天每次50单 CSV 有免费档，Pro 显示4,839日元/月含对账与差异识别 | 功能直接重叠。未核本地价格、效果与实际付费人数 [E128](https://apps.shopify.com/clearfin) |

只有上述明确引用的原帖属于用户评价。其余功能与价格取自标价页、服务陈述或报道，未购买、未实测。单独的美元符号沿用来源标注，不自动认定币种。区域价会变化。

## D　如何收费

£49 限一个结算币种、一个期间、两份已去身份的模拟结构。真实执行在商户端本地完成，付费对象是规则配置与说明，未解决的差额留给商户或会计师。现成低月费工具给这一定价带来很大压力。[E127](https://apps.shopify.com/open-payout)

| 方式 | 适用判断 |
| --- | --- |
| 一次性 | 一次性处理一个历史批次优先。 |
| 月度订阅 | 只有连续3个月复现且无需人工解释才试订阅。 |
| 年度订阅 | 不预售会计支持年包。 |
| 免费增值 | 先免费指向官方报表。 |
| 按用量 | 重复批次单独收，拒绝按追回金额抽成。 |
| 企业授权 | 记账机构多店授权将增加隐私隔离与专业责任，暂不做。 |

## E　单位经济与压力测试

**同一试价 £49，每笔以英镑计。以下全部是待测假设。** 以可获批的英国直收主体为假设，基准用英国标准卡费用。保守档5%为压力参数，不能当作公开费率。[E050](https://stripe.com/gb/pricing)直收假设平台抽成为0、运行时 API 为0。接单平台另算，不能据此承诺到账。

| 情景 | 付费 / 有效报价 | 获客总分钟＋现金 | 交付＋支持分钟/人 | 预留退款 | 支付率＋每笔固定 | 每单基础设施 | 年内额外订单/人 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 保守 | 1/15 | 240＋£12.00 | 60＋50 | 10% | 5%＋£0.20 | £0.50 | 0 |
| 基准 | 2/15 | 150＋£6.00 | 25＋20 | 5% | 1.5%＋£0.20 | £0.30 | 0.25 |
| 乐观 | 4/15 | 95＋£0.00 | 10＋10 | 2% | 1.5%＋£0.20 | £0.15 | 0.6 |

| 情景 | 每单支付费 | 客服人工 | 完整 CAC | 毛利 / 毛利率 | 12月毛利 LTV | 首单贡献 |
| --- | --- | --- | --- | --- | --- | --- |
| 保守 | £2.65 | £16.67 | £92.00 | £4.28 / 9.7% | £4.28 | −£87.72 |
| 基准 | £0.94 | £6.67 | £28.00 | £30.32 / 65.1% | £37.89 | £2.32 |
| 乐观 | £0.94 | £3.33 | £7.92 | £40.27 / 83.9% | £64.43 | £32.35 |

每月服务器或文件托管预算 £6.00，固定维护 4 小时折 £80.00。开发按 36 小时及新增现金 £0.00 计，共 £720.00，按6个月回收。经营固定成本加开发分摊后每月 £206.00。

| 情景 | 现金 / 经营 / 含开发回收（月付费人数） | 月产能上限 | 全成本打平 | 多30分支持后首单 | CAC翻倍后首单 |
| --- | --- | --- | --- | --- | --- |
| 保守 | 1 / 无解 / 无解 | 16 | 不可达 | −£97.72 | −£179.72 |
| 基准 | 1 / 38 / 89 | 48 | 不可达 | −£7.69 | −£25.69 |
| 乐观 | 1 / 3 / 7 | 131 | 可达 | £22.35 | £24.44 |

以£20/小时计自身工时，首单贡献扣获客，毛利 LTV 不扣获客。无复购时 LTV 就是首单毛利。基准价格下调20%后首单 −£6.85，工时改按£30后为 −£17.69。产能是每月100小时下的理想上限。无解表示每增加一名新客也不能补固定费。详见[输入](../../strategy/scenario_inputs.csv)、[30个结果](../../strategy/financial_scenarios.csv)及[公式](../../strategy/business_model.md)。

## F　最小交付与技术可行性

一组匿名订单行与一组结算行。按币种及批次列销售、退款、费用与调整，区分交易日和结算日，保留未配对项及源行。核校多对一，禁止混币合计，显示无法解释的差额。不能自动填平。

中等偏高。后续只在本机使用定点金额、时区明确的日期和全外连接。单独做正负方向、跨期退款和重复导出测试。不收银行流水、登录名、凭据或原始订单。文件交付无商店提交。若延伸至金融服务须先另查执业边界、地区和数据责任。[E034](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details)、[E060](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/)

若补证通过，首个可重复交付版本按 **36小时** 估，按每天6个有效小时向上取整约6个工作日。现金和时间见上表。只含受限版本和必要测试，不含资质审批、客户等待或商店发行。首笔人工试验不需要先投入这笔开发。

**AI 分工**　40–55% 的开发与文档工时可尝试交给 AI 起草，再由人复核。属于任务拆分假设，未测节省率，不从成本里扣除。可用于构造匿名交易序列、回归测试与字段说明。只使用虚构材料。

**人的职责**　商户和专业记账人员审定分类、期间和金额，经营者只能确认机械匹配及未匹配清单。

## G　从一位买家到一百位使用者

以下均为待授权的配额假设，未联系任何机构或用户。不把名录、粉丝和曝光计作客户。激活指不同目标业务或个人独立用一份有代表性的样本完成关键任务，另记付款。100人的配额为新的规模检验设计，不与前10人相加。

### 获得第一个付费客户

先找获授权的独立电商记账服务商，由其展示虚构差额。让对方先试官方帮助，如果无需第二张表就能解释则不报价。有重复的单币种例外才讨论一次配置试单。

### 首批10个使用者

设想3家自愿合作的记账机构各带2家独立商户，再从获准的结算报表讨论或定向工作坊找4家。只听流程，拒收真实账单，不使用未经邀请的私信。[E074](https://community.shopify.com/guidelines)

### 100人的渠道试算

若存在同类未解例外，10家机构各验证8家店，另做2篇跨期差额案例各获10家用户。按商户去重，记账机构为同一付款方时另记买家数。不能把机构管理的全部客户当付费用户。

### 搜索、短视频和分享

搜索词 Shopify payout vs order total 和 manual payout fees CSV。短片用虚构的退款时间线。无必要展示真实支付资料。适合搜索解释和合作方转介，不靠付费流量。

## H　最有力的否决理由

- 如果大部分需求只是找到官方入口，写一份帮助说明即可，停止产品化。平台加报表也会压缩空间。[E035](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report)
- 会计系统连接器比只读报表更完整。跨期抵扣、币种转换和拒付会显著抬高支持时长，自动结论可能误导客户。
- 对账报告不能替代会计师判断。遇到要求出具凭证、拿银行权限或认定损失的客户应退出。

**继续或停止**　基准全成本打平要89名每月新客，100小时容量只有48名。验证到价格更高或标准化明显减少工时前停止。若重开，先由3个独立商户用官方路径排除入口问题。

## 评分复核

| 维度 | 分数 | 判断及依据 |
| --- | --- | --- |
| 真实市场需求 | 19/25 | 多次出现费用、期间、毛净额与报表入口问题，也可能只是界面变动 [D091](https://community.shopify.com/t/how-to-find-monthly-reconciliation-reports-in-shopify/277769)、[D092](https://community.shopify.com/t/how-can-i-get-a-report-showing-net-payout-after-processing-fees/77327)、[D098](https://community.shopify.com/t/payout-transactions-details-page-changes-no-subtotal-for-gross-charge-amount/372383)、[D096](https://community.shopify.com/t/how-to-view-all-shopify-payments-fees-on-all-orders/229448) |
| 用户付费意愿 | 14/25 | 有试用和全套清账委托，单买差异表证据弱，费用由近邻产品提供参照 [D124](https://apps.shopify.com/a2x/reviews?ratings%5B%5D=1)、[D218](https://www.freelancer.com/projects/accounting/quickbooks-reconciliation-40625755)、[E116](https://apps.shopify.com/a2x) |
| 获客与传播 | 14/20 | 按月关账有明确搜索时点，可经获准记账机构介绍，社区只看规则允许的入口 [D091](https://community.shopify.com/t/how-to-find-monthly-reconciliation-reports-in-shopify/277769)、[E074](https://community.shopify.com/guidelines) |
| 竞争差异化 | 8/15 | 内置活动表及廉价连接工具已存在，单币种无权限复核仅有有限优势 [E035](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report)、[E127](https://apps.shopify.com/open-payout)、[E128](https://apps.shopify.com/clearfin) |
| 开发可行性 | 8/10 | 导出可得，必须按期间和调整行隔离，不能一单对一笔 [E034](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details)、[D098](https://community.shopify.com/t/payout-transactions-details-page-changes-no-subtotal-for-gross-charge-amount/372383) |
| 运营维护 | 2/5 | 错账、退款、结算差异和敏感数据容易产生客服及责任风险 [E034](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details)、[E060](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/) |

[统一口径与压力测试](../scoring_model.md) · [完整参数](../../strategy/scenario_inputs.csv)

## 证据附录

网页检索日均为 2026-12-12。D 为需求原页，E 为背景与约束。无日期页面保留缺口，未倒推发布日期。正文编号直链原页。表中日期可能是评论、更新、观察期或相对显示。原文短摘与定位见[完整台账](../../research/sources.jsonl)。

| 原始链接 | 级别与日期 | 可支持的判断 | 边界 |
| --- | --- | --- | --- |
| [D092 Shopify Community](https://community.shopify.com/t/how-can-i-get-a-report-showing-net-payout-after-processing-fees/77327) | B · 2021-11-10 | 逐单算费后净额。两份导出表要手工拼接。 | 内置报告与专用应用已覆盖常见场景，数据风险高。身份、发生率、金额与当前版本均未独立复现。 |
| [D098 Shopify Community](https://community.shopify.com/t/payout-transactions-details-page-changes-no-subtotal-for-gross-charge-amount/372383) | B · 2024-11-08 | 分别记录毛额和费。每笔含几十单时要手算毛额。 | 内置报告与专用应用已覆盖常见场景，数据风险高。身份、发生率、金额与当前版本均未独立复现。 |
| [D096 Shopify Community](https://community.shopify.com/t/how-to-view-all-shopify-payments-fees-on-all-orders/229448) | B · 2023-07-03 | 自定义区间汇总手续费。在 Analytics 和 Billing 未找到。 | 内置报告与专用应用已覆盖常见场景，数据风险高。身份、发生率、金额与当前版本均未独立复现。 |
| [D124 Shopify App Store](https://apps.shopify.com/a2x/reviews?ratings%5B%5D=1) | B · 2021-03-06 | 对接会计系统。试用及基础档同步受阻，求助耗时。 | 内置报告与专用应用已覆盖常见场景，数据风险高。身份、发生率、金额与当前版本均未独立复现。 |
| [D218 Freelancer](https://www.freelancer.com/projects/accounting/quickbooks-reconciliation-40625755) | C · 页面显示6天前 | 年度 QuickBooks 清账。打款、退款、费用和两个账户尚未匹配。 | 内置报告与专用应用已覆盖常见场景，数据风险高。仅见公开委托，未核预算执行及雇主地域。 利益关系、年代或任务贴合度限制，弱证据单列。 |
| [E047 美国 SEC · Shopify 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1594805/000159480526000007/shop-20251231.htm) | A · 2026-02-11（10-K签署日） | 截至2025年底有175国以上数百万商户，美国44%、欧中非31%、亚太澳中16%、加拿大5%、拉美5%。 | 公司披露取整后合计101%，未披露具体任务覆盖，不能相加反算客户数 |
| [E034 Shopify Help · Payout details](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details) | A · 未见明确发布日期 | 支持按打款查看细项和导出交易费用 CSV，调整项可含多种事项。 | 不能由汇总金额反推出全部扣款原因 |
| [E035 Shopify Help · Payments activity](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report) | A · 未见明确发布日期 | 已有分结算币种的期初期末、毛额、净变动、手续费及导出 PDF。 | 仅适用 Shopify Payments，排除第三方收款及平台账单费；不等于逐单凭证 |
| [D097 Shopify Community](https://community.shopify.com/t/how-can-i-track-monthly-credit-card-fees-on-my-e-commerce-platform/48342) | B · 2021-06-01 | 核对月度刷卡费用。界面变更后入口难找。 | 内置报告与专用应用已覆盖常见场景，数据风险高。身份、发生率、金额与当前版本均未独立复现。 |
| [E116 Shopify App Store · A2X](https://apps.shopify.com/a2x) | A · 未见明确发布日期 | 公开起价$29/月，至多200单，连接 QuickBooks Online 或 Xero。 | 具体币种按页面结账，未测特殊退款和对账正确率。 |
| [E127 Shopify App Store · Open Payout](https://apps.shopify.com/open-payout) | A · 未见明确发布日期 | 面向 Xero 或 FreshBooks，基础档$8每月100单，1500单档$35/月。 | 实际账户适用性、计费和税务设置未验。 |
| [E128 Shopify App Store · Clearfin](https://apps.shopify.com/clearfin) | A · 未见明确发布日期 | 免费可导近30天，每次至多50单 CSV，Growth 显示¥2,419 JPY/月，历史与导出增强。 Pro 显示¥4,839 JPY/月，列有对账和差异识别。 | 对账权益和地区价格另核，未核销量。 |
| [E060 英国 ICO · Data minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/) | A · 未见明确发布日期 | 个人信息限于目的所需，定期检查不需要的信息。 | 页面提示随法规调整复核中，进入真实试点前再检查 |
| [E074 Shopify Community · Guidelines](https://community.shopify.com/guidelines) | A · 未见明确发布日期 | 推广限定 Ask and Offer 板，披露关系与费用。禁通用、模板或 AI 生成帖子，禁无共识私联，回复不索联络。 | 板规可变，不能将访问量当可获得名单 |
| [D091 Shopify Community](https://community.shopify.com/t/how-to-find-monthly-reconciliation-reports-in-shopify/277769) | B · 2023-12-15 | 与 QuickBooks 月度核对。找不到含期初期末、交易与结算的月报。 | 内置报告与专用应用已覆盖常见场景，数据风险高。身份、发生率、金额与当前版本均未独立复现。 |
| [E050 Stripe UK · Pricing](https://stripe.com/gb/pricing) | A · 未见明确发布日期 | 英国标准卡1.5%加£0.20，欧盟卡2.5%加£0.20，英国高端卡另档。 | 地区、卡类型、结汇、退款、争议、税费及额外产品不同，开户资格未核 |

### 本簇全部需求原页

[D091](https://community.shopify.com/t/how-to-find-monthly-reconciliation-reports-in-shopify/277769)、[D092](https://community.shopify.com/t/how-can-i-get-a-report-showing-net-payout-after-processing-fees/77327)、[D093](https://community.shopify.com/t/shopify-payouts-how-can-i-print-a-complete-payout-statement/690293)、[D094](https://community.shopify.com/t/fees/380948)、[D095](https://community.shopify.com/t/where-can-i-find-a-detailed-payout-report-for-my-orders/65843/1)、[D096](https://community.shopify.com/t/how-to-view-all-shopify-payments-fees-on-all-orders/229448)、[D097](https://community.shopify.com/t/how-can-i-track-monthly-credit-card-fees-on-my-e-commerce-platform/48342)、[D098](https://community.shopify.com/t/payout-transactions-details-page-changes-no-subtotal-for-gross-charge-amount/372383)、[D124](https://apps.shopify.com/a2x/reviews?ratings%5B%5D=1)、[D218](https://www.freelancer.com/projects/accounting/quickbooks-reconciliation-40625755)
