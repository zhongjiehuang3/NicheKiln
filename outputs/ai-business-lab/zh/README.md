# AI Business Lab　全球商业机会研究

**2026 年 12 月 12 日　研究快照 1.0**　中国大陆与全球英语市场

当前建议是**暂不开发完整产品**。获得相应许可后，优先测试是否能为英语 Shopify 商户提供 £59 的供货调价人工复核。当前没有实际交易，也未启动三项试验。所有现金上限和报价都是计划参数。

## 从哪里开始

| 想解决的问题 | 入口 |
| --- | --- |
| 几分钟读完决定 | [两页决策简报 PDF](reports/decision_brief.pdf)　[执行摘要](reports/executive_summary.md) |
| 第一个付费客户从哪里来 | [14 天与 30 天行动和停止标准](strategy/final_recommendation.md)　[试验手册](validation/field_guide.md) |
| 为什么只有 76 分，什么时候换题 | [24 个方向及评分理由](opportunities/rankings.md)　[评分规则](opportunities/scoring_model.md)　[反向审查](opportunities/red_team.md) |
| 哪个地区适合先试 | [中英及各地比较](research/market_research.md)　[世界银行可比背景值](research/regional_indicators.csv) |
| 如何核查一条判断 | [来源索引](research/evidence_index.md)　[逐条日期及原文比对记录](research/verification_log.csv)　[取样与去重](research/methodology.md) |
| 自己改时薪、报价和获客工时 | [交互测算工作簿](strategy/decision_model.xlsx)　[成本拆分及压力测试](strategy/business_model.md) |
| 怎么开始或结束试验 | [三项低成本验证](validation/top_3_experiments.md)　[指标和记录方式](validation/validation_metrics.md)　[渠道时间预算](validation/channel_limits.csv) |
| 上一轮做到哪里 | [任务状态](TASKS.md)　[进度及改判记录](PROGRESS.md)　[访问限制](research/access_limits.md)　[质量检查](reports/quality_checks.md) |

解压后保留完整目录，以便本地链接和图表工作。Markdown 用支持表格的阅读器查看。点击 D 或 E 编号会进入外部原页，需联网。报告、数据、财务工作簿和五个 Python 工具可在本地使用，无需外部账户、付费接口或客户文件。

## 前十份专题

| 排名 | 方向与分数 | 排名 | 方向与分数 |
| --- | --- | --- | --- |
| 1 | [供货调价复核　76](opportunities/detailed_reports/01_SKU.md) | 6 | [定制单分批拣货　69](opportunities/detailed_reports/06_PICK.md) |
| 2 | [培训到期表修整　75](opportunities/detailed_reports/02_CERT.md) | 7 | [退租逐室核对　68](opportunities/detailed_reports/07_RENT.md) |
| 3 | [按客出对账表　71](opportunities/detailed_reports/03_STORE.md) | 8 | [相册迁移验收　67](opportunities/detailed_reports/08_MIG.md) |
| 4 | [到货配签　70](opportunities/detailed_reports/04_LABEL.md) | 9 | [施工照片交付页　66](opportunities/detailed_reports/09_JOB.md) |
| 5 | [手作旧表复价　69](opportunities/detailed_reports/05_CRAFT.md) | 10 | [结算差异标注　65](opportunities/detailed_reports/10_PAY.md) |

分数用于决定调查顺序。全部都缺同范围、同价的独立订单。价格、转化、维护、人工成本与复购的情景变量可以修改，不能把财务模型当收入预测。

## 可复用的数据

