from score import *
from decimal import Decimal as Dec, ROUND_HALF_UP

a = """001 O 库存事故发生在导入阶段，未说要比对供应表
002 O 年度改价触发图片问题，未披露旧新比对
003 O 询问只更改单价时如何保留其余属性
004 O 确有供应表，但转换格式和逾万货号超过小批范围
005 O 担心通用导入损害其他字段
006 O 变体被移除的风险发生在写入阶段
120 S 现用批量编辑有用，支出对象未对准只读复核
121 S 现用替换功能已能处理缺项
195 K 要找前后价格变化，也要可复用公式和报表
196 O 季度更新明确，委托主体为完整的目录转换和维护
197 O 指定人工进店改价并拒绝批量导入，专卖报告难满足
198 K 明确要求核验供货成本，追踪变化和做汇总
199 O 要处理未匹配项，主要结果是合成库存主表
200 O 同时要重做商品资料和价格，范围更大
201 K 明确核对四方报价，同批还有补利润列和扩大样本的要求
219 O 多市场售价不一致，超出单币种核对
220 O 希望向多个变体批量填成本
222 O 同步后资料缺失，可能要修复连接
223 O 要在采购单自动带出编码
224 O 需要跨来源找价，买方没有提供统一的两份表
225 K 明确要按不同编码对应商品后改价，仍可能要直接写回
226 K 有收到发票后查价、改表和改店的顺序，是否单买其中一步未知
077 K 五年到期与临期区分要落在表格
078 K 多种有效期按课程批量应用
079 K 区分永久资格及不同有效期
080 K 区分不适用、空白和逾期
081 K 复训周期与多级预警
082 K 用完成日推导到期日
083 O 重点是车队证照和不同团队的推送
084 O 重点是批量采集新证书和表单长度
085 O 重点是自动变更消息节奏
129 S 已有托管产品，价格评价附利益披露
202 K 续期与完成状态联动，未核制表人规模
203 K 增加课程或证书类型且不破坏公式，另有部门与地点要求
204 K 明确做培训到期标记，项目年代久远
205 O 证书提醒并避免重录，超出无连接工作簿
206 K 明确扩展训练矩阵与逾期标记，同时有文件版本要求
018 O 缺货和退货会进入对账，主任务是跨批验货
019 O 设备适配和日常核算
020 S 的确要部分功能，但偏好开源并非按客户出表
021 O 要定制收据，愿付的是云财务系统
032 O 对账信息展示和纸张不合意，未要求保存某客户旧表
033 S 对历史价和位置查询满意，订费购买整套
034 S 赊账统计已经有现成方案
138 O 有打印定制预算，未说明按客户套账表
139 S 不接受通过客服查询价格
140 S 旧版多端收费争议，仅支持相邻历史付费
163 S 明确为货号功能购买，未购买模板
164 S 员工权限已有解法
165 S 现能直接拉未结明细，不清楚导出入口
216 K 提到按每位客户的格式分别生成对账表。来自技术方转述，买方身份和单店频率未知
217 O 复杂工序和权限的一部分，自动打单不足以支撑此报价"""
tags = {'K': '含核心动作', 'O': '邻近任务', 'S': '已有解法或价格反例'}
M = {}
rows = []
stats = []
focus = order[:3]
for l in a.splitlines():
    i, tag, reason = l.split(' ', 2)
    sid = 'D' + i
    assert sid not in M
    r = by_id[sid]
    g = r['topics'][0]
    assert g in focus
    rec = dict(
        opportunity_id=g,
        demand_id=sid,
        fit_code=tag,
        reading=tags[tag],
        justification=reason,
        payment_code=r['payment_signal'],
        same_scope_settlement='未核实',
        source_name=r['source_name'],
        url=r['url'],
        published=r['published'],
        date_note=r['date_note'],
        retrieved=r['retrieved'],
        reliability=r['reliability'],
    )
    M[sid] = rec
    rows.append(rec)
assert set(M) == set(x['source_id'] for g in focus for x in mix[g])
putcsv(R / 'pilot_evidence_fit.csv', rows)


def lnk(s):
    return '、'.join(link(by_id[x]['source_key']) for x in s.split())


for g in focus:
    t = [x for x in rows if x['opportunity_id'] == g]
    co = [x for x in t if x['fit_code'] == 'K']
    stats.append(
        (
            label(g),
            len(t),
            len(co),
            sum(z['fit_code'] == 'O' for z in t),
            sum(z['fit_code'] == 'S' for z in t),
            sum(z['payment_code'] == 'T' for z in co),
            sum(z['payment_code'] in ['P', 'W'] for z in co),
            lnk(' '.join(z['demand_id'] for z in co)),
        )
    )


