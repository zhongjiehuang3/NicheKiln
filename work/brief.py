from core import *
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader

W, H = A4
F = '/System/Library/Fonts/'
for name, font, index in [
    ('body', 'STHeiti Light.ttc', 1),
    ('bold', 'STHeiti Medium.ttc', 1),
    ('serif', 'Supplemental/Songti.ttc', 0),
    ('nums', 'Supplemental/Arial Bold.ttf', 0),
    ('normal', 'Supplemental/Arial.ttf', 0),
]:
    pdfmetrics.registerFont(TTFont(name, F + font, subfontIndex=index))
target = Q / 'decision_brief.pdf'
c = Canvas(str(target), pagesize=A4, pageCompression=1, invariant=1)
c.setTitle('一人公司机会研究 | 先验证供货调价人工复核')
c.setAuthor('AI Business Lab')
c.setSubject('2026年12月12日｜首轮决策简报与14天试验条件')
navy = '#152F49'
slate = '#3E576C'
teal = '#00695E'
clay = '#9B4D1A'
linecol = '#D3DFE6'
tint = '#EEF5F5'
blue = '#185788'
white = '#FFFFFF'
L = 37
Z = W - L
span = Z - L
used = set()


def width(t, f='body', n=11):
    return pdfmetrics.stringWidth(t, f, n)


def tx(x, y, t, n=11, col=navy, f='body', align='l', maxw=None):
    z = width(t, f, n)
    if maxw is not None and z > maxw:
        print('OVERFLOW', round(z, 2), round(maxw, 2), t)
    if align == 'r':
        x -= z
    if align == 'm':
        x -= z / 2
    assert x >= 0 and x + z <= W, (x, z, t)
    missing = {s for s in t if ord(s) not in pdfmetrics.getFont(f).face.charWidths}
    if missing:
        print(f, missing)
    c.setFillColor(HexColor(col))
    c.setFont(f, n)
    c.drawString(x, H - y, t)
    return z


def rect(x, y, w, h, cx):
    c.setFillColor(HexColor(cx))
    c.rect(x, H - y - h, w, h, fill=1, stroke=0)


def bar(y, x=L, X=Z, tone=linecol, weight=0.65):
    c.setLineWidth(weight)
    c.setStrokeColor(HexColor(tone))
    c.line(x, H - y, X, H - y)


def paras(x, y, lines, size=11.1, lead=17.1, mx=span, co=navy, f='body'):
    for i, t in enumerate(lines):
        tx(x, y + i * lead, t, size, co, f, maxw=mx)


def linksline(y, pairs):
    x = L
    for key, txt in pairs:
        t = key + '  ' + txt
        size = 9.1
        ww = tx(x, y, t, size, blue, 'body')
        c.linkURL(by_id[key]['url'], (x, H - y - 2, x + ww, H - y + size + 2), relative=0, thickness=0)
        used.add(key)
        bar(y + 2, x, x + ww, '#7AAAC3', 0.5)
        x += ww + 16
    assert x - 16 <= Z, x


def head(i, name):
    rect(0, 0, W, 5.5, teal)
    tx(L, 34, '一人公司机会研究', 12, teal, 'bold')
    tx(L + 121, 34, name, 10.2, slate)
    tx(Z, 34, '2026.12.12', 10.3, slate, 'nums', 'r')
    bar(46, tone=navy, weight=1.05)
    bar(799)
    tx(L, 817, 'AI BUSINESS LAB', 8.8, teal, 'nums')
    tx(L + 102, 817, '资料截至 2026 年 12 月 12 日。蓝色下划线可打开公开原页。', 8.8, slate)
    tx(Z, 817, '%02d / 02' % i, 9.4, navy, 'nums', 'r')
    c.bookmarkPage('p' + str(i))
    c.addOutlineEntry(name, 'p' + str(i))


def label(y, t, sz=15):
    tx(L, y, t, sz, navy, 'bold', maxw=span)


