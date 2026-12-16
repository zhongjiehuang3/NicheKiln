# 01　供货调价复核（暂名）

研究日 2026-12-12 · SKU · 英语市场先测，优先有明确调价窗口的店 · [总排名](../rankings.md) · [台账](../../research/evidence_index.md)

## 执行摘要

**76/100，需要补充证据。综合证据中上。** 先做一次人工复核补证。若客户只要导入文件，或免费匹配已经够用，就停在免费指引。明确有多份表、存在冲突且愿为复核单独付钱，才有后续。

情景试价 **£59**，基准首单扣除获客后贡献 **£17.67**。这是假设测算，尚无本项目付款。主要缺口是是否单买复核，不含上架。

## A　谁在何时需要它

面向有重复供应商和稳定货号的 Shopify 多规格店主及代运营。供货表与店铺导出表比对，交付变价清单与需人工确认的行。

同一供货商隔一季度发来新表，店内变体却用另一套编码。经营者想知道哪些成本变化可信，哪些商品要问采购。交付一份不会写回商店的复核清单，保留源行、旧值、新值、变化幅度和待确认理由。负责人自己决定零售价和是否操作后台。

## B　需求、频次与买家证据

本组有 22 个不同需求原页，22条B级，0条C级。8条B级有2024年起的明确日期，15条进入严格子样本，两者有重叠。相关自述付过费0条、明确愿付或预算0条、公开外包任务7条。不同交付范围不能合并算转化。

