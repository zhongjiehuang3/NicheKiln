from core import *

dims = ['真实市场需求', '用户付费意愿', '获客与传播', '竞争差异化', '开发可行性', '运营维护']
ds = ['demand', 'willingness', 'acquisition', 'differentiation', 'feasibility', 'maintenance']
mx = [25, 25, 20, 15, 10, 5]
rmap = {v.split('|')[0]: v.split('|')[1:] for v in lines('reasons.txt')}


def related(t):
    return [key for block in re.findall(r'\{([^}]+)\}', t) for key in block.split()]


def plain(t):
    return re.sub(r'\{([^}]+)\}', lambda m: '〔' + ids(m[1]) + '〕', t)


strict = [
    r
    for r in rawsig
    if r['reliability'] == 'B'
    and r['published']
    and '索引' not in r['date_note']
    and r['source_name'] != 'Freelancer'
]


def narrow(g):
    return sum(x['cluster_id'] == g for x in strict)


def stress(g):
    c = cand[g]
    n, b, recent = ns(g)
    f = fc(g)
    s = c['total']
    wd = c['scores'][1]
    nobid = s - (
        max(0, wd - 12) if f['T'] and not (f['P'] + f['W']) else (min(3, max(0, wd - 12)) if f['T'] else 0)
    )
    old = s - (5 if recent < 3 else 3 if recent < 5 else 0)
    free = s - (3 if c['scores'][3] >= 9 else 1)
    return dict(no_tenders=nobid, recent_only_penalty=old, free_substitute_pressure=free)


