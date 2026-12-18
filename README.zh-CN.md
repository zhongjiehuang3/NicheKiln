# NicheKiln

[English](README.md) · [简体中文](README.zh-CN.md)

[研究资料包](outputs/ai-business-lab/zh/README.md) · [决策简报](outputs/ai-business-lab/zh/reports/decision_brief.pdf) · [情景工作簿](outputs/ai-business-lab/zh/strategy/decision_model.xlsx) · [下载双语版](outputs/ai-business-lab.zip)

这套离线研究使用 226 条需求信号比较了 24 个商业方向。建议优先验证面向 Shopify 商户的 £59 人工供货调价复核。尚无方向达到开发门槛。资料包只记录假设和试验设计，未进行销售或对外联络。

默认资料包为英文，中文目录保留原报告、工具和图表。原文摘录、检索词和来源标识保持原样，方便核验。解压后请保留完整目录结构。

## 在本地核验和查询

在仓库根目录使用 Python 3.9 或更高版本。所有工具都使用标准库，无需启动服务器。以下命令依次检查双语资料包的完整性、查询符合条件的 `SKU` 记录、复算财务情景和机会评分，并查看试验状态。

```sh
cd outputs/ai-business-lab
python3 -B tools/validate.py --integrity
python3 -B zh/tools/validate.py --integrity
python3 -B zh/tools/lookup.py --topic SKU --fit K
python3 -B zh/tools/recalculate.py
python3 -B zh/tools/rescore.py
python3 -B zh/tools/pilot.py
```

## 目录与数据

- [英文资料包](outputs/ai-business-lab/README.md)和[中文资料包](outputs/ai-business-lab/zh/README.md)各自包含报告、证据、计算工具和试验记录。
- `work/` 存放历史编写素材和试验脚本。核验发布快照时，请使用资料包中的工具。
- 如需调整假设，请复制输入表并在副本中操作。修改原件会影响完整性校验。