有店主描述收发票、检查涨价、先改表再改 Shopify 的顺序。另一店主经常拿到没有商品 Handle 的表，想用 UPC 对应。宠物零售商要在 Excel、网页、纸本和 PDF 之间查不同经销商。前两者更贴近首轮，第三类还包含找价，不收进首单。[D226](https://community.shopify.com/t/how-do-you-manage-pricing/408441)、[D225](https://community.shopify.com/t/importing-products-using-the-upc-to-overwrite-not-the-handle/405628)、[D224](https://community.shopify.com/t/how-do-you-ensure-youre-getting-the-best-prices-on-products-from-suppliers-distributors/396012)

一家家具店的委托要求不同厂商变体与图片正确对应，并能每季度更新。这支持周期性，不证明单买差异清单。更新1,600个商品的旧项目显示中选 US$55，要求复制粘贴且禁止批量导入。另有核对供应商成本并出跟踪报告的公开任务。只有后者的核对部分接近目标。[D196](https://www.freelancer.com/projects/data-entry/convert-vendor-csvs-shopify)、[D197](https://www.freelancer.com/projects/data-entry/edit-pricing-shopify-site-for)、[D198](https://www.freelancer.co.uk/projects/excel-macros/excel-data-entry-update-supplier)

原生更新变体有字段依赖，官方警告某些缺列会删掉现有变体。社区的失图、库存异常是旧版本用户陈述，不能拿来宣传当前错误率或保证防损。[E033](https://help.shopify.com/en/manual/products/import-export/using-csv?locale=en-US)、[D001](https://community.shopify.com/t/inventory-values-deleted-from-csv-upload/260795)、[D002](https://community.shopify.com/t/how-to-update-product-prices-without-deleting-images-in-bulk-editing/25814/1)

### 可核的市场边界

Shopify 2025年披露其商户分布于175个以上国家，数量为数百万，没有给出按供应商表调价的商家数。[E047](https://www.sec.gov/Archives/edgar/data/1594805/000159480526000007/shop-20251231.htm) 可服务客户数需要先测一个获准触达的垂直渠道里，多少店每季收价表、仍有无法自动匹配的行且能提供匿名文件。先统计有效报价数与每家年内独立调价批次，不能从整个平台倒推份额。

## C　对手已经做到了什么

| 竞品或替代 | 功能与收费 | 评价、限制和切入口 |
| --- | --- | --- |
| Shopify 原生表格和人工查找 | 现有店铺内完成，不另假定增量费用。按 Handle 和选项更新 | 不用新工具，但供应商文件未必有同样的键。原始需求包含从另一个系统迁移 [E033](https://help.shopify.com/en/manual/products/import-export/using-csv?locale=en-US)、[D225](https://community.shopify.com/t/importing-products-using-the-upc-to-overwrite-not-the-handle/405628) |
| Revise 与 821Lab | Revise 免费每月5份文档、1,000导入行，列出包装和编码换算，Starter US$9/月。821Lab 免费每月3次、每次100个货号，US$9.99/月档可到5,000个 | 二者均有供应文件复核。免费额度已能覆盖许多小样，不能仅凭文件行数收费。查看时均未显示评论 [E146](https://apps.shopify.com/supplier-updates)、[E148](https://apps.shopify.com/821lab-price-updater?surface_detail=selling-products-pricing-pricing-optimization&surface_inter_position=1&surface_intra_position=13&surface_type=category&surface_version=redesign) |
| SkuAlign 与 CostSentry | 前者 US$15/月，显示只读商品、确认歧义、保存映射，针对目标零售价。后者免费档监测1家供应商及1,000个货号，比较成本变化 | 目的和价格字段要分开。免费监测量不等于导入限额。没有评论能证明采用或准确率 [E147](https://apps.shopify.com/price-review-readonly?surface_detail=selling-products-pricing-pricing-optimization&surface_inter_position=1&surface_intra_position=6&surface_type=category&surface_version=redesign)、[E149](https://apps.shopify.com/costsentry) |
| CostRift | 开发者称核心比较免账号、浏览器内处理新旧供货表 | 连本地处理都有相近招募。未测可用性，未见购买凭据 [E150](https://community.shopify.com/t/free-tool-to-compare-supplier-price-list-updates-and-catch-margin-changes/684485) |
| Ablestar 与 Matrixify | 前者免费至10个商品，Basic 页示月费4,840日元，有历史与批量编辑。后者有10件试档，基础档$20/月 | 澳洲店家评价节省时间，美国评论称现有工具已解决日更。不能把问题当成普遍未解 [E085](https://apps.shopify.com/bulk-product-editor)、[E086](https://apps.shopify.com/excel-export-import)、[D120](https://apps.shopify.com/bulk-product-editor/reviews?page=46)、[D121](https://apps.shopify.com/bulk-product-editor/reviews?page=2) |
| Feedstead 与 Sheet2Store | 前者被报道可免费处理200行，Workspace US$29/月可复用规则。后者免费比对，更新文件$9，按条码、货号等匹配 | 精准匹配几乎商品化。Feedstead 目录和报道可能同源，实际销售未核。Sheet2Store 还可人工询价 [E129](https://cfotech.co.uk/story/feedstead-launches-shopify-supplier-price-review-tool)、[E130](https://www.capterra.com/p/10185787/Feedstead/)、[E087](https://sheet2store.com/pricing)、[E131](https://sheet2store.com/done-for-you) |
| 人工比对服务 | 有人公开报 US$50/100行，也有人报 US$95/250行。另见 ImportReady 每月$18 | 同类报价含差异和异常，不能宣称独有。前两项为商家报价，未核成交。只在需商家确认跨码表且要可复用交接时试 [E089](https://community.shopify.com/t/supplier-price-csv-review-50-for-up-to-100-existing-shopify-variants/687149)、[E002](https://community.shopify.com/t/supplier-price-list-doesnt-match-your-catalog-95-reconciliation-pilot/679730)、[E001](https://community.shopify.com/t/offering-a-browser-tool-that-checks-and-fixes-product-import-csvs-for-shopify-18-month-25-products-free/726840) |

只有上述明确引用的原帖属于用户评价。其余功能与价格取自标价页、服务陈述或报道，未购买、未实测。单独的美元符号沿用来源标注，不自动认定币种。区域价会变化。

## D　如何收费

每侧不超过250行、一个供应商、一对文件、一个币种和计量基础、一次修订。最多逐项解释15组复杂冲突，其余只标记，超过上限先拒单或缩小范围。£59按领事参照约US$80，介于两份报价之间但范围并不相同。先看买家是否愿为人工责任和可重复的规则付费，不能把对手挂牌作为需求。[E089](https://community.shopify.com/t/supplier-price-csv-review-50-for-up-to-100-existing-shopify-variants/687149)、[E002](https://community.shopify.com/t/supplier-price-list-doesnt-match-your-catalog-95-reconciliation-pilot/679730)、[E059](https://www.gov.uk/csv-preview/6b0d9b54c29db7468056c298/consular-exchange-rates-December-2026.csv)

| 方式 | 适用判断 |
| --- | --- |
| 一次性 | 一次收取配置和首批复核费，先试这一种。 |
| 月度订阅 | 没有月度批次证据，先不承诺。 |
| 年度订阅 | 至少见两次独立更新后才谈预付批次。 |
| 免费增值 | 只看5行虚构样式判断适配，不免费处理整份。 |
| 按用量 | 同一模板再次换价可以按批收，需与新配置分开记录。 |
| 企业授权 | 代运营多店需隔离客户和权限，首期不授权跨店。 |

## E　单位经济与压力测试

**同一试价 £59，每笔以英镑计。以下全部是待测假设。** 以可获批的英国直收主体为假设，基准用英国标准卡费用。保守档5%为压力参数，不能当作公开费率。[E050](https://stripe.com/gb/pricing)直收假设平台抽成为0、运行时 API 为0。接单平台另算，不能据此承诺到账。

| 情景 | 付费 / 有效报价 | 获客总分钟＋现金 | 交付＋支持分钟/人 | 预留退款 | 支付率＋每笔固定 | 每单基础设施 | 年内额外订单/人 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 保守 | 1/20 | 300＋£12.00 | 75＋30 | 10% | 5%＋£0.20 | £0.50 | 0 |
| 基准 | 3/20 | 180＋£6.00 | 35＋10 | 5% | 1.5%＋£0.20 | £0.30 | 0.2 |
| 乐观 | 5/20 | 120＋£0.00 | 20＋5 | 2% | 1.5%＋£0.20 | £0.15 | 0.5 |

| 情景 | 每单支付费 | 客服人工 | 完整 CAC | 毛利 / 毛利率 | 12月毛利 LTV | 首单贡献 |
| --- | --- | --- | --- | --- | --- | --- |
| 保守 | £3.15 | £10.00 | £112.00 | £14.45 / 27.2% | £14.45 | −£97.55 |
| 基准 | £1.09 | £3.33 | £22.00 | £39.67 / 70.8% | £47.60 | £17.67 |
| 乐观 | £1.09 | £1.67 | £8.00 | £48.25 / 83.5% | £72.38 | £40.25 |

每月服务器或文件托管预算 £6.00，固定维护 2 小时折 £40.00。开发按 16 小时及新增现金 £0.00 计，共 £320.00，按6个月回收。经营固定成本加开发分摊后每月 £99.33。

| 情景 | 现金 / 经营 / 含开发回收（月付费人数） | 月产能上限 | 全成本打平 | 多30分支持后首单 | CAC翻倍后首单 |
| --- | --- | --- | --- | --- | --- |
| 保守 | 1 / 无解 / 无解 | 14 | 不可达 | −£107.55 | −£209.55 |
| 基准 | 1 / 3 / 6 | 56 | 可达 | £7.67 | −£4.34 |
| 乐观 | 1 / 2 / 3 | 120 | 可达 | £30.25 | £32.25 |

以£20/小时计自身工时，首单贡献扣获客，毛利 LTV 不扣获客。无复购时 LTV 就是首单毛利。基准价格下调20%后首单 £6.63，工时改按£30后为 £0.17。产能是每月100小时下的理想上限。无解表示每增加一名新客也不能补固定费。详见[输入](../../strategy/scenario_inputs.csv)、[30个结果](../../strategy/financial_scenarios.csv)及[公式](../../strategy/business_model.md)。

## F　最小交付与技术可行性

先手工收两份只含假名编码和价格的 CSV，核清供应商成本与店内进价的语义。分别扫描键空缺、重复、前导零、异常金额、单位不一致。只对用户批准的一对一键计算差额，单列缺失、多对一和冲突。每张表的每行必须进入一个状态。输出静态值工作簿、规则说明和一页核对数。只在第二批验证复用。

低至中等。首轮用现有离线电子表格和双人角色复核法，由同一经营者分两遍核验。通过后才用 Python csv、Decimal、SQLite 临时表和明确文本单元格的 XLSX 写入器。匹配与金额不用语言模型。拒绝宏、公式、混币和登入请求，不写商店。若改做商店应用，另核权限、审核和支持承诺。[E033](https://help.shopify.com/en/manual/products/import-export/using-csv?locale=en-US)

若补证通过，首个可重复交付版本按 **16小时** 估，按每天6个有效小时向上取整约3个工作日。现金和时间见上表。只含受限版本和必要测试，不含资质审批、客户等待或商店发行。首笔人工试验不需要先投入这笔开发。

**AI 分工**　60–75% 的开发与文档工时可尝试交给 AI 起草，再由人复核。属于任务拆分假设，未测节省率，不从成本里扣除。可用于生成合成边界数据、编写比较测试、整理变更说明。只使用虚构材料。

**人的职责**　商家批准唯一键、单位和映射，经营者核对冲突与验收，不能让模型猜商品对应。

## G　从一位买家到一百位使用者

以下均为待授权的配额假设，未联系任何机构或用户。不把名录、粉丝和曝光计作客户。激活指不同目标业务或个人独立用一份有代表性的样本完成关键任务，另记付款。100人的配额为新的规模检验设计，不与前10人相加。

### 获得第一个付费客户

只看明确求助于表格比价、更新或导入前检查的买家。先在批准的渠道用5行虚构冲突解释哪些行应暂缓，承诺两工作日内返还检查表，按£59报价。首单须来自陌生业务买家，不能要求后台权限。项目平台来源只能站内完成。[D196](https://www.freelancer.com/projects/data-entry/convert-vendor-csvs-shopify)、[E074](https://community.shopify.com/guidelines)、[E091](https://www.freelancer.com/support/General/communicating-or-paying-outside-freelancer-com?no_third_party_tracking=true&w=f)

### 首批10个使用者

试从两个允许供应商合作的迁店或目录服务团队各取得3个自愿试用店，再从有明确需求且允许回复的板块或公开招标取得4个。合作伙伴名录只用于判断服务类别。起始免费投标次数有限，不能把20个报价都寄托在同一平台。[E132](https://www.shopify.com/uk/partners/directory/services?locationCodes=loc-gb&sort=DEFAULT)、[E090](https://www.freelancer.com/feesandcharges)

### 100人的渠道试算

先复盘前10家真实例外。若复用成功，再招募10家有许可的合作服务商各6个新店，并用4篇“供货表没有 Handle”“重复 UPC”“变体前导零”“单位变化”的教程各检验10个新店。按去重激活补缺，未授权时不发布。连续两批完整 CAC 超过单笔毛利即停止。

### 搜索、短视频和分享

公开搜索的候选词为 supplier SKU mismatch Shopify 和 supplier price list update。30秒短片只用虚构行展示误匹配风险。采购和运营会转交无价格示例，真实成本表不可作为传播物。自然增长取决于代运营复用，不预设病毒传播或必须投广告。

## H　最有力的否决理由

- 客户真正购买的是改完整站，而非核对。若前5个合格问题中至少4个必须代写后台，拒绝扩大权限，转查下一方向。
- 免费比较和人工竞争同时存在。先展示便宜替代，若对方能自行完成，就记为替代成功。不要靠隐瞒竞品提高转化。[E087](https://sheet2store.com/pricing)、[E130](https://www.capterra.com/p/10185787/Feedstead/)
- 多义货号、包装数量和币种可能使少量错配抵消全部收益。未经确认的对应只写待核。发现一处静默错配就暂停该批并重查所有同规则行。
- 文件含采购商业秘密，企业也可能把联系人写进表头。只收脱敏片段，隔离任务，依约删除。不用原数据训练或发往第三方模型。依赖社区发帖会受版规影响，竞标价格也可能压到工时以下。[E074](https://community.shopify.com/guidelines)、[E060](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/)、[D201](https://www.freelancer.co.uk/projects/data-analysis/excel-supplier-pricing-update)

**继续或停止**　按14天主实验做。20家有效报价，至少3家独立净付、2家完成次轮使用且至少1家为新批次，首单贡献达标才继续人工试售。若只有回放，必须等真实批次。开发要另过30天门槛。

## 评分复核

| 维度 | 分数 | 判断及依据 |
| --- | --- | --- |
| 真实市场需求 | 23/25 | 收票后二次录入、UPC 与店内标识不齐、变体误改是不同环节，且能指认具体重复动作 [D226](https://community.shopify.com/t/how-do-you-manage-pricing/408441)、[D225](https://community.shopify.com/t/importing-products-using-the-upc-to-overwrite-not-the-handle/405628)、[D006](https://community.shopify.com/t/bulk-upload-prices-for-variant-products/192061/1)、[D196](https://www.freelancer.com/projects/data-entry/convert-vendor-csvs-shopify) |
| 用户付费意愿 | 19/25 | 多项带价委托，有明确季度要求、进行中项目与历史中选，范围常含执行。纯复核尚无付款 [D196](https://www.freelancer.com/projects/data-entry/convert-vendor-csvs-shopify)、[D198](https://www.freelancer.co.uk/projects/excel-macros/excel-data-entry-update-supplier)、[D197](https://www.freelancer.com/projects/data-entry/edit-pricing-shopify-site-for)、[D201](https://www.freelancer.co.uk/projects/data-analysis/excel-supplier-pricing-update) |
| 获客与传播 | 15/20 | 带预算的项目可筛，换价问题可做搜索页，竞标拥挤且推广限版 [D200](https://www.freelancer.co.uk/projects/data-entry/shopify-store-pricing-listing-overhaul)、[E074](https://community.shopify.com/guidelines)、[E090](https://www.freelancer.com/feesandcharges) |
| 竞争差异化 | 6/15 | 免费导入、条码匹配、保存映射都有现成供给，还能本地比较。只剩无需安装的人工例外判断与交接，且同类服务已报价 [E146](https://apps.shopify.com/supplier-updates)、[E147](https://apps.shopify.com/price-review-readonly?surface_detail=selling-products-pricing-pricing-optimization&surface_inter_position=1&surface_intra_position=6&surface_type=category&surface_version=redesign)、[E148](https://apps.shopify.com/821lab-price-updater?surface_detail=selling-products-pricing-pricing-optimization&surface_inter_position=1&surface_intra_position=13&surface_type=category&surface_version=redesign)、[E149](https://apps.shopify.com/costsentry)、[E150](https://community.shopify.com/t/free-tool-to-compare-supplier-price-list-updates-and-catch-margin-changes/684485)、[E089](https://community.shopify.com/t/supplier-price-csv-review-50-for-up-to-100-existing-shopify-variants/687149)、[E002](https://community.shopify.com/t/supplier-price-list-doesnt-match-your-catalog-95-reconciliation-pilot/679730)、[E131](https://sheet2store.com/done-for-you) |
| 开发可行性 | 9/10 | 先做唯一键、定点金额与行数检查，不导入，避开变体写入错误。非标准单位先拒单 [E033](https://help.shopify.com/en/manual/products/import-export/using-csv?locale=en-US) |
| 运营维护 | 4/5 | 只交文件，无持续连接，限一次修订。客户表头变化仍要复查 [D195](https://www.freelancer.com/projects/data-analysis/Excel-Commerce-Pricing-Reports) |

[统一口径与压力测试](../scoring_model.md) · [完整参数](../../strategy/scenario_inputs.csv)

[查看补证实验与达标门槛](../../validation/top_3_experiments.md)

## 证据附录

网页检索日均为 2026-12-12。D 为需求原页，E 为背景与约束。无日期页面保留缺口，未倒推发布日期。正文编号直链原页。表中日期可能是评论、更新、观察期或相对显示。原文短摘与定位见[完整台账](../../research/sources.jsonl)。

| 原始链接 | 级别与日期 | 可支持的判断 | 边界 |
| --- | --- | --- | --- |
| [D226 Shopify Community](https://community.shopify.com/t/how-do-you-manage-pricing/408441) | B · 2025-04-14 | 收到供应商发票后检查涨价。先改表再改店，询问有无自动化。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [D225 Shopify Community](https://community.shopify.com/t/importing-products-using-the-upc-to-overwrite-not-the-handle/405628) | B · 2025-04-03 | 按 UPC 对应旧货改价。供应商文件缺 Shopify Handle，货多难逐个改。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [D224 Shopify Community](https://community.shopify.com/t/how-do-you-ensure-youre-getting-the-best-prices-on-products-from-suppliers-distributors/396012) | B · 2025-02-20 | 跨供货商比价。相同商品多方促销变价，须在多种载体间来回找。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [D196 Freelancer](https://www.freelancer.com/projects/data-entry/convert-vendor-csvs-shopify) | B · 页面显示9个月前 | 厂家按季换价。不同厂商格式和颜色材质变体，更新时不想重建目录。 | 主要缺口是是否单买复核，不含上架。仅见公开委托，未核预算执行及雇主地域。 |
| [D197 Freelancer](https://www.freelancer.com/projects/data-entry/edit-pricing-shopify-site-for) | B · 页面显示超过7年前 | 约1600个商品改价。要求人工比对 SKU 且不允许批量导入。 | 主要缺口是是否单买复核，不含上架。仅见公开委托，未核预算执行及雇主地域。 |
| [D198 Freelancer](https://www.freelancer.co.uk/projects/excel-macros/excel-data-entry-update-supplier) | B · 页面显示7个月前 | 核对多供应商成本。异构资料存在冲突，需要追踪变化和汇总。 | 主要缺口是是否单买复核，不含上架。仅见公开委托，未核预算执行及雇主地域。 |
| [E033 Shopify Help · Product CSV](https://help.shopify.com/en/manual/products/import-export/using-csv?locale=en-US) | A · 未见明确发布日期 | 更新 SKU 等依赖变体的字段时要带选项名和值，省略有删除既有变体的警告。改选项值会重建 ID。 | 不保证所有图片丢失或库存事故都由此引起 |
| [D001 Shopify Community](https://community.shopify.com/t/inventory-values-deleted-from-csv-upload/260795) | B · 2023-10-19 | 统一尺码选项。自述两处库存逾1500件记录受影响，担心重盘。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [D002 Shopify Community](https://community.shopify.com/t/how-to-update-product-prices-without-deleting-images-in-bulk-editing/25814/1) | B · 2020-11-24 | 品牌年度调价。自述重新导入后非主图消失，内置编辑耗时。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [E047 美国 SEC · Shopify 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1594805/000159480526000007/shop-20251231.htm) | A · 2026-02-11（10-K签署日） | 截至2025年底有175国以上数百万商户，美国44%、欧中非31%、亚太澳中16%、加拿大5%、拉美5%。 | 公司披露取整后合计101%，未披露具体任务覆盖，不能相加反算客户数 |
| [E146 Shopify App Store · Revise](https://apps.shopify.com/supplier-updates) | A · 2026-10-27（应用上架日，非费率生效日） | 列出每月免费5份供货文档、1,000导入行，含全部流程。供应编码匹配、包装折算、前后差异，Starter 每月US$9。 | 同应用有不同语种标题和更新版本，按英文页面一次计。无评论，未装机，未证实匹配准确性。 |
| [E148 Shopify App Store · 821Lab](https://apps.shopify.com/821lab-price-updater?surface_detail=selling-products-pricing-pricing-optimization&surface_inter_position=1&surface_intra_position=13&surface_type=category&surface_version=redesign) | A · 2026-10-23（应用上架日，非费率生效日） | 免费每月3次、每次最多100个货号，有条码映射和预览。US$9.99/月档列每表5,000个货号。 | 平台标价，未安装，未看到用户评价或每档实测。精简链接重查失败，保留读到的公开分类链接。 |
| [E147 Shopify App Store · SkuAlign](https://apps.shopify.com/price-review-readonly?surface_detail=selling-products-pricing-pricing-optimization&surface_inter_position=1&surface_intra_position=6&surface_type=category&surface_version=redesign) | A · 2026-09-29（应用上架日，非费率生效日） | 列出每月US$15和7天试用，建议零售价按 SKU 匹配，确认冲突、保留映射、手工导入，不改成本。需查看商品。 | 零售价和采购成本的用途不同。未见评论，未核真实交易。精简链接重查失败，保留读到的公开分类链接。 |
| [E149 Shopify App Store · CostSentry](https://apps.shopify.com/costsentry) | A · 2026-08-19（应用上架日，非费率生效日） | 按 SKU 或品牌与部件号比较供应商成本，免费档列1名供应商和监测1,000个货号，含每周摘要。 | 监测上限并非每次导入额度。未见评价，功能属披露。 |
| [E150 Shopify Community · CostRift 开发者](https://community.shopify.com/t/free-tool-to-compare-supplier-price-list-updates-and-catch-margin-changes/684485) | B · 2026-09-20（开发者首帖） | 开发者称可在浏览器本地比较新旧供货表，找出增减和待审行，核心比较免注册，正在征集试用者。 | 招募含宣传性质。不能当商家需求、商家采用或安全审计。 |
| [E085 Shopify App Store · Ablestar Bulk Product Edit](https://apps.shopify.com/bulk-product-editor) | A · 未见明确发布日期 | 免费档有10商品上限，付费 Basic 显示月费¥4,840 JPY，含60天历史、定时和不限单次商品数。 | 地区展示会变，不能直接换作英国实收，撤销范围未测。 |
| [E086 Shopify App Store · Matrixify](https://apps.shopify.com/excel-export-import) | A · 未见明确发布日期 | 免费试档10个产品等，Basic 月费$20，支持 Excel、CSV 导入导出。 | 未核货币结账和具体工作簿兼容性。 |
| [D120 Shopify App Store](https://apps.shopify.com/bulk-product-editor/reviews?page=46) | B · 2023-12-05 | 批量改数千件商品。手工维护慢，在当前工具未遇阻。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [D121 Shopify App Store](https://apps.shopify.com/bulk-product-editor/reviews?page=2) | B · 2025-12-16 | 批量补5000件缺项。日更商品，现用替换功能已能解决。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [E129 CFOtech UK · Feedstead 发布报道](https://cfotech.co.uk/story/feedstead-launches-shopify-supplier-price-review-tool) | B · 2026-09-09（报道刊发日） | 报道描述按准确 SKU 比较、审核大幅度改动、无匹配写入报告。免费处理200行，Workspace 每月US$29含配置复用。 | 发布报道可能来自供应方，未独立确认运营状态、用户和销售。 |
| [E130 Capterra · Feedstead](https://www.capterra.com/p/10185787/Feedstead/) | B · 2026-10-21（目录更新） | 列出免费免注册200行、浏览器处理、复用供应商映射，订阅起价$29/月。 | 非实测。与发布稿可能同源，不能当成两笔需求，也没有已核销量。 |
| [E087 Sheet2Store · Pricing](https://sheet2store.com/pricing) | A · 未见明确发布日期 | 列出免费对比、更新文件$9、整份解锁$19，可按条码、SKU、名称与变体匹配。 | 币种、非标准表头及保留政策待核，未实测。 |
| [E131 Sheet2Store · Product upload service](https://sheet2store.com/done-for-you) | B · 未见明确发布日期 | 除自助转换还可交由人工，按文件质量和商品数给固定报价。 | 代转换范围与纯复核不同，人工价、成交和地域未核。 |
| [E089 Shopify Community · Supplier price CSV review](https://community.shopify.com/t/supplier-price-csv-review-50-for-up-to-100-existing-shopify-variants/687149) | B · 2026-09-24 | 100行以内一份供货表和一份导出，标价US$50，3天交付含一次修订、差异和异常清单。 | 仅售方报价，未知订单数，与其他案例的卖家独立性未证实。 |
| [E002 竞品报价·Shopify 社区](https://community.shopify.com/t/supplier-price-list-doesnt-match-your-catalog-95-reconciliation-pilot/679730) | B · 2026-09-09 | 开发者公开测试US$95人工核价，一对表各不超250行、25组异常、一次修订。 | 明确称案例为虚构演示，不作收入或需求证据 |
| [E001 竞品开发者·ImportReady](https://community.shopify.com/t/offering-a-browser-tool-that-checks-and-fixes-product-import-csvs-for-shopify-18-month-25-products-free/726840) | B · 2026-12-02 | 自报浏览器本地处理供应商表、标错、导出，免费查25产品，$18/月。 | 卖方在社区报出的价格，币种未明确，未证实成交、性能或存续 |
| [E059 英国 FCDO · December 2026 consular rates](https://www.gov.uk/csv-preview/6b0d9b54c29db7468056c298/consular-exchange-rates-December-2026.csv) | A · 2026-12-01（月表更新日） | 领事折算表每£1约合CNY9.10、USD1.36、AUD2.06、CAD1.94、EUR1.25。 | 仅统一预算情景，不是即期交易价、税务或实际结算汇率 |
| [E074 Shopify Community · Guidelines](https://community.shopify.com/guidelines) | A · 未见明确发布日期 | 推广限定 Ask and Offer 板，披露关系与费用。禁通用、模板或 AI 生成帖子，禁无共识私联，回复不索联络。 | 板规可变，不能将访问量当可获得名单 |
| [E091 Freelancer · Support](https://www.freelancer.com/support/General/communicating-or-paying-outside-freelancer-com?no_third_party_tracking=true&w=f) | A · 未见明确发布日期 | 请用户举报尝试场外联络或支付，平台线索在站内闭环。 | 具体工作协议和争议处理另核。 |
| [E132 Shopify · 英国合作伙伴目录](https://www.shopify.com/uk/partners/directory/services?locationCodes=loc-gb&sort=DEFAULT) | A · 未见明确发布日期 | 列出迁店服务，包括带入商品资料和订单历史，可定位合作角色。 | 访问从服务页跳转目录，不能爬联络人或推断在招募，非冷联络许可。 |
| [E090 Freelancer · Fees and Charges](https://www.freelancer.com/feesandcharges) | A · 未见明确发布日期 | 固定价承接方接单通常收10%或US$5取高，计时10%。免费会员起始每月6次投标，部分标的有US$20或更高可用余额要求。 | 未核地区税费、提现、账户资格及预付，费率会变。 |
| [E060 英国 ICO · Data minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/) | A · 未见明确发布日期 | 个人信息限于目的所需，定期检查不需要的信息。 | 页面提示随法规调整复核中，进入真实试点前再检查 |
| [D201 Freelancer](https://www.freelancer.co.uk/projects/data-analysis/excel-supplier-pricing-update) | B · 页面显示4个月前 | 180条产品核4家供应商价格。720个价格点需核验，表格还缺利润列。 | 主要缺口是是否单买复核，不含上架。仅见公开委托，未核预算执行及雇主地域。 |
| [D006 Shopify Community](https://community.shopify.com/t/bulk-upload-prices-for-variant-products/192061/1) | B · 2023-02-15 | 批量更新价格。单规格能工作，多规格商品变体据称被移除。 | 主要缺口是是否单买复核，不含上架。身份、发生率、金额与当前版本均未独立复现。 |
| [D200 Freelancer](https://www.freelancer.co.uk/projects/data-entry/shopify-store-pricing-listing-overhaul) | B · 页面显示2个月前 | 全店重核变体价格。要求价格一致并补齐产品资料。 | 主要缺口是是否单买复核，不含上架。仅见公开委托，未核预算执行及雇主地域。 |
| [D195 Freelancer](https://www.freelancer.com/projects/data-analysis/Excel-Commerce-Pricing-Reports) | B · 页面显示7个月前 | 复用供应商 CSV 和 XLSX。要保留加价公式、找出前后变化，减少重新映射。 | 主要缺口是是否单买复核，不含上架。仅见公开委托，未核预算执行及雇主地域。 |
| [E050 Stripe UK · Pricing](https://stripe.com/gb/pricing) | A · 未见明确发布日期 | 英国标准卡1.5%加£0.20，欧盟卡2.5%加£0.20，英国高端卡另档。 | 地区、卡类型、结汇、退款、争议、税费及额外产品不同，开户资格未核 |

### 本簇全部需求原页

[D001](https://community.shopify.com/t/inventory-values-deleted-from-csv-upload/260795)、[D002](https://community.shopify.com/t/how-to-update-product-prices-without-deleting-images-in-bulk-editing/25814/1)、[D003](https://community.shopify.com/t/can-i-change-product-prices-via-csv-without-affecting-other-properties/290296)、[D004](https://community.shopify.com/t/how-can-i-efficiently-update-prices-using-a-csv-file/138448)、[D005](https://community.shopify.com/t/how-to-update-product-prices-without-losing-configurations/58839)、[D006](https://community.shopify.com/t/bulk-upload-prices-for-variant-products/192061/1)、[D120](https://apps.shopify.com/bulk-product-editor/reviews?page=46)、[D121](https://apps.shopify.com/bulk-product-editor/reviews?page=2)、[D195](https://www.freelancer.com/projects/data-analysis/Excel-Commerce-Pricing-Reports)、[D196](https://www.freelancer.com/projects/data-entry/convert-vendor-csvs-shopify)、[D197](https://www.freelancer.com/projects/data-entry/edit-pricing-shopify-site-for)、[D198](https://www.freelancer.co.uk/projects/excel-macros/excel-data-entry-update-supplier)、[D199](https://www.freelancer.co.uk/projects/data-analysis/match-update-inventory-excel)、[D200](https://www.freelancer.co.uk/projects/data-entry/shopify-store-pricing-listing-overhaul)、[D201](https://www.freelancer.co.uk/projects/data-analysis/excel-supplier-pricing-update)、[D219](https://community.shopify.com/t/fixed-market-price-columns-in-csv-not-working-after-summer-25-update-markets-catalogs/418661)、[D220](https://community.shopify.com/t/changing-the-cost-price-of-each-products-variant/397744)、[D222](https://community.shopify.com/t/stocky-costs-not-syncing-to-shopify/563163)、[D223](https://community.shopify.com/t/supplier-sku-and-shop-sku-in-purchase-orders/247864)、[D224](https://community.shopify.com/t/how-do-you-ensure-youre-getting-the-best-prices-on-products-from-suppliers-distributors/396012)、[D225](https://community.shopify.com/t/importing-products-using-the-upc-to-overwrite-not-the-handle/405628)、[D226](https://community.shopify.com/t/how-do-you-manage-pricing/408441)