def runscore():
    db = []
    clusters = []
    sn = []
    for g in order:
        c = cand[g]
        ss = c['scores']
        rr = rmap[g]
        f = fc(g)
        assert len(ss) == len(rr) == 6 and all(re.search(r'\{.+\}', v) for v in rr)
        keys = list(dict.fromkeys(related(' '.join(rr))))
        nt, nb, nr = ns(g)
        row = dict(
            rank=c['rank'],
            opportunity_id=g,
            name=c['name'],
            proposition=c['job'],
            target_segment=c['target'],
            market=c['region'],
            form=c['form'],
            signals=nt,
            core_signals=nb,
            strict_signals=narrow(g),
            recent_core=nr,
            self_reported_paid=f['P'],
            explicit_willingness=f['W'],
            tender_count=f['T'],
            total=c['total'],
            decision=c['status'],
            evidence_confidence=c['confidence'],
            evidence_gap=c['limit'],
        )
        for j, d in enumerate(ds):
            row[d + '_score'] = ss[j]
            row[d + '_reason'] = plain(rr[j])
        row.update(
            demand_ids=" ".join(t['source_id'] for t in mix[g]),
            key_sources=ids(' '.join(keys)),
            report='detailed_reports/' + filename(g) if c['rank'] <= 10 else '',
        )
        db.append(row)
        sn.append(
            dict(opportunity_id=g, base=c['total'], **stress(g), n_core=nb, n_strict=narrow(g), n_recent=nr)
        )
        clusters.append(
            dict(
                cluster_id=g,
                cluster_name=c['name'],
                shared_job=c['job'],
                user_segment=c['target'],
                partial_fit=c['limit'],
                total_signals=nt,
                core_signals=nb,
                strict_signals=narrow(g),
                primary_signal_ids=[x['source_id'] for x in mix[g]],
                secondary_sources=[
                    x['source_id'] for x in srcs if g in x['topics'] and x['record_type'] == 'context'
                ],
                payment_mix={z: f[z] for z in ['P', 'W', 'T', 'I', 'N', '?']},
                markets=dict(Counter(x['market'] for x in mix[g])),
                channels=dict(Counter(x['source_name'] for x in mix[g])),
            )
        )
    for k in ['base', 'no_tenders', 'recent_only_penalty', 'free_substitute_pressure']:
        so = sorted(
            sn,
            key=lambda r: (
                -r[k],
                -cand[r['opportunity_id']]['scores'][1],
                -cand[r['opportunity_id']]['scores'][0],
                r['opportunity_id'],
            ),
        )
        for i, x in enumerate(so, 1):
            x['rank_' + k] = i
    putcsv(O / 'opportunity_database.csv', db)
    putcsv(O / 'sensitivity.csv', sn)
    jsonwrite(R / 'demand_clusters.json', clusters)
    putcsv(R / 'strict_sample.csv', strict)
    write(
        O / 'scoring_model.md',
        """# 如何解读100分

以当前最小交付物为对象，对个人经营者的优先顺序作判断。加总六个整数。相同总分先看原始付费分、再看需求分，仍相同按代号字母排序。两项只差一两分时不宜据此下注。评分没有统计置信区间，也不是成交概率。未做用户访谈或收款，没有方向能称为已验证盈利。

| 维度 | 评分锚点与上限 |
| --- | --- |
| 需求 25 | 0–9 仅设想，10–14 少数具体例子，15–19 多件可重现的工作，20–23 多来源且能说出触发、损失或复发，24–25 需目标买家样本实际记录频率和损失。相邻任务不直接增加核心需求。 |
| 付费 25 | 0–5 无购买线索，6–9 只见选型、拒付或邻近付费，10–14 有询价、明确意向或相邻预算，15–19 有相关自付或多项带预算任务，且考虑时间、范围和低价反例。20–22 需非常接近的多笔可核成交，23–25 需要本项目无补贴付款和复购。 |
| 获客 20 | 0–7 没有低成本入口，8–11 只见社区或宽泛关键词，12–15 有明确任务词及可接近的许可渠道，16–18 需实测转化和成本，19–20 需可复制转介。版规、拥挤、获客工时均计入。 |
| 差异 15 | 0–5 免费方案基本覆盖，6–8 仅有细分便利，9–11 仍有具体交接、异常或部署约束可试，12–15 需实测胜过替代、专有渠道或较难模仿的优势。 |
| 开发 10 | 0–4 重集成或高风险，5–7 有格式、算法或设备长尾，8–9 受限文件或模板即可试，10 已有可靠的可验收实现。本轮不设10分。 |
| 运维 5 | 分越高负担越低。1 高责任或持续政策维护，2 设备、隐私或重售后，3 需定期复核和有限配置，4 可限定文件交付且无托管，5 有实测低支持记录。 |

每个区间内按证据与拟售范围的直接程度、发生频率与损失、反例和可操作性判断，不按帖子数线性加分。六维理由各有可回查出处，技术、成本、差异化和渠道可行性是分析判断。风险已体现在各项分数，不再机械二次扣分。

## 从分数到决定

- 80–100 优先进入商业验证。若综合可信度低于中上，先补证。任何分数都不触发开发、注册、投放或真实交易。
- 65–79 需要补充证据。可以设计低成本对照，先证明存在不能自行解决的重复任务，再考虑收费试验。
- 低于65 暂时淘汰。只有出现新预算、明确分发优势或实测差距才重开。
- 有隐私或资质阻碍、必须处理敏感原件、依赖违规获客、无法安全回滚或要求无限支持，即使分高也拒绝该单。免费工具能完成的案例直接退出。

## 证据另评

单条来源按可核对象划 A、B、C，定义见[研究说明](../research/methodology.md)。综合可信度看任务、时间、来源分散度与是否接近购买，不随总分自动升降。

- **高**要求目标人群、同种交付、不同买家的可核付款与再次使用，本轮均未达。
- **中上**有多个第一手工作流、近邻委托和公开替代，能定位要检验的特定环节。仍缺同范围的独立成交。
- **中**有多份具体陈述与商业参照，但付费对象、来源地区、时效或交付范围有明显错位。
- **中偏低**有可查工作流，独立预算或当前版本证据薄弱，或集中单一平台。
- **低**案例少、主要为相邻功能、单一社区或作者利益相关，不能支撑购买推断。

## 给排序施压

[敏感性结果](sensitivity.csv)采用三个独立的反事实试算，数值是人为压力幅度，未将抽样偏差量化为统计误差。并列保留基准付费分及需求分顺序。

1. 去除 Freelancer 预算价值。存在 T 且没有其他 P 或 W 时，付费分上限降到12。有 T 且仍有 P 或 W，付费分超过12的部分最多扣3。没有 T 保持不变。只改变付费维度，渠道价值仍保留。
2. 近期证据不足。B 级且日期可定在2024年1月1日以后（含当日）的记录少于3扣5，3至4条扣3，其余不动。相对时间不折算。此项对未显示日期的平台较苛刻。
3. 加重免费替代。原差异化9分以上（含9）扣3，其余扣1，用于检验对人工定制优势过于乐观的情况。

另提供不依赖相对时间、索引日期、Freelancer 或 C 级线索的[严格子样本](../research/strict_sample.csv)，可用来单独访谈抽样。它仍是便利样本，不能计算付费率。""",
    )
    rank = [
        '# 24个方向的取舍',
        '共226条需求记录。每条只分配至一个主任务。点击产品名进入独立报告。点击 D 或 E 编号打开原始网页。完整日期、证据和局限见[来源索引](../research/evidence_index.md)。',
        '**没有方向达到80分。** 供货调价复核从初评80降到76，已有免费近似品，且预算多买全套执行。第一步仅测试人工解决未匹配项能否换来付款。培训表和按客对账排队补证，不并行投入。',
    ]
    rank.append(
        table(
            [
                '序',
                '机会',
                '需求 / 25',
                '付费 / 25',
                '获客 / 20',
                '差异 / 15',
                '开发 / 10',
                '运维 / 5',
                '总分',
                '可信度',
                'B级 / 全部',
                '动作',
            ],
            [
                (
                    c['rank'],
                    (
                        '[' + label(g) + '](detailed_reports/' + filename(g) + ')'
                        if c['rank'] <= 10
                        else label(g)
                    )
                    + ' · '
                    + g,
                    *c['scores'],
                    c['total'],
                    c['confidence'],
                    f'{ns(g)[1]}/{ns(g)[0]}',
                    c['status'],
                )
                for g in order
                for c in [cand[g]]
            ],
        )
    )
    rank += [
        '## 排名是否稳健',
        '撤掉委托预算的证明力，调价复核降至69分，按客对账以71分排第一。只加强免费替代压力，前两名仍然接近。三种试算均无人过80分。具体扣分口径见[评分模型](scoring_model.md)。',
        table(
            ['方向', '原分', '不看委托', '近期不足降权', '加强免费反例', '严格样本', '近期 B'],
            [
                (
                    r['opportunity_id'],
                    r['base'],
                    r['no_tenders'],
                    r['recent_only_penalty'],
                    r['free_substitute_pressure'],
                    r['n_strict'],
                    r['n_recent'],
                )
                for r in sn[:10]
            ],
        ),
    ]
    rank += [
        '## 分项理由与原始出处',
        '以下用户陈述与报价仅支持现象存在。产品边界和评分是研究判断，未获客户验证。',
    ]
    for g in order:
        c = cand[g]
        rank += [
            '### ' + str(c['rank']) + ' · ' + label(g) + '　' + str(c['total']) + '分',
            c['job'] + '。面向' + c['target'] + '。' + c['limit'] + '。',
            table(
                ['判断', '得分', '依据'],
                [(d, f'{v}/{m}', cite(r)) for d, v, m, r in zip(dims, c['scores'], mx, rmap[g])],
            ),
        ]
    write(O / 'rankings.md', '\n\n'.join(rank))
    print(
        'withdrawn',
        [(r['opportunity_id'], r['no_tenders']) for r in sorted(sn, key=lambda t: t['rank_no_tenders'])[:6]],
        'strict',
        len(strict),
    )


if __name__ == '__main__':
    runscore()
