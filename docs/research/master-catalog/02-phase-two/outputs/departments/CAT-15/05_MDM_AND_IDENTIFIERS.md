# CAT-15 | القاموس المركزي والمعرفات والتوافق (MDM, Identifiers & Compatibility)

- يلتزم القسم بجميع عناصر MDM الـ25 في `../../common/`، مع فصل `MasterProduct` عن `Variant` و`MerchantOffer`.
- قواعد التسمية والمعرفات (GTIN Check Digit / Brand+MPN / حالات بدون علامة) مضبوطة في `../../common/identifier_rules.json` و`../../common/naming_rules.csv`.
- قواعد التوافق الخاصة بالقسم (`compatible / incompatible / unknown`) موثقة في `../../common/compatibility_rules.json`.
