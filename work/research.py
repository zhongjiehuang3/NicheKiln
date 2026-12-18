from score import *


def methodology():
    queries = load('queries/search.jsonl')
    putcsv(
        R / 'search_log.csv',
        [
            dict(
                query_id=x['key'],
                query=x['q'],
                returned_items=x['hits'],
                retrieved=date,
                scope='工具返回条数，可能含重复、目录和推广',
            )
            for x in queries
        ],
    )
    notes = []
    for t in lines('queries/fails.txt'):
        k, u, *_ = t.split()
        d = up.urlsplit(u).netloc
        notes.append(
            dict(
                attempt=len(notes) + 1,
                result_key=k,
                domain=d,
                outcome='阅读工具报错或无法打开'
                if 'error' in t.lower()
                else '本次未获得可匹配原文的返回，原因未定',
                treatment='短链接不可读，已用无个人标识的公开分类原页重新核对'
                if k.startswith('revisit.')
                else '本次结果不单独作证',
                date=date,
            )
        )
    putcsv(R / 'open_failures.csv', notes)
    s = """# 研究口径、去重和可复核性

资料截至2026年12月12日。研究问题是哪些重复工作能让一位经营者先用有边界的人工服务换取第一笔外部付款。样本来自公开页，未注册、未联系当事人、未下载客户资料、未绕过登录或限制、未投放。可验证的对象以页面明确显示的事实为限。没有本项目的实际订单。

## 数据从哪里来

1. 先找动作和出错点。用中英文组合“求推荐、怎么批量、重新导入、每月、价格、工作簿”等词，与场景词组合。有产品营销意图的帖子不作强需求。后来按具体工作流补找带预算的任务、替代工具、当前平台说明和反例。
2. 用公开检索找原页，再打开正文。可定位到主帖、评论、问题记录或委托内容的才入需求表。平台自动摘要、搜索片段、销售页、新闻转载和推广目录不能单独支撑需求。供方定价只在背景表。V2EX、GitHub 和论坛记录可能只是当时版本的求助。
3. [检索日志](search_log.csv)保存321次关键词检索记录，18次在该接口没有返回条目。返回条目数是工具单次返回量，和搜索量、趋势、需求量无关。直接打开、页内查找和机构数据接口不计入关键词次数。没有付费关键词工具或可复核的 Google Trends 对比序列。
4. 原始材料按每页一小段可搜索短摘、原始题名或截短题名、公开链接、场景定位保存。标题过长用省略号。只保留复核所需信息，不归档整页、评论用户名、邮件或联系人。链接可能包含公开仓库路径、帖子和商品标识。移除跟踪参数，分页、区域和筛选参数能影响正文的予以保留。动态列表位置会移动。
5. 阅读副本中370条页面记录均逐项做了短摘和来源匹配。读取行号只是当次文本转换的辅助定位，回查请用片段和日期。Shopify 帖跳过页首自动摘要再核正文。E145 是另一次世界银行公开接口读取并留存[响应](wdi_response.json)，不走网页短摘流程。合计371条来源记录、366个不同链接。五条背景记录与需求共用应用页，功能和价格不重复计作用户需求。

## 独立性与统计单位

- [226条需求](raw_demand_signals.csv)的统计单位是一个不同公开页面上的一项可定位陈述。每个主题帖最多一条，有的以回复为主，定位栏明确指出。评价列表上每个使用的页面只取一则，并按商店区、日期和短摘区分。多项评价可能属于同一个应用。不能保证跨站账号一定是不同自然人或独立公司。
- 先按链接、V2EX 主题号、Shopify 主题号、Reddit 帖号、委托路径及原文片段去重，另看正文、同一搬运和任务背景。跨版同帖保留 D009（en1.3），剔除 en1.6。问题转帖保留 D027（ng6.4），剔除 ng6.6。另去除镜像、重复页和没有用户场景的招揽。疑似同一厂商的多份报道不增加独立需求。两名不同经营者表达同类问题可各留一条，聚成一个方向。
- 每条只有一个主任务，避免跨簇加总。例如“第二家店开业后 CSV 缺数量导致不能打签”归到货配签，不再计作调价。分簇依据是要交付的结果、使用时点和买方，而非同一软件名。相邻场景用于理解边界，不默认每条都需要整套提案。
- 完整样本有205条B和21条C。按日可定150条，其中13条日期来自与同一首帖短摘对齐的公开索引，未校时区。其余76条只保留可见相对时间、日期片段或空值。三条补自同一公开页的时间戳。最早到2013年，旧资料只说明历史出现。B级中83条可定在2024年1月1日或以后，不把“几个月前”倒算成年月日。
- [127条严格样本](strict_sample.csv)只取B级、有具体原页日期或同页时间戳、排除索引日期及 Freelancer 的记录。里面7条 P、4条 W、23条 I、7条 N 和86条未知。它是完整样本的子集，不另加。多数原页有自我选择偏差，不可把任一比例当总体需求或购买率。
- 同一个人可能既抱怨价格又自述付款。优先保留已付陈述，其次明确意向，外包任务单独归类，再按语意区分价格阻力、间接线索和未知。评论中的“值这个价”没有实际付款动作时归间接。币种未写的不补写。中选、托管和到账是三个状态。

## 来源和结论的不同层次

| 层次 | 如何读 | 不支持什么 |
| --- | --- | --- |
| A 原始机构或供应方原页 | 规则、规格、统计口径、页面标价、报表数字可直接核对 | 产品效果、持续可用、实际成交、适用于某一具体经营者 |
| B 具体陈述 | 当事人公开叙述、雇主要求、厂商宣称或二手报道，类型另列 | 用户损失真值、当地普遍性、身份和净收入 |
| C 谨慎使用 | 激励评价、自建推广、年代太久、转述、任务相邻或动机不清 | 不能单独支撑开发或价格决定 |
| 第三方估算 | 例如机构抽样推算、二手市场报告。保留原口径和期间 | 不能把覆盖人群当付费市场，不能套任意渗透率 |
| 合理推断 | 多个工作流共同指向一个可试交付，评分和取舍由研究者给出 | 不能说用户已要求全部功能或同意报价 |
| 商业假设 | 试价、CAC、复购、工时、AI 比例、目标样本、渠道配额与停止线 | 不是实际收入或概率。均在真实试验后替换 |

## 文件字段

- [来源台账](sources.jsonl)一行一条，D 对应需求，E 对应价格、政策、统计或渠道。source_id 为稳定外键，source_key 用于回到采集批次，topics 为相关任务或地区。published 允许 null，date_note 必须一起读，retrieved 是检索日。source_type 与 reliability 分别标示对象和强度。excerpt 是原文短摘，经过空白和引号归一。locator 为页内线索，limitations 为不能据此断定的事项。
- [需求表](raw_demand_signals.csv)含群体、场景、痛点、使用时点或披露频率、当前办法和剩余局限。frequency_context 中“每单”“按月”等是工作触发条件，非已测平均次数；未披露时不补数。limitation 是根据陈述提炼的局限或反证，product_hypothesis 是研究者的设想。market 和 market_basis 是业务语境或商店分区，无地理依据的 EN 和 ZH 分开。不要把使用中文自动归入大陆。
- [主任务分组](demand_clusters.json)列出全部主需求和直接相关辅助资料。secondary_sources 另有共用的地域和费用资料可从来源台账补查。每个产品的完整六维依据见[机会表](../opportunities/opportunity_database.csv)。CSV 为带 BOM 的 UTF-8，JSON、JSONL 和 Markdown 为 UTF-8，空单元格为未知。按文本读入 ID 和代码，金额小数点为英文句点。

### 付费信号分布

PAYTABLE

### 需求原页平台构成

PLATTABLE

## 偏差与纠偏

主动检索“困难、替代、贵”会过度采到负面体验。公开英语论坛与可检索的美国软件商店比大陆封闭社群更易访问，后段有意加深了前三项，不宜按样本多少比较中英市场。英语用户没有证据时不划给美国。监管与支付来源按国家分开。平台使用者、采购批准人、应用买单者可能不是同一人。

需警惕同业营销伪装成使用咨询、挂价未成交、已修复的旧产品问题、任务范围混杂和动态价格。减轻办法是保留已解决案例、另查免费工具和原生功能，比较去除委托和弱时效的排序。只有有预算职责的陌生人独立使用、按明确范围付费并在第二个有效工作日或批次复用，才升级证据。"""
    counts = Counter(r['payment_code'] for r in rawsig)
    dmap = {
        'P': '可能买的是相关系统或上门服务，未见本项目收据',
        'W': '愿付或小额预算，尚无成交',
        'T': 'Freelancer 面向外包任务，含中选和关闭状态',
        'I': '询价、试用、认可价格或实际采取找替代的动作',
        'N': '不接受现价、偏好免费或自建，不等于终身不付',
        '?': '不推断为愿付，也不视作拒付',
    }
    s = (
        s.replace(
            'PAYTABLE',
            table(['代码', '含义', '条数', '边界'], [(k, paidlabels[k], counts[k], dmap[k]) for k in dmap]),
        )
        .replace(
            'PLATTABLE',
            table(
                ['公开平台', '记录数', '其中B级'],
                [
                    (p, n, sum(x['source_name'] == p and x['reliability'] == 'B' for x in rawsig))
                    for p, n in Counter(r['source_name'] for r in rawsig).most_common()
                ],
            ),
        )
        .replace('；未', '。未')
    )
    s = (
        s.replace('321次关键词', str(len(queries)) + '次关键词')
        .replace('18次在该接口', str(sum(q['hits'] == 0 for q in queries)) + '次在该接口')
        .replace('370条页面记录', str(len(srcs) - 1) + '条页面记录')
        .replace(
            '371条来源记录、366个不同链接',
            str(len(srcs)) + '条来源记录、' + str(len({v['url'] for v in srcs})) + '个不同链接',
        )
    )
    write(R / 'methodology.md', s)


