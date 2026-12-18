from core import *
from decimal import Decimal as M, ROUND_HALF_UP

inputdata = getcsv(S / 'scenario_inputs.csv')
fin = getcsv(S / 'financial_scenarios.csv')


def money(num, places=2):
    n = M(str(num))
    return (
        ('−' if n < 0 else '')
        + '£'
        + format(abs(n).quantize(M(1).scaleb(-places), rounding=ROUND_HALF_UP), ',.' + str(places) + 'f')
    )


def pr(g):
    a = next(v for v in inputdata if v['opportunity_id'] == g)
    return ('¥' if g == 'STORE' else '£') + str(a['local_price'])


def fm(g):
    return [(a, b) for a, b in zip(inputdata, fin) if b['opportunity_id'] == g]


def reportfinance(g):
    cases = fm(g)
    a, b = cases[1]
    price = pr(g)
    case1 = table(
        [
            '情景',
            '付费 / 有效报价',
            '获客总分钟＋现金',
            '交付＋支持分钟/人',
            '预留退款',
            '支付率＋每笔固定',
            '每单基础设施',
            '年内额外订单/人',
        ],
        [
            (
                x['scenario'],
                x['new_payers'] + '/' + x['prospects'],
                x['acquisition_minutes'] + '＋' + money(x['acquisition_cash_gbp']),
                x['delivery_minutes'] + '＋' + x['support_minutes'],
                str(round(float(x['refund_rate']) * 100)) + '%',
                f"{float(x['payment_rate']) * 100:g}%＋" + money(x['payment_fixed_gbp']),
                money(x['variable_infra_gbp']),
                x['expected_repeat_orders_12m'],
            )
            for x, r in cases
        ],
    )
    case2 = table(
        ['情景', '每单支付费', '客服人工', '完整 CAC', '毛利 / 毛利率', '12月毛利 LTV', '首单贡献'],
        [
            (
                r['scenario'],
                money(r['payment_fee_gbp']),
                money(r['support_gbp']),
                money(r['cac_gbp']),
                money(r['gross_profit_gbp']) + ' / ' + format(float(r['gross_margin_pct']), '.1f') + '%',
                money(r['ltv_12m_gbp']),
                money(r['first_order_contribution_gbp']),
            )
            for x, r in cases
        ],
    )
    case3 = table(
        [
            '情景',
            '现金 / 经营 / 含开发回收（月付费人数）',
            '月产能上限',
            '全成本打平',
            '多30分支持后首单',
            'CAC翻倍后首单',
        ],
        [
            (
                r['scenario'],
                ' / '.join(r[k] for k in ['be_cash_payers', 'be_operating_payers', 'be_full_payers']),
                r['capacity_payers_month'],
                r['full_be_feasible'],
                money(r['first_order_if_extra_30min_gbp']),
                money(r['first_order_double_cac_gbp']),
            )
            for x, r in cases
        ],
    )
    fee = (
        '若有合规大陆收款主体，使用人民币直收、按每英镑9.10元折算，0.6%至1%是参考范围，基准0.8%是假设。{ps3.1 fx1.2}'
        if g == 'STORE'
        else '以可获批的英国直收主体为假设，基准用英国标准卡费用。保守档5%为压力参数，不能当作公开费率。{ps1.0}'
    )
    return '\n\n'.join(
        [
            cite(
                f'**同一试价 {price}，每笔以英镑计。以下全部是待测假设。** {fee}直收假设平台抽成为0、运行时 API 为0。接单平台另算，不能据此承诺到账。'
            ),
            case1,
            case2,
            f"每月服务器或文件托管预算 {money(a['monthly_hosting_gbp'])}，固定维护 {a['monthly_upkeep_hours']} 小时折 {money(b['monthly_maintenance_gbp'])}。开发按 {a['build_hours']} 小时及新增现金 {money(a['build_cash_gbp'])} 计，共 {money(b['build_total_gbp'])}，按6个月回收。经营固定成本加开发分摊后每月 {money(b['monthly_full_fixed_gbp'])}。",
            case3,
            f"以£20/小时计自身工时，首单贡献扣获客，毛利 LTV 不扣获客。无复购时 LTV 就是首单毛利。基准价格下调20%后首单 {money(b['first_order_if_price_minus_20pct_gbp'])}，工时改按£30后为 {money(b['first_order_if_hourly_30gbp'])}。产能是每月100小时下的理想上限。无解表示每增加一名新客也不能补固定费。详见[输入](../../strategy/scenario_inputs.csv)、[30个结果](../../strategy/financial_scenarios.csv)及[公式](../../strategy/business_model.md)。",
        ]
    )


