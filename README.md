# NicheKiln

[English](README.md) · [简体中文](README.zh-CN.md)

[Research package](outputs/ai-business-lab/README.md) · [Decision brief](outputs/ai-business-lab/reports/decision_brief.pdf) · [Scenario workbook](outputs/ai-business-lab/strategy/decision_model.xlsx) · [Download both languages](outputs/ai-business-lab.zip)

This offline research package compares 24 business opportunities against 226 demand signals. The first proposed experiment is a £59 manual supplier price review for Shopify merchants. No candidate reached the development threshold. The package records assumptions and test designs. No sales or outreach took place.

The default package is in English. Its [Chinese edition](outputs/ai-business-lab/zh/README.md) preserves the original reports, tools and figures. Quotations, queries and source identifiers remain in their original language for verification. Keep the extracted folder together for relative links.

```sh
cd outputs/ai-business-lab
python3 -B tools/validate.py --integrity
python3 -B tools/lookup.py --topic SKU --fit K
python3 -B tools/recalculate.py
```

The `work/` directory contains historical authoring inputs and experiments. Use the published tools above to inspect the snapshot. The package runs locally without a server.
