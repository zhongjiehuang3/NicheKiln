from pathlib import Path

d = Path(__file__).resolve().parent


def edit(path, *pairs):
    p = d / path
    s = p.read_text()
    for old, new in pairs:
        if new in s and old not in s:
            continue
        assert old in s, (path, old)
        s = s.replace(old, new)
    p.write_text(s)


edit(
    'core.py',
    (
        'manual=json.loads',
        """att.update(indexed('xattest.jsonl'));loc.update(indexed('xlocator.jsonl'))
extra=load('extra.jsonl')
manual=json.loads""",
    ),
    ("for typ,rows in [('D',C),('E',E)]:", "for typ,rows in [('D',C),('E',E+extra)]:"),
    ("  sid=typ+str(i).zfill(3)", "  sid=typ+str(i+int(typ=='E' and i>len(E))).zfill(3)"),
    ('addwb()\ndef ref', 'addwb()\nsrcs.sort(key=lambda x:x["source_id"])\ndef ref'),
)
edit(
    'candidates.txt',
    ('23 19 15 8 9 4', '23 19 15 6 9 4'),
    ('22 18 14 10 9 3', '22 18 14 9 9 3'),
    ('20 17 13 10 9 3', '20 17 13 9 9 3'),
)
edit(
    'reasons.txt',
    (
        '免费核200行、异常清单和复用映射均有近似品。只剩代查跨码冲突及第二批交接，且人工竞争直接 {skua3.0 skua3.2 cv2.2 sku_f3.0 sku_dn.1}',
        '免费导入、条码匹配、保存映射都有现成供给，还能本地比较。只剩无需安装的人工例外判断与交接，且同类服务已报价 {run_s2.3 run_s2.0 run_s1.1 run_s2.4 run_s3.0 skua3.2 cv2.2 sku_dn.1}',
    ),
    (
        '模板能变色。切入点是把客户自定例外规则和边界测试装进原表 {bcerd.1 uscertz.3}',
        '免费表能自定20项课程周期，云端有£4.99月费。仅保留原版式、例外规则和交接测试的定制空间 {bcerd.1 uscertz.3 run_ce3.2 run_ce5.0}',
    ),
    (
        '免费产品已能开单，差距仅在保留旧格式、按客拆分与防串单检查 {zsale2.0 zsale2.4 zsale5.3}',
        '现有产品能开单、月结和下载模板。定制也有低价档，仅验证下游指定旧格式和防混单 {zsale2.0 zsale2.4 zsale5.3 run_cn4.0 run_z1.1 run_cn6.3}',
    ),
)
edit(
    'p_SKU.txt',
    (
        'Ablestar 与 Matrixify|',
        """Revise 与 821Lab|Revise 免费每月5份文档、1,000导入行，列出包装和编码换算，Starter US$9/月。821Lab 免费每月3次、每次100个货号，US$9.99/月档可到5,000个|二者均有供应文件复核。免费额度已能覆盖许多小样，不能仅凭文件行数收费。查看时均未显示评论 {run_s2.3 run_s1.1}
SkuAlign 与 CostSentry|前者 US$15/月，显示只读商品、确认歧义、保存映射，针对目标零售价。后者免费档监测1家供应商及1,000个货号，比较成本变化|目的和价格字段要分开。免费监测量不等于导入限额。没有评论能证明采用或准确率 {run_s2.0 run_s2.4}
CostRift|开发者称核心比较免账号、浏览器内处理新旧供货表|连本地处理都有相近招募。未测可用性，未见购买凭据 {run_s3.0}
Ablestar 与 Matrixify|""",
    ),
)
edit(
    'p_CERT.txt',
    (
        'Spreadsheetland|',
        """Three60 与 Simple Certificate Tracker|前者免费无宏，支持至多20课、周期自定。后者含 CSV 导入与提醒，免费至10人和50张证书，另列每月£4.99不限员工|每月£4.99持续一年约£59.88。若买家可以换表或用云服务，试价£119很难成立。未取得独立使用口碑 {run_ce3.2 run_ce5.0}
Spreadsheetland|""",
    ),
)
edit(
    'p_STORE.txt',
    (
        '对账定制服务|',
        """一彩与信管飞|一彩列出月底自动出单。信管飞帮助目录有对账打印模板和扩展查询。未确证当前售价|先排除原软件已有模板的情况。未核任意客户旧版式的逐项兼容 {run_cn4.0 run_z1.1}
通用表格定制|另一拆分与脚本服务展示¥200、¥800及¥2,000三档|其页面显示近半年销量0。不能把最低档套用到本项目，也不能用卖家数量替代需求 {run_cn6.3}
对账定制服务|""",
    ),
)
edit(
    'research.py',
    (
        '排除 en1.6 与 en1.3 的重复跨发、ng6.6 与 ng6.4 的问题转帖、镜像、重复页和没有用户场景的招揽。',
        '跨版同帖保留 D009（en1.3），剔除 en1.6。问题转帖保留 D027（ng6.4），剔除 ng6.6。另去除镜像、重复页和没有用户场景的招揽。',
    ),
    (
        " write(R/'methodology.md',s)",
        """ s=s.replace('321次关键词',str(len(queries))+'次关键词').replace('18次在该接口',str(sum(q['hits']==0 for q in queries))+'次在该接口').replace('370条页面记录',str(len(srcs)-1)+'条页面记录').replace('371条来源记录、366个不同链接',str(len(srcs))+'条来源记录、'+str(len({v['url'] for v in srcs}))+'个不同链接')
 write(R/'methodology.md',s)""",
    ),
)
edit(
    'score.py',
    ('从初评80降到78，已有免费近似品', '从初评80降到76，已有免费近似品'),
    ('调价复核降至71分，按客对账以72分排第一', '调价复核降至69分，按客对账以71分排第一'),
)
edit(
    'decision.py',
    (
        '免费近似品使差异化由10降到8，总分从80变78。移除委托预算后它为71，低于按客对账的72。78和76不足以区分确定的赢家',
        '首轮核到免费200行，差异化由10降到8。复查应用原页后发现免费档有每月1,000行、条码匹配，付费只读工具也能保存映射，差异化再降到6。总分80降至76。移除委托预算后为69，低于按客对账的71。{run_s2.3 run_s1.1 run_s2.0} 76和75不足以区分确定的赢家',
    ),
    (
        '选择只做试验，是因为当前有免费200行、免费核对和US$50至95人工竞品。',
        '只做试验的理由是免费方案已有每月1,000行的档位，US$50至95的人工竞品也已出现。{run_s2.3}',
    ),
    ('没有可观察的回收路径不做软件。', '没有可观察的回收路径不做软件。'),
)
edit(
    'experiments.py',
    (
        '已有免费200行和$9输出的同类路径，正适合作反证。',
        '已有免费每月1,000导入行、免账号本地对比和低价导出的替代。若机构接受安装，先看内置审核流程能否胜任。{run_s2.3 run_s2.0 run_s3.0} ',
    ),
    (
        '免费变色表和£24.99的专业表足以击败简单需求。',
        '免费表能设20门课的周期，另有£24.99的专业表和£4.99月费方案，足以击败简单需求。{run_ce3.2 run_ce5.0} ',
    ),
    ('展示免费开单与原生分享', '展示免费开单、月结和模板下载 {run_cn4.0 run_z1.1}'),
)