def citation(t):
    return re.sub(r'\{([DE]\d{3}(?: [DE]\d{3})*)\}', lambda m: lnk(m[1]), t)


def euro(v):
    return ('−' if v < 0 else '') + '£' + format(abs(v).quantize(Dec('0.01'), rounding=ROUND_HALF_UP), '.2f')


def rnd(v, fmt='0.01'):
    return format(v.quantize(Dec(fmt), rounding=ROUND_HALF_UP), 'f')


inputs = [
    x for x in getcsv(S / 'scenario_inputs.csv') if x['opportunity_id'] in focus and x['scenario'] == '基准'
]
ceiling = []
tab = []
for r in inputs:
    g = r['opportunity_id']
    h = Dec(r['owner_gbp_per_hour'])
    buyers = Dec(r['new_payers'])
    n = Dec(r['prospects'])
    cash = Dec(r['acquisition_cash_gbp'])
    mins = Dec(r['acquisition_minutes'])
    cap, required = map(Dec, {'SKU': (25, 10), 'CERT': (40, 20), 'STORE': (20, 4)}[g])
    p = Dec(r['local_price']) / Dec(r['local_per_gbp'])
    variable = (
        p * Dec(r['payment_rate'])
        + Dec(r['payment_fixed_gbp'])
        + Dec(r['api_gbp'])
        + Dec(r['variable_infra_gbp'])
        + p * Dec(r['platform_rate'])
    )
    gp = (
        p * (1 - Dec(r['refund_rate']))
        - variable
        - h * (Dec(r['delivery_minutes']) + Dec(r['support_minutes'])) / 60
    )
    maxcac = min(cap, gp - required)
    maxminutes = (buyers * maxcac - cash) * 60 / h
    capPer = maxminutes / n
    lost = gp - (cash + (n * 15) * h / 60) / buyers
    a = Dec(15) * n * h / 60 + cash
    extra = math.ceil(a / maxcac)
    tab.append(
        (
            label(g),
            f'{int(buyers)}/{int(n)}',
            euro(cap),
            rnd(mins / n),
            rnd(maxminutes, '1'),
            rnd(capPer),
            euro(lost),
            extra,
        )
    )
    ceiling.append(
        dict(
            opportunity_id=g,
            quotes=n,
            minimum_paid_for_gate=buyers,
            cash_outlay_gbp=cash,
            hourly_gbp=h,
            gross_profit_expected_gbp=rnd(gp, '0.0001'),
            cac_limit_gbp=cap,
            minimum_first_order_contribution_gbp=required,
            effective_max_cac_gbp=rnd(maxcac, '0.0001'),
            planned_acquisition_minutes=mins,
            ceiling_acquisition_minutes=rnd(maxminutes, '0.01'),
            ceiling_minutes_per_qualified_quote=rnd(capPer),
            contribution_at_15min_per_quote_gbp=rnd(lost, '0.0001'),
            minimum_payers_at_15min=extra,
        )
    )