def sourceindex():
    buf = [
        '# 原始证据索引',
        f'检索日期统一为 {date}。D 为需求，E 为价格、规则、宏观数字等资料。级别仅针对所述事实。题名过长已缩写。精确日期旁若有更新、签署或索引说明，以说明为准。点击编号打开原文，页面改变时用短摘查找。完整限制见[台账](sources.jsonl)和[研究口径](methodology.md)。',
    ]

    def day(x):
        return (
            x['date_note']
            if not x['published']
            else x['published'] + ('' if x['date_note'] == '原页' else ' · ' + x['date_note'])
        )

    def primary(x):
        return (
            link(x['source_key'], 1),
            x['reliability'] + ' · ' + day(x),
            x['evidence_summary'],
            x['excerpt'] + ' · ' + x['locator'],
            x['payment_signal'] + ' ' + x['payment_note'],
        )

    for g in order:
        buf += [
            '## ' + g + '　' + label(g),
            table(['链接', '级别与日期', '陈述摘要', '原文定位', '付费'], [primary(x) for x in mix[g]]),
        ]
    z = srcs[len(rawsig) :]
    for start in range(0, len(z), 25):
        chunk = z[start : start + 25]
        buf += [
            '## ' + chunk[0]['source_id'] + ' 至 ' + chunk[-1]['source_id'],
            evidence(' '.join(x['source_key'] for x in chunk)),
        ]
    write(R / 'evidence_index.md', '\n\n'.join(buf))


if __name__ == '__main__':
    methodology()
    sourceindex()