head(1, '机会选择')
tx(L, 88, '商户愿为调价复核付 59 英镑吗？', 26.2, navy, 'serif', maxw=span)
paras(
    L,
    117,
    [
        '暂不开发完整产品。先看多规格 Shopify 店主在试过免费工具后，是否仍愿付钱，',
        '请人解释哪些供货成本变了、哪些条码不能安全匹配。交付复核表，商户自己改价。',
    ],
    11.7,
    18,
)
rect(L, 157, span, 24, navy)
for x, t in [(L + 9, '试验顺序'), (178, '评分'), (224, '试价'), (291, '任务贴合度与主要疑点')]:
    tx(x, 173.5, t, 10.2, white, 'bold')
for j, (nm, sc, pr, fit) in enumerate(
    [
        ('01   供货调价复核', '76', '£59', '5 / 22 条。买家可能只想请人代改后台。'),
        ('02   培训到期表修整', '75', '£119', '10 / 15 条。免费表已能设置 20 门课的周期。'),
        ('03   按客出对账表', '71', '¥399', '1 / 15 条。唯一直接案例来自技术方转述。'),
    ]
):
    y = 200 + j * 29
    if not j:
        rect(L, y - 19, span, 29, tint)
    tx(L + 9, y, nm, 10.6, navy, 'bold')
    tx(178, y, sc, 11.5, teal, 'nums')
    tx(224, y, pr, 10.8, navy, 'nums')
    tx(291, y, fit, 10.1, navy, 'body', maxw=Z - 295)
    bar(y + 10)
paras(
    L,
    285,
    ['分母为该组不同需求原页，分子为提及关键动作的记录。三组都没有按拟售范围和价格核实的成交。'],
    9.35,
    14,
    co=slate,
)
label(316, '为什么首选只领先一分')
paras(
    L,
    338,
    [
        '有商家描述发票涨价后先改表再改店，也有雇主要求按季更新。但 Revise 已列出每月免费处理',
        '1,000 个导入行，另有 US$15 月费的只读工具。余下的机会是无需安装的人工复核与例外交接。',
        '若忽略公开外包预算的付费线索，按客对账以 71 分领先，另外两项均为 69 分。',
    ],
    10.65,
    16.1,
)
linksline(
    390,
    [
        ('D226', '商户核价'),
        ('D196', '季度委托'),
        ('E146', 'Revise'),
        ('E147', 'SkuAlign'),
        ('E151', '免费培训表'),
        ('D216', '客户版式'),
    ],
)
bar(407)
cw = span + 10
ch = cw * 662 / 1240
c.drawImage(str(Q / 'assets/unit_contribution.png'), L - 5, H - 415 - ch, cw, ch, mask='auto')
bar(709)
paras(
    L,
    732,
    [
        '共核对 226 条需求原页与 155 条背景资料。严格子样本为 127 条。公开页面无法确定跨站买家身份。',
        '24 个方向均低于 80 分。14 个暂时淘汰，10 个需要补证。评分用于排序，不能换算成成交概率。',
    ],
    10.2,
    16.2,
    co=slate,
)
tx(L, 777, '如已有愿意转介的培训机构，且可用虚构员工行验收，可将培训表改为首试。', 10.7, teal, 'bold')
c.showPage()
head(2, '试验与止损')
tx(L, 88, '14 天只验证一项购买决定', 26, navy, 'serif', maxw=span)
paras(
    L,
    116,
    [
        '目标是获得第一笔已结算的陌生买家收入。现金上限 £60，个人总时间上限 12 小时。',
        '尚未联系、收费、注册或发布。取得相应授权、明确业务主体和收款条件后，才开始计日。',
    ],
    11.3,
    17.5,
)
bar(154)


def row(y, num, txts, col=navy):
    tx(L + 2, y, num, 11.3, col, 'bold', maxw=99)
    paras(L + 110, y, txts, 10.55, 15.7, span - 112)


