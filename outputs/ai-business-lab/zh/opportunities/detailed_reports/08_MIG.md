# 08　相册迁移验收（暂名）

研究日 2026-12-12 · MIG · 英语和中文技术社区 · [总排名](../rankings.md) · [台账](../../research/evidence_index.md)

## 执行摘要

**67/100，需要补充证据。综合证据中。** 有相邻付费自述，但回避修改原件会缩小价值，跨平台支持很重。只保留私密的迁移验收假设，不接代修图库。

情景试价 **£19**，基准首单扣除获客后贡献 **−£4.07**。这是假设测算，尚无本项目付款。有历史工具自付，但验证清单与完整修复价值不同。

## A　谁在何时需要它

面向Google Photos 迁出后有两套副本的家庭档案用户。在本机只读列出疑似缺失、日期冲突和无法配对的项目。

用户把 Google Photos 迁到本地或另一相册，文件排序变了，担心照片和视频没有正确携带时间。只读列出能确认的对应、无法判断的项目和需要人工抽查的类别。用户在本机复核，两份原件都不改。

## B　需求、频次与买家证据

本组有 15 个不同需求原页，15条B级，0条C级。6条B级有2024年起的明确日期，7条进入严格子样本，两者有重叠。相关自述付过费3条、明确愿付或预算0条、公开外包任务0条。不同交付范围不能合并算转化。

