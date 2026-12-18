# Draw original data visualization from the scenario ledger, no external images.
from core import *
from decimal import Decimal as D, ROUND_HALF_UP
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from pathlib import Path

sc = [x for x in getcsv(S / 'financial_scenarios.csv') if x['scenario'] == '基准'][:3]
limits = getcsv(V / 'channel_limits.csv')
assert [a['opportunity_id'] for a in sc] == [b['opportunity_id'] for b in limits]
data = [
    [
        D(a['first_order_contribution_gbp']),
        D(b['contribution_at_15min_per_quote_gbp']),
        D(a['first_order_if_hourly_30gbp']),
    ]
    for a, b in zip(sc, limits)
]
cjk = next(Path('/System/Library/AssetsV2/com_apple_MobileAsset_Font8').glob('*/AssetData/PingFang.ttc'))
u = 2
W = 1240
H = 662
pic = Image.new('RGB', (W * u, H * u), '#FFFFFF')
p = ImageDraw.Draw(pic)


@lru_cache(None)
def ft(sz, wt):
    return ImageFont.truetype(str(cjk), sz * u, index=3 + 4 * wt)


navy = '#142F4B'
muted = '#475E74'
grid = '#E1E8EE'
colors = ['#184B7F', '#A55B12', '#08776E']


def txt(x, y, s, sz=20, wt=0, cl=navy, anchor='lm'):
    p.text((x * u, y * u), s, font=ft(sz, wt), fill=cl, anchor=anchor)


def line(x1, y1, x2, y2, tone=grid, w=1):
    p.line(tuple(round(v * u) for v in (x1, y1, x2, y2)), fill=tone, width=round(w * u))


def rect(x, y, X, Y, col):
    p.rectangle(tuple(round(v * u) for v in (x, y, X, Y)), fill=col)


txt(32, 36, '一笔新客订单能留下多少？', 30, 2)
txt(
    32, 79, '每位新客的首单贡献，英镑。已扣获客、处理和答疑时间，未扣月固定支出、开发摊销或税。', 19, 0, muted
)
for x, label, cl in zip(
    (36, 345, 781), ('基准，每小时时薪 £20', '只改获客时间，每份报价 15 分钟', '只改时薪，每小时 £30'), colors
):
    rect(x, 113, x + 22, 131, cl)
    txt(x + 34, 121, label, 19, 1, cl)
zero = 481
scale = 14.35
for k in range(-10, 41, 10):
    x = zero + k * scale
    line(x, 182, x, 571, grid if k else '#758CA1', 1 if k else 1.6)
    txt(x, 166, str(k).replace('-', '−'), 16, 1 if k == 0 else 0, muted, 'mm')
for i, (row, fee, name) in enumerate(
    zip(data, ['每批 £59', '每份 £119', '每份 ¥399'], ['供货调价复核', '培训到期表修整', '按客出对账表'])
):
    y = 244 + 132 * i
    txt(32, y - 12, name, 21, 2)
    txt(33, y + 20, fee, 18, 0, muted)
    if i:
        line(32, y - 66, W - 30, y - 66)
    for j, v in enumerate(row):
        center = y + (j - 1) * 31
        x = zero + float(v) * scale
        rect(min(x, zero), center - 9, max(x, zero), center + 9, colors[j])
        num = ('−' if v < 0 else '') + format(abs(v).quantize(D('0.01'), rounding=ROUND_HALF_UP), '.2f')
        txt(x + (11 if v >= 0 else -11), center, num, 19, 2, colors[j], 'lm' if v >= 0 else 'rm')
line(32, 584, W - 32, 584)
txt(32, 610, '获客时间包含筛选和未成交沟通。三项基准分别为每份有效报价 9、14、8.25 分钟。', 17, 0, muted)
txt(32, 638, '数据取自本研究的 30 组财务情景和渠道成本表。数值均为假设，尚无真实订单。', 17, 0, muted)
folder = Q / 'assets'
folder.mkdir(exist_ok=True)
pic.save(folder / 'unit_contribution.png', optimize=True)
pic.resize((W, H), Image.Resampling.LANCZOS).save(w / 'figcheck.png')
