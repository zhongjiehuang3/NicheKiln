from score import *
from financial import *

mods = ['一次性', '月度订阅', '年度订阅', '免费增值', '按用量', '企业授权']


def profile(g):
    body = (w / f'p_{g}.txt').read_text().replace('；', '。').strip()
    groups = re.split(r'(?m)^>([a-z]+)\s*\n', body)
    z = dict(zip(groups[1::2], (r.strip() for r in groups[2::2])))
    assert len(z) == 16, (g, len(z), list(z))
    for t in z.values():
        cite(t)
    return z


def build(g):
    p = profile(g)
    c = cand[g]
    f = fc(g)
    n, b, recent = ns(g)

    def sect(tag):
        return cite(p[tag]).replace('\n', '\n\n')

    m = p['mode'].split('|')
    assert len(m) == 6
    comps = [l.split('|') for l in p['competitors'].split('\n')]
    assert all(len(rr) == 3 for rr in comps)
    a, r = fm(g)[1]
    comp = table(['竞品或替代', '功能与收费', '评价、限制和切入口'], [[cite(t) for t in rr] for rr in comps])
    grades = table(
        ['维度', '分数', '判断及依据'],
        [(z, f'{v}/{m}', cite(n)) for z, v, m, n in zip(dims, c['scores'], mx, rmap[g])],
    )
    ai, tasks, humans = p['effort'].split('|')
    hours = int(a['build_hours'])
    ss = c['scores']
    ai = (
        ai + ' 的开发与文档工时可尝试交给 AI 起草，再由人复核。属于任务拆分假设，未测节省率，不从成本里扣除。'
    )
    s = [
        f"# {c['rank']:02d}　{c['name']}（暂名）",
        f"研究日 {date} · {g} · {c['region']} · [总排名](../rankings.md) · [台账](../../research/evidence_index.md)",
        '## 执行摘要',
        f"**{c['total']}/100，{c['status']}。综合证据{c['confidence']}。** " + sect('verdict'),
        f"情景试价 **{pr(g)}**，基准首单扣除获客后贡献 **{money(r['first_order_contribution_gbp'])}**。这是假设测算，尚无本项目付款。{c['limit']}。",
        '## A　谁在何时需要它',
        f"面向{c['target']}。{c['job']}。",
        sect('story'),
        '## B　需求、频次与买家证据',
        f"本组有 {n} 个不同需求原页，{b}条B级，{n - b}条C级。{recent}条B级有2024年起的明确日期，{narrow(g)}条进入严格子样本，两者有重叠。相关自述付过费{f['P']}条、明确愿付或预算{f['W']}条、公开外包任务{f['T']}条。不同交付范围不能合并算转化。",
        sect('proof'),
        '### 可核的市场边界',
        sect('size'),
        '## C　对手已经做到了什么',
        comp,
        '只有上述明确引用的原帖属于用户评价。其余功能与价格取自标价页、服务陈述或报道，未购买、未实测。单独的美元符号沿用来源标注，不自动认定币种。区域价会变化。',
        '## D　如何收费',
        sect('price'),
        table(['方式', '适用判断'], list(zip(mods, m))),
        '## E　单位经济与压力测试',
        reportfinance(g),
        '## F　最小交付与技术可行性',
        sect('mvp'),
        sect('tech'),
        f"若补证通过，首个可重复交付版本按 **{hours}小时** 估，按每天6个有效小时向上取整约{math.ceil(hours / 6)}个工作日。现金和时间见上表。只含受限版本和必要测试，不含资质审批、客户等待或商店发行。首笔人工试验不需要先投入这笔开发。",
        f"**AI 分工**　{ai}可用于{tasks}。只使用虚构材料。",
        f"**人的职责**　{humans}。",
        '## G　从一位买家到一百位使用者',
        '以下均为待授权的配额假设，未联系任何机构或用户。不把名录、粉丝和曝光计作客户。激活指不同目标业务或个人独立用一份有代表性的样本完成关键任务，另记付款。100人的配额为新的规模检验设计，不与前10人相加。',
        '### 获得第一个付费客户',
        sect('first'),
        '### 首批10个使用者',
        sect('ten'),
        '### 100人的渠道试算',
        sect('hundred'),
        '### 搜索、短视频和分享',
        sect('growth'),
        '## H　最有力的否决理由',
        '\n'.join('- ' + cite(t) for t in p['risks'].splitlines()),
        '**继续或停止**　' + sect('gate'),
        '## 评分复核',
        grades,
        '[统一口径与压力测试](../scoring_model.md) · [完整参数](../../strategy/scenario_inputs.csv)',
    ]
    if c['rank'] <= 3:
        s += ['[查看补证实验与达标门槛](../../validation/top_3_experiments.md)']
    keys = list(
        dict.fromkeys(
            related(' '.join(p.values()) + ' ' + ' '.join(rmap[g])) + ['ps3.1', 'fx1.2']
            if g == 'STORE'
            else related(' '.join(p.values()) + ' ' + ' '.join(rmap[g])) + ['ps1.0']
        )
    )
    s += [
        '## 证据附录',
        f'网页检索日均为 {date}。D 为需求原页，E 为背景与约束。无日期页面保留缺口，未倒推发布日期。正文编号直链原页。表中日期可能是评论、更新、观察期或相对显示。原文短摘与定位见[完整台账](../../research/sources.jsonl)。',
        evidence(' '.join(keys)),
        '### 本簇全部需求原页',
        links(' '.join(x['source_key'] for x in mix[g])),
    ]
    write(O / 'detailed_reports' / filename(g), '\n\n'.join(s))


if __name__ == '__main__':
    for g in order[:10]:
        build(g)
    print('生成', len(list((O / 'detailed_reports').glob('*.md'))), '份专题')