row(
    177,
    '第 1 至 2 天',
    [
        '用虚构行演示前导零、重复、缺价和单位变化。每边最多 250 行，同一币种和',
        '价格口径，最多解释 15 组异常。一次修订，不进店铺，不取身份或付款资料。',
    ],
    teal,
)
row(
    222,
    '第 3 至 5 天',
    [
        '通过获准的合作转介或自愿报名，向 10 家近期要调价的合格商户报价。',
        '先给免费对照。若 8 家能自行解决且无人愿付，停止。',
    ],
    teal,
)
row(
    267,
    '第 6 至 9 天',
    [
        '合计 20 家独立买家，同价 £59。每条未成交线索都计时。站内项目只能站内',
        '沟通与结算。直接业务先确认税费、交付与退改条件，再按约收款和验收。',
    ],
    teal,
)
row(
    312,
    '第 10 至 14 天',
    [
        '让买家独立核第二份不同文件，分开记录新批次和历史回放。逐单复核收费、',
        '验收、支持耗时和退款。到期仍有争议就保持待定。',
    ],
    teal,
)
bar(345)
label(372, '继续做人工单的条件')
rect(L, 387, span, 71, tint)
paras(
    L + 11,
    406,
    [
        '至少 3 家付清、验收且无退款。2 家在不同批次复用，其中 1 家用新批次。2 家能指出决策。',
        '每单交付和支持中位数最多 45 分钟。净付获客成本不超过 £25，平均首单贡献至少 £10。',
        '必须同时满足。出现错误匹配、资料越界或超过预算，立即暂停。',
    ],
    10.45,
    18.7,
    span - 20,
    teal,
    'bold',
)
paras(
    L,
    479,
    [
        '报满 20 家后至多 1 家净付或平均贡献不为正，停止。2 家净付、缺样本或只有旧表回放，暂不开发。',
        '第 30 天若累计 6 家净付、两个渠道有实收、3 家新批次复用且 1 家再次实付，才讨论内部工具。',
    ],
    10.35,
    16.4,
)
label(529, '获客时间是最先要记的成本')
paras(
    L,
    551,
    [
        '按每小时 £20、整批获客现金 £6 及 3 家净付，获客总时长最多 207 分钟，平均每份有效报价',
        '10.35 分钟。基准 180 分钟时首单贡献 £17.67。若共需 360 分钟，贡献变成负 £2.34。',
    ],
    10.65,
    16.4,
)
rect(L, 588, span, 23, navy)
for x, t in [(L + 9, '每月目标'), (189, '票面所需新客'), (318, '扣预计退款后'), (437, '扣全部成本后')]:
    tx(x, 603.5, t, 10, white, 'bold')
for j, (targetval, first, recv, net) in enumerate(
    [('£100', '2', '2', '12'), ('£1,000', '17', '18', '63'), ('£10,000', '170', '179', '572')]
):
    y = 628 + j * 24
    tx(L + 9, y, targetval, 10.5, navy, 'nums')
    for q, txt in [(222, first), (350, recv), (470, net)]:
        tx(q, y, txt, 10.5, clay if int(txt) > 56 else navy, 'nums', 'm')
    bar(y + 7)
paras(
    L,
    701,
    [
        '假设每月可用 100 小时，每位新客共用 1.75 小时，另留 2 小时维护，最多服务 56 家。',
        '按 £59 试价，满负荷的月票面为 £3,304，计入时间与开发摊销后约剩 £889.91。尚未计税。',
    ],
    10.1,
    15.7,
    co=slate,
)
linksline(
    744,
    [
        ('E050', '英国卡费率'),
        ('E074', '社区规则'),
        ('E091', '站内交易'),
        ('D225', '条码配对'),
        ('D197', '人工改价委托'),
    ],
)
tx(L, 776, '全部金额为研究假设或公开标价。本项目实际销售收入和试验支出均为零。', 10.4, teal, 'bold')
c.showPage()
c.save()
reader = PdfReader(str(target))
assert len(reader.pages) == 2
annotations = [a.get_object()['/A']['/URI'] for page in reader.pages for a in page['/Annots']]
assert len(annotations) == len(used) == 11 and {by_id[t]['url'] for t in used} == set(annotations)
st = '\n'.join(p.extract_text() for p in reader.pages)
(w / 'pdf-extraction.txt').write_text(st)
assert all(v in st for v in ['供货调价复核', '£59', '207', '£889.91', '56 家', '¥399', '原页'])
print('pdf verification', len(annotations), 'linked sources', len(st), 'extracted characters')