def runfinancial():
    summary = table(
        ['项目', '试价', 'CAC', '毛利 LTV', '首单贡献', '计入开发后每月打平 / 产能', '工时£30后首单'],
        [
            (
                f"[{r['product']}](../opportunities/detailed_reports/{filename(g)})",
                pr(g),
                money(r['cac_gbp']),
                money(r['ltv_12m_gbp']),
                money(r['first_order_contribution_gbp']),
                r['be_full_payers'] + ' / ' + r['capacity_payers_month'],
                money(r['first_order_if_hourly_30gbp']),
            )
            for g in order[:10]
            for a, r in [fm(g)[1]]
        ],
    )
    d = (
        cite("""# 一人经营能否算过来

2026年12月12日 · 英镑 · 静态决策模型

## 执行摘要

£59 的供货调价复核，若每20份有效报价有3名新客、每批获客总计3小时和£6、每单交付含支持45分钟，按£20/小时计，首单贡献约£17.67。本人时间改为£30/小时时仅剩£0.17。尚无真实成交、流量或人工日志。**最先要测的是获客时间和处理异常的时间。**

培训表定制在同样时薪下单笔余量更高，但小团队是否愿出£119、责任能否明确都未知。按客对账只剩£4.39，稍有改版就转负。退租、迁移和施工报告的基准首单贡献为负，结算复核即使单位为正，全成本打平也超出设定产能。以上结论取决于假设，不代替市场评分。

## 基准横向比较

TABLE

毛利 LTV 只取12个月，未扣 CAC。全成本打平按新客首单计算，复购不用于证明可行。产能是时间约束，不是能找到的买家数。按人民币定价的项目先换算为英镑。其余均为试验报价，跨境需重算。

## 哪些是公开价格，哪些是假设

- 收款。英国标准卡费率1.5%加£0.20，欧盟卡2.5%加£0.20。基准与乐观使用前者，保守5%加£0.20是含额外结算摩擦的自设压力值。原卡费在退款时通常不退，模型按全票面计费。Payment Links 可作获批后的直收入口，不存在本项目已开通的假设。{ps1.0 px2.0}
- 大陆。微信支付 PC 页面列按类目一般0.6%到1%，模型依次取1%、0.8%、0.6%且不另设每笔固定费。只适用于假设中的合资格商户。外币仅用英国领事部门2026年12月表做情景换算，每£1折¥9.10、US$1.36、C$1.94、A$2.06、€1.25，不作会计、税务或实收汇率。{ps3.1 fx1.2}
- 直收文件或人工服务，无应用商店抽成。零平台费不适用于平台获客订单；若在 Freelancer 承接固定价项目，通常在获授并接受时收10%或US$5取高，客户一侧另有费用。站内沟通与收款，禁以低手续费为由导出客户。起始免费投标数有限，部分项目要求可用余额。{ffco.1 fcon.2}
- 成本未包括所得税、增值税、注册、专业责任险、争议罚款、提现及已有设备折旧。主体、客户类型和交付自动化程度可能改变税费、消费者撤回及服务条款。真实报价前先确认合规主体及含税价格，无法确认就不收款。{legeuv.0 legukc.0 adeu.0}
- 所有客户数、转化、获客时长、营销现金、退单率、重复订单、基础设施和开发工时都是规划变量。无用户画像推导的工资假设，£20只是经营者对自己时间的估值，另测£30。已有设备和获许可软件为前提。运行时无需模型，API 为0。若开发工具产生边际费或要另购许可，计入开发现金，先审批。
- 月托管是小规模文件或静态说明页的预算占位。单笔基础设施是临时传输、存储与交付耗材预留，不含生产设备。每月固定维护只含日常兼容性检查与支持文档，不重复计入单笔答疑。

## 可复算口径

从[输入参数](scenario_inputs.csv)到[完整结果](financial_scenarios.csv)同一产品固定报价，仅改变运营假设。每个新客首单一笔，先计入付款订单，再按比例预留全额退款损失。获客分母包含可能随后退款的首付者。试点的继续门槛另要求未退的净付款人数。保守、基准、乐观是联动情景，不是概率分布或收入预测。

| 量 | 算法 |
| --- | --- |
| 票面 P、净销售 R | P＝本币报价 ÷ 每英镑本币数。R＝P × (1−退款率)。 |
| 支付及平台 | 票面 × 支付率＋固定费，另计票面 × 平台率。真实最低收费或阶梯费用按渠道替换本行，避免重复计算同一收款费用。 |
| 完整 CAC | (一批获客现金＋全部获客分钟 ÷ 60 × 时薪) ÷ 同批首付新客。含筛选、无效线索、演示、跟进与失败投标。零成交时报告未回收投入，CAC 不可估。 |
| 贡献毛利 G | R−支付费−平台费−API−单笔基础设施−(交付分钟＋单客支持分钟) ÷ 60 × 时薪。管理口径毛利率＝G ÷ R。 |
| 首单贡献 U | G−完整 CAC。在已扣平台抽成的订单中，CAC 只含额外获客开支与工时。 |
| 12个月毛利 LTV | G × (1＋每位客户年内额外同价订单期望数)。假设复购成本结构相同且无需重新获客。若另花销售工时，应再扣掉。零复购情形为 G。 |
| 固定支出 | 现金固定费 H＝月托管＋其他固定现金。经营固定费 F＝H＋月维护工时 × 时薪。全成本 F*＝F＋(开发现金＋工时价值) ÷ 6。 |
| 月打平人数 | 现金打平＝H ÷ (U＋交付、支持和获客工时价值)。经营打平＝F ÷ U。全成本打平＝F* ÷ U。均向上取整，分母非正则无解。现金口径不含一次性启动现金。 |
| 可用产能 | 向下取整[(100−月维护小时) ÷ 单个新客总小时]。第一个月还应减开发和验证工时。未获客时没有这份收入。 |
| 单位底价 | (每客 CAC＋交付与支持＋API＋单笔基础设施＋支付固定) ÷ (1−退单率−支付率−平台率)。不含固定费、税或目标利润。 |
| 批次最少新客 | 使 G × 人数严格高于本批总获客投入的最小整数。高于可用线索数则该批无法打平。 |

CSV 结果保留4位小数便于验算，正文金额按分展示，打平人数先用未舍入数字计算。决策依赖范围和方向，精度不代表估计可信度。

## 反算第一份委托

| 一批20个有效报价 | 影响 |
| --- | --- |
| 0人付 | 获客投入£66未回收。禁止把CAC写成£0。 |
| 1人付 | CAC £66，首单贡献−£26.34。 |
| 2人付 | CAC £33，首单贡献£6.67，只够再试，尚不能确认可持续。 |
| 3人付 | CAC £22，首单贡献£17.67。£59 × 95% − £1.085 − £0.30 − £15 − £22＝£17.665。 |
| 费用翻倍或多改表 | CAC 翻倍时−£4.34，多30分钟交付则£7.67。二者分开施压。 |
| 站内佣金替代直收 | 按£59等值，10%为£5.90，高于US$5折算。仅替换支付渠道，首单贡献降至£12.85，未扣提现与汇差，站内获客时长也要重估。{ffco.1 fx1.2} |
| 比预期更难触达 | 若20份报价要用6小时而非3小时，其他不变，CAC £42，首单贡献−£2.34。达成3单就不再足够。 |
| 收入另留10% | 再划出£5.90风险准备金，首单余£11.77。这是压力参数，不是法定税率。 |

大陆订单若来自猪八戒，不得引导站外交易，包括复购。简版与交易规则页的技术费下限不同，同为20%上限。按¥399和£1兑¥9.10，以20%代替直收0.8%，单笔贡献从£4.39变为约−£4.03，尚未扣可能适用的基础软件费。约10.80%的总渠道费即触及本情景的零贡献线。类目不明或需另交押金时暂停。{zrule.0 zrule2.0 zfees.0}

平台提款还受最低余额和费用约束。平台显示成交、中选、托管、已释放、已实际结算要分开记。{ffco.1} 所有外部动作仍需授权，付款账户、服务地区、退款处理或税费有一项未准备好时，只做内部核验。

## 本地复算

在项目根目录执行下列命令，仅用 Python 3 标准库。默认只读。改价或换时薪时另存输入副本，输出路径必须此前不存在。模型不会更改原报告或发出网络请求。

~~~sh
python3 tools/recalculate.py
python3 tools/recalculate.py --input strategy/scenario_inputs.csv --output strategy/alternative_results.csv
~~~

对应证据和报价逻辑可从[排名](../opportunities/rankings.md)进入每份单项报告，实际实验日志的口径见[验证指标](../validation/validation_metrics.md)。""")
        .replace('TABLE', summary)
        .replace('；若', '。若')
    )
    write(S / 'business_model.md', d)


if __name__ == '__main__':
    runfinancial()
