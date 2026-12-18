# NicheKiln

[English](README.md) · [简体中文](README.zh-CN.md)

[Research package](outputs/ai-business-lab/README.md) · [Decision brief](outputs/ai-business-lab/reports/decision_brief.pdf) · [Scenario workbook](outputs/ai-business-lab/strategy/decision_model.xlsx) · [Download both languages](outputs/ai-business-lab.zip)

This offline research package compares 24 business opportunities against 226 demand signals. The first proposed experiment is a £59 manual supplier price review for Shopify merchants. No candidate reached the development threshold. The package records assumptions and test designs. No sales or outreach took place.

The default package is in English. Its [Chinese edition](outputs/ai-business-lab/zh/README.md) preserves the original reports, tools and figures. Quotations, queries and source identifiers remain in their original language for verification. Keep the extracted folder together for relative links.

## Verify and query the package

Start at the repository root with Python 3.9 or later. The tools use the standard library and run offline. These commands verify the bilingual package, look up matching `SKU` records, recalculate the financial scenarios and opportunity scores, and report pilot status.

```sh
cd outputs/ai-business-lab
python3 -B tools/validate.py --integrity
python3 -B zh/tools/validate.py --integrity
python3 -B tools/lookup.py --topic SKU --fit K
python3 -B tools/recalculate.py
python3 -B tools/rescore.py
python3 -B tools/pilot.py
```

## Files and data

- The [English](outputs/ai-business-lab/README.md) and [Chinese](outputs/ai-business-lab/zh/README.md) editions each include reports, evidence, calculation tools and pilot records.
- `work/` holds historical authoring inputs and experiments. Use the packaged tools to check the published snapshot.
- To explore other assumptions, edit a copy of the input tables. Changes to the originals affect integrity checks.