有用户为成千上万文件逐项复原发愁，有人报告时区偏移、动态照片配对困难和大型目录处理中断。另有人发现更换工具即解决。[D180](https://v2ex.com/t/1247253)、[D173](https://www.reddit.com/r/googlephotos/comments/1r2nnos/is_it_actually_possible_to_leave_google_photos/)、[D174](https://www.reddit.com/r/googlephotos/comments/10blavi/google_takeout_for_photos_metadata_json_hell/)、[D181](https://v2ex.com/t/1084994)

必须区分文件系统时间和嵌入元数据。Google 说明文件自身时间可改变，原时间仍可能留在文件内，附加信息可能另存 JSON。开源维护者也记录没有副文件和文件名截断的情形。缺 JSON 不能直接标为损坏。[E138](https://support.google.com/photos/answer/3024190?hl=en)、[E118](https://github.com/simulot/immich-go/blob/main/docs/misc/google-takeout.md)

三处自述提到约$15、$24、$29，其中一笔金额本人也不确定。两处取自回复，年份未精确确认。另有拒付和担心安全的反例。一次性迁移频次远低于每月重复使用。[D184](https://www.reddit.com/r/googlephotos/comments/m6e0jl/metadata_fixer/)、[D182](https://www.reddit.com/r/googlephotos/comments/pp079n)、[D183](https://www.reddit.com/r/googlephotos/comments/1abkenn)、[D171](https://www.reddit.com/r/immich/comments/1rqdkev/fixing_google_takeout_metadata_via_json_has/)、[D172](https://www.reddit.com/r/googlephotos/comments/1kcdop4/is_metadata_fixer_worth_it/)

### 可核的市场边界

Google 2025年5月自报每月逾15亿人用相册。分母是使用相册的人，包含从不导出者。无法得到年度迁出、遇到例外且愿付费核验的交集。[E137](https://blog.google/products-and-platforms/products/photos/google-photos-10-years-tips-tricks/) 实验分母应为确有两套可读副本、愿在自己机器上跑只读核对的人。不能拿文件数量当独立用户。

## C　对手已经做到了什么

| 竞品或替代 | 功能与收费 | 评价、限制和切入口 |
| --- | --- | --- |
| 直接传输和手工查看 | 符合条件可把副本直传到 iCloud Photos，部分格式另有说明 | Apple 指出 Motion、Live Photos 与 Memories 等不转，普通迁移者可能无需买工具 [E045](https://support.apple.com/en-tj/120924) |
| Metadata Fixer | 最多100个文件试用，单台$39，全套$59 | 有付费满意，也有用户退出。完整修复比只列问题更有价值。历史评论不是现价 [E044](https://metadatafixer.com/pricing)、[D182](https://www.reddit.com/r/googlephotos/comments/pp079n)、[D171](https://www.reddit.com/r/immich/comments/1rqdkev/fixing_google_takeout_metadata_via_json_has/) |
| 开源脚本与 immich-go | 已有开源整理流程及格式说明，安装、读取与核验需自己承担 | 命令行和大库资源是实际门槛。没有证据证明有界面即可解决所有问题 [E046](https://github.com/TheLastGimbus/GooglePhotosTakeoutHelper)、[E118](https://github.com/simulot/immich-go/blob/main/docs/misc/google-takeout.md)、[D174](https://www.reddit.com/r/googlephotos/comments/10blavi/google_takeout_for_photos_metadata_json_hell/) |

只有上述明确引用的原帖属于用户评价。其余功能与价格取自标价页、服务陈述或报道，未购买、未实测。单独的美元符号沿用来源标注，不自动认定币种。区域价会变化。

## D　如何收费

£19 一次只读核对，处在部分历史自付表达附近，低于完整工具公开标价。若多数人只肯为写回和恢复付费，关闭这个方向。[E044](https://metadatafixer.com/pricing)、[D184](https://www.reddit.com/r/googlephotos/comments/m6e0jl/metadata_fixer/)、[D182](https://www.reddit.com/r/googlephotos/comments/pp079n)

| 方式 | 适用判断 |
| --- | --- |
| 一次性 | 单机买断比订阅自然。 |
| 月度订阅 | 低复用，不测月费。 |
| 年度订阅 | 不预售跨平台年维护。 |
| 免费增值 | 只读小样预检和限制说明永久免费。 |
| 按用量 | 可按一次报告收费，拒绝按照片数制造焦虑。 |
| 企业授权 | 数据迁移机构多设备版本需签署责任条款和测试，当前不接。 |

## E　单位经济与压力测试

**同一试价 £19，每笔以英镑计。以下全部是待测假设。** 以可获批的英国直收主体为假设，基准用英国标准卡费用。保守档5%为压力参数，不能当作公开费率。[E050](https://stripe.com/gb/pricing)直收假设平台抽成为0、运行时 API 为0。接单平台另算，不能据此承诺到账。

| 情景 | 付费 / 有效报价 | 获客总分钟＋现金 | 交付＋支持分钟/人 | 预留退款 | 支付率＋每笔固定 | 每单基础设施 | 年内额外订单/人 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 保守 | 1/40 | 240＋£12.00 | 12＋60 | 10% | 5%＋£0.20 | £0.60 | 0 |
| 基准 | 4/40 | 150＋£6.00 | 2＋20 | 5% | 1.5%＋£0.20 | £0.30 | 0 |
| 乐观 | 8/40 | 90＋£0.00 | 0＋5 | 2% | 1.5%＋£0.20 | £0.15 | 0.05 |

| 情景 | 每单支付费 | 客服人工 | 完整 CAC | 毛利 / 毛利率 | 12月毛利 LTV | 首单贡献 |
| --- | --- | --- | --- | --- | --- | --- |
| 保守 | £1.15 | £20.00 | £92.00 | −£8.65 / -50.6% | −£8.65 | −£100.65 |
| 基准 | £0.49 | £6.67 | £14.00 | £9.93 / 55.0% | £9.93 | −£4.07 |
| 乐观 | £0.49 | £1.67 | £3.75 | £16.32 / 87.6% | £17.13 | £12.57 |

每月服务器或文件托管预算 £10.00，固定维护 6 小时折 £120.00。开发按 84 小时及新增现金 £50.00 计，共 £1,730.00，按6个月回收。经营固定成本加开发分摊后每月 £418.33。

| 情景 | 现金 / 经营 / 含开发回收（月付费人数） | 月产能上限 | 全成本打平 | 多30分支持后首单 | CAC翻倍后首单 |
| --- | --- | --- | --- | --- | --- |
| 保守 | 3 / 无解 / 无解 | 18 | 不可达 | −£110.65 | −£192.65 |
| 基准 | 1 / 无解 / 无解 | 94 | 不可达 | −£14.07 | −£18.07 |
| 乐观 | 1 / 11 / 34 | 347 | 可达 | £2.57 | £8.82 |

以£20/小时计自身工时，首单贡献扣获客，毛利 LTV 不扣获客。无复购时 LTV 就是首单毛利。基准价格下调20%后首单 −£7.62，工时改按£30后为 −£13.99。产能是每月100小时下的理想上限。无解表示每增加一名新客也不能补固定费。详见[输入](../../strategy/scenario_inputs.csv)、[30个结果](../../strategy/financial_scenarios.csv)及[公式](../../strategy/business_model.md)。

## F　最小交付与技术可行性

本地目录按文件类型、时区是否明确、嵌入日期和副文件关系分类。只对唯一候选建立关系，抽样看时间是否一致。输出数量与问题类别，不嵌缩略图、姓名或路径。无删除、去重、移动、修复或云登录。

偏高。后续拟先做单一桌面系统，以本地文件选择器、成熟元数据读取库和 SQLite 分批读。隔离临时索引，压测断点续跑、同名、Unicode 和内存。不把照片、定位或文件名交给模型。若发行可执行应用，应另验签名、分发和操作系统权限成本，本估算未含正式商店发行。[E138](https://support.google.com/photos/answer/3024190?hl=en)、[E118](https://github.com/simulot/immich-go/blob/main/docs/misc/google-takeout.md)

若补证通过，首个可重复交付版本按 **84小时** 估，按每天6个有效小时向上取整约14个工作日。现金和时间见上表。只含受限版本和必要测试，不含资质审批、客户等待或商店发行。首笔人工试验不需要先投入这笔开发。

**AI 分工**　45–60% 的开发与文档工时可尝试交给 AI 起草，再由人复核。属于任务拆分假设，未测节省率，不从成本里扣除。可用于制造不含真人照片的目录和元数据测试、静态检查、文档草案。只使用虚构材料。

**人的职责**　在不同设备验证只读性、边界和误报，决定何时明确展示“无法判断”。

## G　从一位买家到一百位使用者

以下均为待授权的配额假设，未联系任何机构或用户。不把名录、粉丝和曝光计作客户。激活指不同目标业务或个人独立用一份有代表性的样本完成关键任务，另记付款。100人的配额为新的规模检验设计，不与前10人相加。

### 获得第一个付费客户

仅通过用户自愿参加的本地数字整理讲座，先演示合成目录中“改动时间新、拍摄时间旧”的区别。若真实迁移者愿为本机核对付费，用户自己执行，服务方只看去身份化汇总，绝不接收照片。

### 首批10个使用者

尝试两家愿意提供匿名课程的数码整理服务点各5人。参与者必须已经有两份完整备份。任何人需要上传私人目录、共享账户或远程接管都退出。此项不在本期执行。

### 100人的渠道试算

4个迁移故障说明各争取15位自愿完成者，4场获准本机整理课各10位。按成功检查一组目录去重。任何技术论坛只在允许自荐时介绍，开源项目问题区不是广告位。

### 搜索、短视频和分享

关键词 Google Takeout file date vs date taken、JSON sidecar missing。短片只演示生成的空文件和日期。分享不含路径的通用说明。自然转介绍可能低，持续广告很可能不可行。

## H　最有力的否决理由

- 原生直迁覆盖扩大、开源工具改善和一次性需求都削弱收入。[E045](https://support.apple.com/en-tj/120924)、[E046](https://github.com/TheLastGimbus/GooglePhotosTakeoutHelper)
- 误报缺失会引起恐慌，漏报可能促使人删除唯一副本。明确提示“未验证完整性，原件与备份均保留”。禁止把绿灯表示为可删源端。
- 大库与不同相册格式长尾几乎必然拉长排障，有远程查看原图诉求时结束。若发行签名或测试设备需要新增成本，要重新测算。

**继续或停止**　基准模型已亏。要重启，需先证明10名合格用户中至少3名只为核对愿付款、支持能降至5分钟级，且合成测试无错误“已匹配”。不得在未验证只读性前接触用户原件。

## 评分复核

| 维度 | 分数 | 判断及依据 |
| --- | --- | --- |
| 真实市场需求 | 21/25 | 中英文都出现时间戳错乱、文件配对和批量中断，常集中在一次迁出 [D180](https://v2ex.com/t/1247253)、[D173](https://www.reddit.com/r/googlephotos/comments/1r2nnos/is_it_actually_possible_to_leave_google_photos/)、[D174](https://www.reddit.com/r/googlephotos/comments/10blavi/google_takeout_for_photos_metadata_json_hell/) |
| 用户付费意愿 | 17/25 | 历史中有三处自述费用，也有明确不买和退出。完整修复高于只做检查的价值 [D182](https://www.reddit.com/r/googlephotos/comments/pp079n)、[D183](https://www.reddit.com/r/googlephotos/comments/1abkenn)、[D184](https://www.reddit.com/r/googlephotos/comments/m6e0jl/metadata_fixer/)、[D172](https://www.reddit.com/r/googlephotos/comments/1kcdop4/is_metadata_fixer_worth_it/) |
| 获客与传播 | 14/20 | 文件格式和问题措辞适合搜索，开源社区可提供复现实例，推广需遵守项目规则 [D175](https://github.com/TheLastGimbus/GooglePhotosTakeoutHelper/issues/396)、[E046](https://github.com/TheLastGimbus/GooglePhotosTakeoutHelper) |
| 竞争差异化 | 7/15 | 官方直迁和现有付费、开源工具覆盖较多，缺口只在两份副本的可解释验收 [E045](https://support.apple.com/en-tj/120924)、[E044](https://metadatafixer.com/pricing)、[E118](https://github.com/simulot/immich-go/blob/main/docs/misc/google-takeout.md) |
| 开发可行性 | 6/10 | 命名、时区和大文件夹有复杂边界，需大量跨平台测试 [E118](https://github.com/simulot/immich-go/blob/main/docs/misc/google-takeout.md)、[D174](https://www.reddit.com/r/googlephotos/comments/10blavi/google_takeout_for_photos_metadata_json_hell/) |
| 运营维护 | 2/5 | 私人图库和数据损失后果重，只读、无上传仍会有恢复预期 [D171](https://www.reddit.com/r/immich/comments/1rqdkev/fixing_google_takeout_metadata_via_json_has/)、[D170](https://www.reddit.com/r/googlephotos/comments/1lqx331/google_takeout_missing_metadata_for_80_of_my/) |

[统一口径与压力测试](../scoring_model.md) · [完整参数](../../strategy/scenario_inputs.csv)

## 证据附录

网页检索日均为 2026-12-12。D 为需求原页，E 为背景与约束。无日期页面保留缺口，未倒推发布日期。正文编号直链原页。表中日期可能是评论、更新、观察期或相对显示。原文短摘与定位见[完整台账](../../research/sources.jsonl)。

| 原始链接 | 级别与日期 | 可支持的判断 | 边界 |
| --- | --- | --- | --- |
| [D180 V2EX](https://v2ex.com/t/1247253) | B · 2026-10-09（原页首次公开时间戳，按UTC日） | 安卓转 iOS。近万文件顺序乱，逐个改太累。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D173 Reddit](https://www.reddit.com/r/googlephotos/comments/1r2nnos/is_it_actually_possible_to_leave_google_photos/) | B · 10 months ago | 迁往 iCloud。时区偏移、实况无法配对，反复尝试。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D174 Reddit](https://www.reddit.com/r/googlephotos/comments/10blavi/google_takeout_for_photos_metadata_json_hell/) | B · 3.9 years ago | 迁出超过1TB。自述命令行复杂、内存耗尽中断。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D181 V2EX](https://v2ex.com/t/1084994) | B · 2024-10-30 | 迁移约200GB实况。视频和照片分离；后记称换工具已解决。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [E138 Google Photos Help · Download your Google data](https://support.google.com/photos/answer/3024190?hl=en) | A · 未见明确发布日期 | 下载时系统可重置文件时间，原有嵌入时间可仍保留，额外资料如评论可在独立 JSON 中。 | 不能据此保证每个特定文件有完整字段。 |
| [E118 GitHub · immich-go Takeout notes](https://github.com/simulot/immich-go/blob/main/docs/misc/google-takeout.md) | B · 未见明确发布日期 | 项目文档记录部分文件没有 JSON、命名长度不一致以及多语言文件名等。 | 维护者观察，非平台长期格式保证。 |
| [D184 Reddit](https://www.reddit.com/r/googlephotos/comments/m6e0jl/metadata_fixer/) | B · 2021-03-16（同帖公开索引时间戳，未核对时区） | 离开云相册。前次整理费力，重做时认为付费工具值得。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D182 Reddit](https://www.reddit.com/r/googlephotos/comments/pp079n) | B · 回复页显示5y ago | 备份到本地磁盘。不愿手工合并逐张 JSON，付费后满意。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D183 Reddit](https://www.reddit.com/r/googlephotos/comments/1abkenn) | B · 回复页显示2y ago | 寻找云相册改过日期的原片。有照片缺失，回查与上传主体有关。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D171 Reddit](https://www.reddit.com/r/immich/comments/1rqdkev/fixing_google_takeout_metadata_via_json_has/) | B · 9 months ago | 补齐照片标签。有 JSON 但担心工具安全，发现限额后退出。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D172 Reddit](https://www.reddit.com/r/googlephotos/comments/1kcdop4/is_metadata_fixer_worth_it/) | B · 1.6 years ago | 搬迁数千文件。修复花费约一天。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [E137 Google · Google Photos 10th anniversary](https://blog.google/products-and-platforms/products/photos/google-photos-10-years-tips-tricks/) | B · 2025-05-28 | Google 当时称每月逾15亿人使用相册，已存逾9万亿张照片和视频。 | 厂商自报存量，不是迁出人数、买家数或留存数据。 |
| [E045 Apple Support · Transfer a copy to iCloud Photos](https://support.apple.com/en-tj/120924) | A · 2024-09-16 | 符合条件账户可直迁，说明指出 Motion/Live Photos、Memories 不转；某些 RAW 转至 iCloud Drive。 | 英语地区说明，不推定国区账户可用或每个文件都会失败 |
| [E044 Metadata Fixer · Pricing](https://metadatafixer.com/pricing) | A · 未见明确发布日期 | 最多100个文件试用，单机买断$39，全套$59，含额外损坏图修复、视频和去重插件。 | 美元符号照录，未核各国税后价和成功率 |
| [E046 GitHub · GooglePhotosTakeoutHelper](https://github.com/TheLastGimbus/GooglePhotosTakeoutHelper) | B · 未见明确发布日期 | 公开项目可整理导出档，说明多数照片本有 EXIF，也提到可配合 ExifTool。 | 无商业支持保证，不应默认所有日期都丢失 |
| [D175 GitHub](https://github.com/TheLastGimbus/GooglePhotosTakeoutHelper/issues/396) | B · 2025-04-02 | 识别导出目录日期。多个文件取不到日期，输出目录空。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [D170 Reddit](https://www.reddit.com/r/googlephotos/comments/1lqx331/google_takeout_missing_metadata_for_80_of_my/) | B · 1.4 years ago | 迁出约500GB。称仅约70GB顺利恢复，其余缺侧车数据。 | 有历史工具自付，但验证清单与完整修复价值不同。身份、发生率、金额与当前版本均未独立复现。 |
| [E050 Stripe UK · Pricing](https://stripe.com/gb/pricing) | A · 未见明确发布日期 | 英国标准卡1.5%加£0.20，欧盟卡2.5%加£0.20，英国高端卡另档。 | 地区、卡类型、结汇、退款、争议、税费及额外产品不同，开户资格未核 |

### 本簇全部需求原页

[D170](https://www.reddit.com/r/googlephotos/comments/1lqx331/google_takeout_missing_metadata_for_80_of_my/)、[D171](https://www.reddit.com/r/immich/comments/1rqdkev/fixing_google_takeout_metadata_via_json_has/)、[D172](https://www.reddit.com/r/googlephotos/comments/1kcdop4/is_metadata_fixer_worth_it/)、[D173](https://www.reddit.com/r/googlephotos/comments/1r2nnos/is_it_actually_possible_to_leave_google_photos/)、[D174](https://www.reddit.com/r/googlephotos/comments/10blavi/google_takeout_for_photos_metadata_json_hell/)、[D175](https://github.com/TheLastGimbus/GooglePhotosTakeoutHelper/issues/396)、[D176](https://v2ex.com/t/859583)、[D177](https://www.v2ex.com/t/1091654)、[D178](https://v2ex.com/t/1200140)、[D179](https://fast.v2ex.com/t/1169715)、[D180](https://v2ex.com/t/1247253)、[D181](https://v2ex.com/t/1084994)、[D182](https://www.reddit.com/r/googlephotos/comments/pp079n)、[D183](https://www.reddit.com/r/googlephotos/comments/1abkenn)、[D184](https://www.reddit.com/r/googlephotos/comments/m6e0jl/metadata_fixer/)