1. [381 条 JSONL](research/sources.jsonl)以 source_id 为主键。D001 至 D226 是需求原页，E001 至 E155 是产品、法规、渠道、统计等背景资料。每个编号可追到 URL、日期或日期缺口、当时的短摘、摘要、局限与等级。5 个链接同时支持用户陈述与产品标价，需求未重复计数。
2. [226 条需求 CSV](research/raw_demand_signals.csv)按 demand_id 连接 D 编号，按 cluster_id 连接[主任务簇](research/demand_clusters.json)和[候选机会表](opportunities/opportunity_database.csv)的 opportunity_id。每条需求只归一个主任务。原页数不能当作自然人数或市场份额。
3. [严格子样本](research/strict_sample.csv)为 127 条。core_signals 与 n_core 指 B 级数，衡量原文具体程度。原文是否包含要卖的那一步，另看[前三项贴合度](research/pilot_evidence_fit.csv)的 K、O、S。核心动作、相邻任务、价格或已有解法反例，与付款类型不能混用。
4. [评分敏感性](opportunities/sensitivity.csv)按同一代号连接。[财务输入](strategy/scenario_inputs.csv)与[财务结果](strategy/financial_scenarios.csv)按 opportunity_id 和 scenario 一对一连接。人民币票价为本币，统一成本列为英镑。费率输入使用小数，输出 gross_margin_pct 使用百分数值。CSV 以 UTF-8 BOM 保存。空值代表未取得，0 是有意义的数值。
5. [关键词日志](research/search_log.csv)记录查询与返回数。[未读到正文](research/open_failures.csv)包括重试。原始网站随时间变化，应结合[访问口径](research/access_limits.md)使用。正文匹配结果不证明陈述内容真实，也不保证链接以后可用。

## 本地检查与查找

在本目录执行。工具仅依赖 Python 3.9 及以上的标准库。只想读报告时不必运行。

~~~sh
python3 tools/validate.py --integrity
python3 tools/lookup.py D225 E146
python3 tools/lookup.py --topic SKU --fit K
python3 tools/lookup.py --market CN --pay P --format jsonl
python3 tools/lookup.py --strict --contains 价格
python3 tools/recalculate.py
python3 tools/pilot.py
~~~

[查找工具](tools/lookup.py)按编号、市场、付款类型、证据强度或关键字过滤。使用 --format jsonl 时，标准输出每行一条结果，匹配数另发至标准错误。[校验工具](tools/validate.py)验证这份固定快照的分组、门槛、情景、链接和财务表格，--integrity 同时检查 [SHA-256 清单](MANIFEST.sha256)。文件改动后摘要理应不同。本地校验不会重新访问网站。

### 用自己的成本测算

工作簿的「决策」D4 输入 1、2 或 3。「参数」G4 修改时薪，I4 修改每月总工时。黄色底蓝字是输入，其他值按公式联动。费用为零时输入 0，留空会提示待填。首单贡献显示三位小数，报告按十进制四舍五入至分，实际支付按渠道账单为准。工作簿不会写回 CSV。

若要批量重算，先把 [scenario_inputs.csv](strategy/scenario_inputs.csv) 复制到另一个工作目录修改，再用[测算工具](tools/recalculate.py)指定 --input 和尚不存在的 --output 文件名。真实零成交时用试验日志，不能用正数情景代替。复制两张空表到独立试验目录后，[试验工具](tools/pilot.py)可用 --folder 指向该目录。见[完整记录说明](validation/validation_metrics.md)。

## 下一轮如何接续

看[下一轮研究手册](research/next_round.md)。[重排工具](tools/rescore.py)可以由原始证据和人工评分生成新一轮候选表、复核清单和四套排名，不修改当前版本。

- 先复制到新的日期目录，保留这份快照及核验清单。在新目录记录开始时间、拟推翻的问题、允许的数据来源和要看的反例。不能因为上次有链接就自动视为当前有效。
- 新需求从 D227 起，背景来源从 E156 起，不复用旧号。核对原文和时间，再按主题号、同一应用同一条评论、短摘和转载检查。新资料无法定位正文时只进入检索或失败日志。保留冲突和已解决线索。
- 更新主任务、付费与证据等级，按六维锚点逐项写理由和引用。原分、调整、原因与新分写入进度日志。更新敏感性表和前十专题。财务假设变化应保留新版本，按同口径复算。校验程序中的快照数量是此版本的回归基线，扩样时需在副本里更新预期并人工复核。
- 只有在明确取得许可后才进行对应的真实对外动作。首轮从获准当天起计，按先后锁定样本和失败成本。暂停后不得自动联络、付费、追踪或部署。资料不足或新批次尚未到时，保留待定状态。
