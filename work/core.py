from pathlib import Path
import csv, json, re, collections, math, statistics, datetime, hashlib, urllib.parse as up, io, textwrap
from collections import Counter, defaultdict

w = Path(__file__).resolve().parent
base = w.parent / 'outputs/ai-business-lab'
R = base / 'research'
O = base / 'opportunities'
S = base / 'strategy'
V = base / 'validation'
Q = base / 'reports'
date = '2026-12-12'


def lines(f):
    return [l.strip() for l in (w / f).read_text().splitlines() if l.strip() and not l.startswith('#')]


def load(f):
    return [json.loads(t) for t in lines(f)]


def indexed(f):
    return {x['key']: x for x in load(f)}


def write(f, body):
    f = Path(f)
    f.parent.mkdir(exist_ok=True, parents=True)
    f.write_text(body.strip() + '\n', encoding='utf-8')


def jsonwrite(f, data):
    write(f, json.dumps(data, ensure_ascii=False, indent=2))


def jsonl(f, data):
    write(f, '\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in data))


def putcsv(f, rows, fields=None):
    with open(f, 'w', encoding='utf-8-sig', newline='') as stream:
        c = csv.DictWriter(stream, fieldnames=fields or list(rows[0]), lineterminator='\n')
        c.writeheader()
        c.writerows(rows)


def getcsv(f):
    with open(f, encoding='utf-8-sig', newline='') as h:
        return list(csv.DictReader(h))


def safe(s):
    return str(s).replace('|', '&#124;').replace('\n', '<br>')


def table(labels, rows):
    def tl(r):
        return '| ' + ' | '.join(map(safe, r)) + ' |'

    return tl(labels) + '\n' + tl(['---'] * len(labels)) + '\n' + '\n'.join(tl(r) for r in rows)


def num(v):
    return f'{v:,.2f}'


def currency(v):
    return ('−' if v < 0 else '') + '£' + num(abs(v))


def cat(v):
    return '优先进入商业验证' if v >= 80 else '需要补充证据' if v >= 65 else '暂时淘汰'


def clip(s):
    s = s.replace('\u200e', '').replace('\xa0', ' ').replace('¦', '·').strip()
    if '· Issue #' in s:
        s = s.split('· Issue #')[0].strip()
    if len(s.split()) > 12:
        s = " ".join(s.split()[:12]) + '…'
    if len(s) > 94:
        s = s[:93].rstrip() + '…'
    return s


def public_url(s):
    if (
        any('/' + name + '?' in s for name in ('price-review-readonly', '821lab-price-updater'))
        and 'search_id=' not in s
    ):
        return s
    t = up.urlsplit(s)
    parts = [
        a
        for a in t.query.split('&')
        if a
        and a.split('=')[0]
        not in ('uid', 'n', 'wvideo', 'cID', 'reqp', 'search_id', 'trk', 'eco_supportSource')
        and not a.startswith(('surface_', 'utm_'))
    ]
    return up.urlunsplit((t.scheme, t.netloc, t.path, '&'.join(parts), t.fragment))


def platform(url):
    h = up.urlsplit(url).netloc
    for token, label in [
        ('reddit.com', 'Reddit'),
        ('apps.apple.com', 'Apple App Store'),
        ('v2ex.com', 'V2EX'),
        ('play.google.com', 'Google Play'),
        ('apps.shopify.com', 'Shopify App Store'),
        ('community.shopify.com', 'Shopify Community'),
        ('freelancer.', 'Freelancer'),
        ('zbj.com', '猪八戒'),
        ('news.ycombinator.com', 'Hacker News'),
        ('github.com', 'GitHub'),
        ('moneysavingexpert', 'MoneySavingExpert'),
        ('openrent.co', 'OpenRent'),
        ('learn.microsoft', 'Microsoft Learn'),
        ('capterra', 'Capterra'),
        ('talk.folksy', 'Folksy'),
        ('g2.com', 'G2'),
        ('community.toggl', 'Toggl Community'),
        ('smartsheet', 'Smartsheet'),
        ('quickfile.co', 'QuickFile'),
        ('community.adobe', 'Adobe Community'),
        ('lightroomqueen', 'Lightroom Queen'),
        ('discussions.apple', 'Apple Community'),
        ('forum.prusa', 'Prusa Forum'),
    ]:
        if token in h:
            return label
    return h.removeprefix('www.')


def unitkey(url):
    t = up.urlsplit(url)
    p = platform(url)
    for pat in (r'/t/[^/]+/(\d+)', r'/t/(\d+)', r'/comments/([^/]+)', r'/projects/[^/]+/([^/]+)'):
        m = re.search(pat, t.path)
        if m:
            return p + '-' + m[1]
    return url


def region(x):
    m = x['market']
    if m in ('EN', 'ZH'):
        return {'EN': '英语语境，地域未知', 'ZH': '中文语境，地域未知'}[m]
    if 'apps.apple.com' in x['url']:
        return '商店分区，非居住地'
    if 'apps.shopify.com' in x['url']:
        return '评论标注的店铺所在国'
    if m == 'UK':
        return '英国话题、交易流程或面向英国的社区'
    if m == 'CN':
        return '大陆平台、支付、票据或业务场景'
    return '正文或论坛语境，非身份核验'


cand = {}
for line in lines('candidates.txt'):
    g, n, j, t, r, ss, cf, lim, form = line.split('|')
    scores = list(map(int, ss.split()))
    cand[g] = dict(
        group=g,
        name=n,
        job=j,
        target=t,
        region=r,
        scores=scores,
        total=sum(scores),
        confidence=cf,
        limit=lim,
        form=form,
        status=cat(sum(scores)),
    )
order = sorted(cand, key=lambda k: (-cand[k]['total'], -cand[k]['scores'][1], -cand[k]['scores'][0], k))
for i, g in enumerate(order, 1):
    cand[g]['rank'] = i


def filename(g):
    return f"{cand[g]['rank']:02d}_{g}.md"


def label(g):
    return cand[g]['name']


C = load('cases.jsonl')
E = load('sources.jsonl')
att = indexed('attest.jsonl')
loc = indexed('checks/locators.jsonl')
att.update(indexed('xattest.jsonl'))
loc.update(indexed('xlocator.jsonl'))
extra = load('extra.jsonl')
manual = json.loads((w / 'checks/missingdates.json').read_text())
mix = defaultdict(list)
D = {}
srcs = []
by_id = {}
paidlabels = {
    '?': '未知',
    'I': '间接线索',
    'W': '明确愿付或预算',
    'P': '自述付过相关费用',
    'N': '拒付或价格阻力',
    'T': '公开采购预算或委托',
}
weak = {int(a.split(' ', 1)[0]): a.split(' ', 1)[1] for a in lines('weakness.txt')}
rawsig = []


def add(item, key):
    assert key not in D and item['source_id'] not in by_id
    D[key] = item
    by_id[item['source_id']] = item
    srcs.append(item)


for typ, rows in [('D', C), ('E', E + extra)]:
    for i, x in enumerate(rows, 1):
        k = x['key']
        g = x['group']
        p = platform(x['url'])
        a = att[k]
        u = public_url(x['url'])
        l = loc[k]
        assert a['url_ok'] and a['quote_ok'] and l['fragment']
        if k in ['gt3.5', 'gt3.7', 'cn1.0']:
            x['published'] = manual[k]['times'][0][:10]
            x['date_note'] = '原页首次公开时间戳，按UTC日'
        if k == 'route2.0':
            x['who'] = '自述在加拿大使用付费版的司机'
        if k == 'mer4.5':
            x['pay'] = 'I 明说很少为应用付费且认可此款，未明示扣款'
        if k == 'mer1.6':
            x['pay'] = 'I 自述选用且认可月费价值，未明示扣款'
        if k == 'mer4.0':
            x['pay'] = 'I 自述迁至标价$2的同类，未明示付款'
        if k == 'zhfree.3':
            x['pay'] = 'W 定制预算暂定500，币种未明、无成交凭证'
        if k == 'zbid1.0':
            x['gap'] = '页面近半年成交栏显示0，口径和统计时点未核，尤其不能把挂价当成交。'
        if k == 'jobu.0':
            x['summary'] += ' 同一报告表列10至49名雇员的私营企业225,215家，行业不限。'
        if k == 'paya2.1':
            x['summary'] += ' Pro 显示¥4,839 JPY/月，列有对账和差异识别。'
        if k == 'ukcertz.0':
            x['summary'] += ' Starter 上限25名活跃员工，包含导入和到期提醒。'
        if k == 'uscertz.3':
            x['who'] = 'Spreadsheetland · Staff Training Records & Matrix'
        if k == 'mtfree.0':
            x['summary'] += ' 简单税务情况可有受限免费产品。'
        if k == 'hp2.7':
            x['quote'] = l['fragment']
        if x['published']:
            datetime.date.fromisoformat(x['published'])
            assert x['published'] <= date
        sid = typ + str(i + int(typ == 'E' and i > len(E))).zfill(3)
        if typ == 'D':
            stage = 'T' if p == 'Freelancer' else x['pay'][0]
            reason = x['pay'][1:].strip() or '未披露是否接受收费'
            if p == 'Freelancer':
                reason += '。不代表实际结算'
            pay = paidlabels[stage]
            nature = (
                '采购委托公开说明'
                if p in ('Freelancer', '猪八戒')
                else '商店或软件评价自述'
                if p in ('G2', 'Capterra', 'Apple App Store', 'Google Play', 'Shopify App Store')
                else '公开问题记录'
                if p == 'GitHub'
                else '社区当事人或提问者陈述'
            )
            gap = (
                cand[g]['limit']
                + '。'
                + (
                    '仅见公开委托，未核预算执行及雇主地域。'
                    if p in ('Freelancer', '猪八戒')
                    else '身份、发生率、金额与当前版本均未独立复现。'
                )
            )
            if x['cred'] == 'C':
                gap += ' 利益关系、年代或任务贴合度限制，弱证据单列。'
            summary = x['scene'] + '。' + x['pain'].rstrip('。') + '。'
            source = p
            x.update(paycode=stage, paylabel=pay, payreason=reason)
        else:
            nature = '机构发布或产品原页' if x['cred'] == 'A' else '厂商、服务商或二手陈述'
            if k == 'cnp1.9':
                nature = '第三方转述统计'
            if k == 'zbid1.1':
                nature = '服务商案例自述'
            source = x['who']
            summary = x['summary']
            gap = x['gap']
        y = dict(
            source_id=sid,
            source_key=k,
            record_type='demand' if typ == 'D' else 'context',
            topics=g.split(),
            source_name=source,
            title=clip(x['title']),
            url=u,
            published=x['published'],
            date_note=x['date_note'],
            retrieved=x['access'],
            source_type=nature,
            reliability=x['cred'],
            evidence_summary=summary,
            excerpt=l['fragment'],
            locator=x['loc'],
            limitations=gap,
            query=x.get('query', '原链接核对'),
            verification="公开原页短摘比对通过，按空白、大小写及引号归一",
            reader_line=int(l['line']),
        )
        if (
            x['published']
            and not a['dd']
            and k
            not in [
                'gt3.5',
                'gt3.7',
                'cn1.0',
                'adeu.0',
                'zsale2.0',
                'auecom.0',
                'sku_f1.2',
                'zrule.0',
                'zrule2.0',
            ]
        ):
            print('check date', k)
        if typ == 'D':
            y.update(market=x['market'], payment_signal=stage, payment_note=reason)
            row = dict(
                demand_id=sid,
                cluster_id=g,
                user_group=x['who'],
                scenario=x['scene'],
                pain=x['pain'],
                frequency_context=x['freq'],
                workaround=x['solve'],
                limitation=weak[i],
                payment_code=stage,
                payment_signal=pay,
                payment_detail=reason,
                market=x['market'],
                market_basis=region(x),
                source_name=p,
                original_title=y['title'],
                source_url=u,
                published=y['published'],
                date_note=y['date_note'],
                retrieved=y['retrieved'],
                excerpt=y['excerpt'],
                locator=x['loc'],
                reliability=x['cred'],
                product_hypothesis=cand[g]['form'],
                unverified=gap,
                source_key=k,
            )
            rawsig.append(row)
            mix[g].append(y)
        add(y, k)


def addwb():
    wb = json.loads((w / 'checks/worldbank.json').read_text())
    api = 'https://api.worldbank.org/v2/country/CHN;GBR;USA;EUU;CAN;AUS;DEU;NLD;ITA;FRA;SGP/indicator/NY.GNP.PCAP.PP.CD?date=2023:2025&format=json&per_page=100'
    assert wb[0]['total'] == len(wb[1]) == 33
    v = [x for x in wb[1] if x['date'] == '2025']
    assert len(v) == 11 and all(t['value'] and t['indicator']['id'] == 'NY.GNP.PCAP.PP.CD' for t in v)
    key = 'wbapi.0'
    sid = f'E{len(E) + 1:03d}'
    add(
        dict(
            source_id=sid,
            source_key=key,
            record_type='context',
            topics=['REGION'],
            source_name='World Bank · WDI API',
            title='GNI per capita, PPP (current international $)',
            url=api,
            published=None,
            date_note='数据库更新 ' + wb[0]['lastupdated'] + '，非指标首次发布日期',
            retrieved=date,
            source_type='公开统计接口',
            reliability='A',
            evidence_summary='取2025年同一口径人均GNI购买力平价。英国64210，中国29160，美国89490，详见地区数据。',
            excerpt='NY.GNP.PCAP.PP.CD',
            locator='date=2025，value',
            limitations='国际元不用于结算或反推软件预算，数据会修订。',
            query='World Development Indicators，2023–2025年，11个经济体或地区',
            verification='HTTP 公开接口读取、33条记录校验及快照',
            reader_line=None,
        ),
        key,
    )
    write(R / 'wdi_response.json', (w / 'checks/worldbank.json').read_text())
    putcsv(
        R / 'regional_indicators.csv',
        [
            dict(
                iso3=x['countryiso3code'],
                economy=x['country']['value'],
                year=x['date'],
                gni_per_capita_ppp_current_international_dollars=x['value'],
                unit='current international dollars',
                series=x['indicator']['id'],
                database_updated=wb[0]['lastupdated'],
                source_id=sid,
            )
            for x in v
        ],
    )


addwb()
srcs.sort(key=lambda x: x["source_id"])


def ref(k):
    return D[k]['source_id']


def ids(keys):
    return ' '.join(ref(k) for k in keys.split())


def link(k, kind=0):
    x = D[k]
    nm = ref(k)
    if kind:
        nm += ' ' + (x['source_name'] if kind == 1 else x['title'])
    return (
        '['
        + nm.replace('[', '〔').replace(']', '〕')
        + ']('
        + x['url'].replace('(', '%28').replace(')', '%29')
        + ')'
    )


def links(st, kind=0):
    return '、'.join(link(j, kind) for j in st.split())


def cite(s):
    return re.sub(r'\{([a-z0-9A-Z_]+\.\d+(?: [a-z0-9A-Z_]+\.\d+)*)\}', lambda m: links(m[1]), s)


def evidence(keys):
    r = []
    for k in dict.fromkeys(keys.split()):
        x = D[k]
        dt = x['published'] or x['date_note']
        if x['published'] and x['date_note'] != '原页':
            dt += '（' + x['date_note'] + '）'
        r.append((link(k, 1), x['reliability'] + ' · ' + dt, x['evidence_summary'], x['limitations']))
    return table(['原始链接', '级别与日期', '可支持的判断', '边界'], r)


def fc(g):
    m = mix[g]
    return Counter(x['payment_signal'] for x in m)


def ns(g):
    m = mix[g]
    return (
        len(m),
        sum(x['reliability'] == 'B' for x in m),
        sum(x['reliability'] == 'B' and (x['published'] or '') >= '2024-01-01' for x in m),
    )


def run():
    assert len({unitkey(x['source_url']) for x in rawsig}) == len(rawsig)
    assert len({t['excerpt'].casefold() for t in srcs if t['record_type'] == 'demand'}) == len(rawsig)
    assert len(mix) == len(order) == 24
    jsonl(R / 'sources.jsonl', srcs)
    putcsv(R / 'raw_demand_signals.csv', rawsig)
    print(
        'sources',
        len(srcs),
        'pages',
        len({x['url'] for x in srcs}),
        'demand',
        len(rawsig),
        'B',
        sum(x['reliability'] == 'B' for x in rawsig),
        'dated',
        sum(bool(x['published']) for x in rawsig),
    )
    print(Counter(x['payment_code'] for x in rawsig))
    for g in order:
        print(g, cand[g]['total'], ns(g), dict(fc(g)))


if __name__ == '__main__':
    run()