putcsv(V / 'channel_limits.csv', ceiling)
body = """# 三个试验究竟有多少贴近的证据

2026年12月12日 · 反向审查 · 仅审前3名，结论适用于当前交付范围

## 先问愿意为什么付钱

最能改变决定的发现是 **三组里都没有人被核实按现在的范围和价格成交**。调价复核有工作流、培训表有制作预算、大陆对账有整套软件的付款自述。后一步都要检验买家是否愿意单独买那张表和一次解释。

FIT

[逐条分级及理由](../research/pilot_evidence_fit.csv)覆盖三组全部52条，属于226条中的子集。K 只表示文字里明确出现要交付的关键动作，可以同时要求更多。O 主要在上游或下游。S 优先标出现有方案足够或付费对象错误等反证。编码是研究者对工作流的判断，可逐条改判。它与原始材料等级、日期筛选和付费码各自独立。表中 T 属于外包，P 或 W 指相关付费自述或意向。任何一个 K 都不能自动推导为同范围买家。

- **调价复核**的关键动作是核供货价变化或按不同键对应商品。两位商家的表述最接近使用场景。3项核心委托还包含报表、成本分析等工作。旧中选项目只接受进店逐项修改，恰好会被本轮拒绝。{D225 D226 D195 D198 D201 D197}
- **培训到期表**的关键动作是把到期周期、特例和状态维护做进表里。有6项普通表格求助和4项外包委托。若合作机构确认可以用虚构人员验收，而且有现成购买决策人，优先顺序可以反转。许多需求用免费的公式就可解决。{D078 D079 D080 D203 D206 E043}
- **大陆对账**只把保留每个客户指定格式算核心。一个来自技术方转述。3项相关花费和2项预算或收费偏好均未明确对准这一动作。若只出汇总表或分享图片，直接用原系统的概率很高，须先做免费对照。{D216 D033 D140 D163 D021 D138 D165}

## 同样找最低价和最接近功能的替代

| 方向 | 有可能让买家立即退出的替代 | 修订理由 |
| --- | --- | --- |
| 供货调价复核 | Revise 免费每月5份供货文档和1,000行。821Lab 免费有条码匹配与预览。SkuAlign 月费 US$15，支持确认歧义与保存映射。CostRift 自称可以本地对比 {E146 E148 E147 E150} | 差异化10降到8，再到6。先计入200行免费目录，再计入更接近的商店原页。只保留人工解释冲突、无需安装与第二批交接。{E130 E089 E002} |
| 培训到期表修整 | Three60 免费无宏，最多20门课且可设周期。Simple Certificate Tracker 写有£4.99月费、导入和提醒。{E151 E152} | 差异化10降到9。通用规则不足以收费。剩下的是在买方现有版式中正确实现例外，并交付测试记录。 |
| 按客出对账表 | 一彩有月结，信管飞有打印模板，拆表服务另有¥200档。该挂牌页面标示近半年销量0。{E153 E155 E154} | 差异化10降到9。有按客户出表的相近卖方案例，只有特殊原版式和防串单要求值得再问。{E103} |

以上使用公开页面的描述，尚未装机、购买、接触用户或测试准确率。Revise 的不同语言和时间版本可能显示不同名称，同一应用只计一次。商店展示没有评论，不表示没有用户。对手可用的功能已足以否定“市场没有解决方案”。

## 先计时，再决定是否值得给出第20份报价

CHANNEL

前三项的最大障碍是**一次有效报价能分到几分钟**。假设只有门槛数量的买家全价付款且无未决。保留基准退款预留、工时估价和现金，未下调未成交时间。只改变全批获客分钟，交付和所有费用按基准。每份15分钟是备选压力值，并非经测得的均值。最右列只解获客与贡献门槛，仍需通过安全、时间和复用检查。

1. 有效 CAC 上限取实验上限与预期毛利减最低贡献的较小值。
2. 最大分钟＝（门槛买家数 × 有效 CAC 上限 − 整批获客现金）× 60 ÷ 每小时时薪。每份用时含找渠道、无效咨询和所有失败尝试。
3. 需要的净付人数＝向上取整〔（整批现金＋报价数 × 15 ÷ 60 × 时薪）÷ 有效 CAC 上限〕。金额以英镑计。可查[参数和结果](../validation/channel_limits.csv)与[全部成本](../strategy/business_model.md)。

**首轮可操作的止损。** 调价试验若每20家只有3家付款，£6获客现金和£20时薪下，全批最多207分钟才能满足净付 CAC ≤ £25。拿到10份报价若已经消耗约104分钟，按当前速度就会超过该线。先看是否已有更省时的获准渠道，或是否已有更多真实付款。没有就不追加付费引流。这里没有把10份小样本的转化当作未来事实。

**为什么仍先问调价。** 买家可在一批报价前后指出具体决定，服务可以拒绝写入和敏感输入。培训表贴近任务的案例更多，扣获客后余量更大，但培训责任和七日复用窗口更重。如果没有合适的调价入口，而能先得到培训机构主动同意的介绍，优先问培训表。若只能通过大陆高费率平台取得买家，就算去掉外包预算后大陆对账分数较高，也先核实际手续费。三者都不满足时保留资金。

[完整评分](rankings.md) · [实验边界](../validation/top_3_experiments.md) · [决策说明](../strategy/final_recommendation.md)
"""
body = body.replace(
    'FIT',
    table(
        ['方向', '组内', '含核心动作', '邻近', '反例', '核心中 T', '核心中 P 或 W', '含核心动作的原页'], stats
    ),
).replace(
    'CHANNEL',
    table(
        [
            '方向',
            '假设净付 / 报价',
            '净付 CAC 上限',
            '计划分钟 / 份',
            '全批最多分钟',
            '平均最多分钟 / 份',
            '每份15分钟时单客贡献',
            '此时至少净付',
        ],
        tab,
    ),
)
write(O / 'red_team.md', citation(body))
for g in focus:
    print(g, Counter(x['fit_code'] for x in rows if x['opportunity_id'] == g))
print(tab)
